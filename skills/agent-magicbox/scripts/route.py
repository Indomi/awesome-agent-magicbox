#!/usr/bin/env python3
"""
Hybrid Semantic-Symptom + Decision-Tree + Companion Co-Retrieval CLI for AI Agents.
Solves the 'keyword mismatch under tight context window' problem:
  - Expands natural-language user symptoms/goals into technical capability concepts
  - Matches Intent Playbooks & auto-attaches required companion tools (e.g. async queues for slow renders)
  - Surfaces relevant Disambiguation Decision Trees when competing tools share a bucket
  - Emits a compact (~300-500 token) top-K routing packet instead of loading full shards

Usage:
  python3 scripts/route.py "做个几十万航线不卡顿的大屏并支持后台导出短视频" --top 5
  python3 scripts/route.py "flange with 4 counterbore holes for 3d printing" --json
"""

from __future__ import annotations

import argparse
import json
import math
import re
from pathlib import Path
from typing import Any

SKILL_ROOT = Path(__file__).resolve().parent.parent
REG_DIR = SKILL_ROOT / "references" / "registry"

# Symptom & Goal -> Capability Concept Expansion Graph (bridges human intent to tool vocabulary)
CONCEPT_EXPANSIONS: list[tuple[tuple[str, ...], list[str]]] = [
    (
        ("卡死", "卡顿", "掉帧", "几十万", "百万", "海量点", "大屏", "态势", "航线", "轨迹", "物流", "热力", "freeze", "lag", "100k", "million", "fleet", "trajectory", "heatmap"),
        ["maplibre", "deck.gl", "webgl", "geospatial", "gpu", "3d-layers", "react-ts"],
    ),
    (
        ("超时", "504", "阻塞", "后台跑", "排队", "慢任务", "好几分钟", "高并发", "重试", "timeout", "blocking", "background", "long-running", "retry", "async-worker"),
        ["redis", "celery", "queue", "async-worker", "fastapi", "distributed"],
    ),
    (
        ("法兰", "打孔", "开孔", "倒角", "零件", "机械", "3d打印", "水密", "布尔", "三视图", "工程图", "flange", "hole", "bevel", "chamfer", "cad", "csg", "3d-print", "watertight", "blueprint", "mechanical"),
        ["sculta", "cad", "csg", "3mf", "gltf", "headless-3d"],
    ),
    (
        ("账单", "太贵", "token暴涨", "上下文满", "窗口爆", "缓存未命中", "子agent", "透视", "观测", "cost", "expensive", "bloat", "cache-miss", "context-engineering", "observability", "fleet", "sub-agent"),
        ["dsh-context", "deepseek-harness", "context-engineering", "token-profiler", "observability"],
    ),
    (
        ("短视频", "短片", "宣传片", "讲解视频", "代码生成视频", "产品演示", "卡点", "promo", "explainer", "shorts", "reels", "kinetic", "programmatic-video"),
        ["remotion", "video-shotcraft", "ffmpeg", "whisperx", "qwen3-tts"],
    ),
    (
        ("字幕", "逐词", "卡拉ok", "对齐", "谁说的", "会议纪要", "转写", "karaoke", "subtitle", "caption", "word-level", "timestamps", "diarization", "transcript"),
        ["whisperx", "asr", "timestamps", "diarization"],
    ),
    (
        ("配音", "旁白", "人声", "朗读", "机械音", "播客", "语音对话", "离线语音", "voiceover", "narration", "podcast", "tts", "offline-voice", "edge"),
        ["qwen3-tts", "speech.cpp", "tts", "speech-synthesis"],
    ),
    (
        ("实景扫描", "高斯", "点云", "无人机建模", "ply", "spz", "radiance", "splat", "photogrammetry", "3dgs"),
        ["gaussian-splat-lite", "webgpu", "three.js", "3d"],
    ),
    (
        ("搜文档", "搜日志", "本地知识库", "几百兆", "pdf检索", "代码检索", "rag", "hybrid-search", "bm25", "logs", "jsonl"),
        ["xerj", "mcp", "search"],
    ),
]

# Companion dependency graph: if primary tool X is selected AND workload implies service/batch/media, co-suggest Y
COMPANION_RULES: list[tuple[set[str], tuple[str, ...], str, str]] = [
    (
        {"remotion", "blender-cli", "whisperx", "qwen3-tts", "ffmpeg"},
        ("接口", "后端", "服务", "并发", "批量", "api", "server", "endpoint", "webhook", "batch", "production"),
        "redis-celery",
        "耗时媒体/3D/模型任务在服务端必须走异步队列解耦，防止阻塞 HTTP 线程导致 504 超时",
    ),
    (
        {"redis-celery"},
        ("接口", "前端", "api", "http", "gateway", "webhook", "rest"),
        "fastapi",
        "配合 Celery 提供带类型校验与状态查询的异步 API 网关",
    ),
    (
        {"remotion", "video-shotcraft"},
        ("音频", "配音", "播客", "字幕", "录音", "audio", "voice", "podcast", "caption", "subtitle"),
        "whisperx",
        "为 Remotion 动态字幕组件提供精准的音素级逐词时间戳输入",
    ),
]


def tokenize(text: str) -> list[str]:
    low = text.lower()
    latin = re.findall(r"[a-z0-9_+#.-]{2,}", low)
    cjk_chars = re.findall(r"[\u4e00-\u9fff]", low)
    cjk_bigrams = [cjk_chars[i] + cjk_chars[i + 1] for i in range(len(cjk_chars) - 1)]
    return latin + cjk_bigrams


def load_all_unique_tools(index_doc: dict[str, Any]) -> dict[str, dict[str, Any]]:
    by_id: dict[str, dict[str, Any]] = {}
    for d in index_doc.get("domains", []):
        shard_path = SKILL_ROOT / d["file"]
        if shard_path.exists():
            shard = json.loads(shard_path.read_text(encoding="utf-8"))
            for t in shard.get("tools", []):
                by_id[t["id"]] = t
    return by_id


def route(query: str, top_k: int = 5, prefer_official: bool = False) -> dict[str, Any]:
    index_doc = json.loads((REG_DIR / "index.json").read_text(encoding="utf-8"))
    tools_by_id = load_all_unique_tools(index_doc)
    q_low = query.lower()

    # 1. Concept expansion from natural-language symptoms
    expanded_concepts: list[str] = []
    for triggers, concepts in CONCEPT_EXPANSIONS:
        if any(tr in q_low for tr in triggers):
            for c in concepts:
                if c not in expanded_concepts:
                    expanded_concepts.append(c)

    q_tokens = set(tokenize(query + " " + " ".join(expanded_concepts)))

    # 2. Match Intent Playbooks
    matched_playbooks: list[dict[str, Any]] = []
    playbook_boost: dict[str, float] = {}
    for pb in index_doc.get("intent_playbooks", []):
        pb_blob = " ".join([
            pb.get("intent_zh", ""),
            pb.get("intent_en", ""),
            " ".join(pb.get("user_symptom_examples", [])),
        ]).lower()
        pb_tokens = set(tokenize(pb_blob))
        overlap = len(q_tokens & pb_tokens)
        if overlap >= 3:
            matched_playbooks.append({
                "id": pb["id"],
                "intent": pb["intent_zh"],
                "overlap": overlap,
            })
            for tid in pb.get("primary_tools", []):
                playbook_boost[tid] = playbook_boost.get(tid, 0.0) + 14.0
            for tid in pb.get("community_accelerators", []):
                playbook_boost[tid] = playbook_boost.get(tid, 0.0) + 9.0
            for tid in pb.get("companion_ops", []):
                playbook_boost[tid] = playbook_boost.get(tid, 0.0) + 7.0

    # 3. Weighted multi-field scoring across all tools
    scored: list[tuple[float, dict[str, Any]]] = []
    for tid, item in tools_by_id.items():
        score = playbook_boost.get(tid, 0.0)

        # Direct ID / name / tag match against query + expanded concepts
        if tid in q_low or item["tool"].lower() in q_low:
            score += 25.0
        for concept in expanded_concepts:
            if concept == tid or concept in (item.get("tags") or []) or concept in item["tool"].lower():
                score += 12.0

        high_field = " ".join([item["tool"], tid, " ".join(item.get("tags") or [])])
        mid_field = " ".join([item.get("task", ""), item.get("when_to_use", "")])
        low_field = item.get("avoid_fallback", "")

        score += 3.2 * len(q_tokens & set(tokenize(high_field)))
        score += 1.6 * len(q_tokens & set(tokenize(mid_field)))
        score += 0.6 * len(q_tokens & set(tokenize(low_field)))

        # Official baseline stability bonus
        if item.get("origin") == "official":
            score += 4.0 if prefer_official else 1.2

        if score > 0:
            scored.append((score, item))

    scored.sort(key=lambda x: x[0], reverse=True)
    selected = [item for _, item in scored[:top_k]]
    selected_ids = {x["id"] for x in selected}

    # 4. Companion Dependency Co-Retrieval (catches hidden ops/pipeline requirements)
    companion_notes: list[dict[str, str]] = []
    for trigger_tools, context_words, companion_id, reason in COMPANION_RULES:
        if (selected_ids & trigger_tools) and any(w in q_low for w in context_words):
            if companion_id in tools_by_id and companion_id not in selected_ids:
                selected.append(tools_by_id[companion_id])
                selected_ids.add(companion_id)
            companion_notes.append({"companion": companion_id, "reason": reason})

    # 5. Attach relevant Disambiguation Decision Trees if multiple competing tools share a bucket
    relevant_trees = []
    for tree in index_doc.get("decision_trees", []):
        branch_ids = {b["pick"] for b in tree.get("branches", [])}
        if branch_ids & selected_ids:
            relevant_trees.append(tree)

    return {
        "query": query,
        "expanded_concepts": expanded_concepts,
        "matched_playbooks": matched_playbooks[:2],
        "companion_injections": companion_notes,
        "disambiguation_trees": relevant_trees,
        "recommended_tools": selected,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Semantic + Decision-Tree Tool Router for agent-magicbox")
    parser.add_argument("query", help="Natural-language task description or user prompt")
    parser.add_argument("--top", type=int, default=5, help="Max primary tools to return (default: 5)")
    parser.add_argument("--official-only", action="store_true", help="Restrict results to official upstream tools")
    parser.add_argument("--json", action="store_true", help="Output compact JSON for Agent consumption")
    args = parser.parse_args()

    result = route(args.query, top_k=args.top, prefer_official=args.official_only)
    if args.official_only:
        result["recommended_tools"] = [t for t in result["recommended_tools"] if t.get("origin") == "official"]

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0

    print(f"Query: {result['query']}")
    if result["expanded_concepts"]:
        print(f"Expanded Concepts: {', '.join(result['expanded_concepts'])}")
    if result["companion_injections"]:
        for c in result["companion_injections"]:
            print(f"[Companion Co-Retrieved] +{c['companion']}: {c['reason']}")
    print("\nRecommended Tool Stack:")
    for i, t in enumerate(result["recommended_tools"], 1):
        prov = f"🏛️ official ({t.get('maintainer', '')})" if t.get("origin") == "official" else f"🌱 community ({t.get('maintainer', '')})"
        print(f"  {i}. {t['tool']} [{t['id']}] — {prov} | {t['type']} | domains: {','.join(t['domains'])}")
        print(f"     ✓ When : {t['when_to_use']}")
        print(f"     ✕ Avoid: {t['avoid_fallback']}")
        print(f"     $ Hint : {t.get('invoke_hint', '')}")
    if result["disambiguation_trees"]:
        print("\nDisambiguation Rules:")
        for tr in result["disambiguation_trees"]:
            print(f"  * {tr['category_zh']} ({tr['question_zh']})")
            for b in tr["branches"]:
                print(f"    - IF {b['condition_zh']} => {b['pick']} ({b['origin']}): {b['reason_zh']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
