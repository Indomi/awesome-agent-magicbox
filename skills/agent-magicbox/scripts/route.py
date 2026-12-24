#!/usr/bin/env python3
"""
Hybrid Semantic-Symptom + Decision-Tree + Companion Co-Retrieval CLI for AI Agents.
Solves the 'keyword mismatch under tight context window' problem across 100+ verified tools:
  - Expands natural-language user symptoms/goals into technical capability concepts
  - Matches Intent Playbooks & auto-attaches required companion tools (e.g. async queues for slow renders)
  - Surfaces relevant Disambiguation Decision Trees when competing tools share a bucket
  - Emits a compact (~350-550 token) top-K routing packet instead of loading full shards

Usage:
  python3 scripts/route.py "做个几十万航线不卡顿的大屏并支持后台导出短视频" --top 5
  python3 scripts/route.py "flange with 4 counterbore holes for 3d printing" --json
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any

SKILL_ROOT = Path(__file__).resolve().parent.parent
REG_DIR = SKILL_ROOT / "references" / "registry"

# Symptom & Goal -> Capability Concept Expansion Graph (bridges human intent to tool vocabulary)
CONCEPT_EXPANSIONS: list[tuple[tuple[str, ...], list[str]]] = [
    (
        ("卡死", "卡顿", "掉帧", "几十万", "百万", "海量点", "大屏", "态势", "航线", "轨迹", "物流", "热力", "freeze", "lag", "100k", "million", "fleet", "trajectory", "heatmap"),
        ["maplibre-deckgl", "maplibre", "deck.gl", "webgl", "geospatial", "react-ts"],
    ),
    (
        ("地球", "椭球", "倾斜摄影", "卫星轨道", "3d tiles", "globe", "satellite", "terrain", "photogrammetry"),
        ["cesiumjs", "3d-tiles", "geospatial"],
    ),
    (
        ("超时", "504", "阻塞", "后台跑", "排队", "慢任务", "好几分钟", "高并发", "重试", "timeout", "blocking", "background", "long-running", "retry", "async-worker"),
        ["redis-celery", "fastapi", "queue", "async-worker", "distributed"],
    ),
    (
        ("崩溃续跑", "跨天", "跨小时", "不丢状态", "持久化工作流", "durable", "survive crash", "multi-day", "human approval"),
        ["temporal", "langgraph", "durable-execution"],
    ),
    (
        ("法兰", "打孔", "开孔", "倒角", "零件", "机械", "3d打印", "水密", "布尔", "三视图", "工程图", "flange", "hole", "bevel", "chamfer", "cad", "csg", "3d-print", "watertight", "blueprint", "mechanical"),
        ["sculta", "solidcraft", "cad", "csg", "3mf", "headless-3d"],
    ),
    (
        ("破面", "非流形", "法线翻转", "无法切片", "网格修复", "non-manifold", "mesh repair", "holes in stl", "inverted normals"),
        ["mesh-repair-mcp", "trimesh", "3d-printing"],
    ),
    (
        ("glb太大", "模型太大", "压缩模型", "减面", "贴图太大", "draco", "meshopt", "ktx2", "shrink glb", "bloated glb"),
        ["gltf-transform", "blender-cli", "three-r3f"],
    ),
    (
        ("账单", "太贵", "token暴涨", "上下文满", "窗口爆", "缓存未命中", "子agent", "透视", "观测", "cost", "expensive", "bloat", "cache-miss", "context-engineering", "observability", "fleet", "sub-agent"),
        ["dsh-context", "deepseek-harness", "langfuse", "context-engineering", "observability"],
    ),
    (
        ("短视频", "短片", "宣传片", "讲解视频", "代码生成视频", "产品演示", "卡点", "promo", "explainer", "shorts", "reels", "kinetic", "programmatic-video"),
        ["remotion", "video-shotcraft", "ffmpeg", "whisperx", "qwen3-tts"],
    ),
    (
        ("逆向视频", "拆解分镜", "拉片", "复刻视频", "reverse-engineer video", "shot by shot", "remake video"),
        ["rea-video", "remotion", "ffmpeg"],
    ),
    (
        ("字幕", "逐词", "卡拉ok", "对齐", "谁说的", "会议纪要", "转写", "karaoke", "subtitle", "caption", "word-level", "timestamps", "diarization", "transcript"),
        ["whisperx", "asr", "timestamps", "diarization"],
    ),
    (
        ("配音", "旁白", "人声", "朗读", "机械音", "播客", "语音对话", "离线语音", "voiceover", "narration", "podcast", "tts", "offline-voice", "edge"),
        ["qwen3-tts", "speech-cpp", "tts", "speech-synthesis"],
    ),
    (
        ("实时通话", "随时打断", "全双工", "语音通话", "语气", "webrtc", "barge-in", "full-duplex", "voice call", "interruption"),
        ["livekit-agents", "sophon-realtime", "qwen-audio-agent"],
    ),
    (
        ("实景扫描", "高斯", "点云", "无人机建模", "ply", "spz", "radiance", "splat", "3dgs", "lidar"),
        ["gaussian-splat-lite", "splat-walkthrough", "open3d", "webgpu"],
    ),
    (
        ("搜文档", "搜日志", "本地知识库", "几百兆", "pdf检索", "代码检索", "rag", "hybrid-search", "bm25", "logs", "jsonl"),
        ["xerj", "pdfctx", "lancedb", "qdrant"],
    ),
    (
        ("内存溢出", "oom", "csv太大", "几gb", "5gb", "大表", "parquet", "聚合慢", "pandas慢", "out of memory", "multi-gb csv", "large parquet", "slow pandas"),
        ["duckdb", "polars", "sql", "olap", "dataframe"],
    ),
    (
        ("财报pdf", "多栏pdf", "表格乱码", "扫描pdf", "ocr", "解析pdf", "complex pdf", "scrambled tables", "multi-column pdf", "financial pdf"),
        ["docling", "pdfctx", "pymupdf", "markitdown"],
    ),
    (
        ("排版pdf", "生成pdf", "数学公式", "学术报告", "白皮书", "latex太慢", "typesetting", "publication-grade pdf", "math report"),
        ["typst", "pandoc", "weavon"],
    ),
    (
        ("不可信代码", "删文件", "隔离运行", "代码沙箱", "防越权", "untrusted code", "sandbox", "microvm", "restrict agent", "delete host files"),
        ["e2b", "strands-box", "kern", "safe-anything"],
    ),
    (
        ("动态网页", "空div", "洗干净", "抓网页", "爬网站", "广告标签", "js-rendered", "scrape", "crawl", "raw html", "clean markdown"),
        ["firecrawl", "playwright", "moli"],
    ),
    (
        ("cookie泄漏", "防泄漏", "无头浏览器", "内存占满", "chromium太重", "policy-guarded browser", "network allowlist", "lightweight browser", "headless browser"),
        ["betterwright", "moli", "playwright"],
    ),
    (
        ("误改注释", "正则替换", "批量重构", "迁移api", "语法树", "sed broke", "regex refactor", "ast", "codemod", "rename api"),
        ["ast-grep", "ripgrep", "fd"],
    ),
    (
        ("脚本太慢", "构建太慢", "找瓶颈", "性能分析", "基准测试", "profile slow", "bottleneck", "benchmark", "speedup"),
        ["fast-anything", "hyperfine"],
    ),
    (
        ("安全审计", "漏洞", "第三方skill", "注入", "security audit", "prompt injection", "third-party mcp", "vulnerability"),
        ["safe-anything", "bla", "ratchet"],
    ),
    (
        ("校验skill", "agents.md", "skill.md", "护栏失效", "typecheck skills", "lint skill", "skill corpus"),
        ["ratchet", "skillcorpus"],
    ),
    (
        ("流程图", "时序图", "架构图", "er图", "flowchart", "sequence diagram", "architecture diagram", "erd"),
        ["mermaid", "echarts", "d3"],
    ),
    (
        ("私有化部署", "高并发推理", "前缀缓存", "本地大模型", "离线模型", "prefix caching", "local llm", "gpu serving", "gguf"),
        ["vllm", "ollama", "llama-cpp"],
    ),
    (
        ("结构化输出", "json报错", "正则抠json", "structured output", "pydantic", "schema validation"),
        ["pydantic-ai", "fastapi"],
    ),
    (
        ("周报", "日报", "报销", "财务表", "公式丢失", "透视表", "excel", "xlsx", "notion", "slack", "jira", "confluence", "工单", "知识库", "对账", "发票", "invoice", "billing", "stripe", "crm", "weekly report", "spreadsheet formula"),
        ["excel-mcp-server", "notion-mcp-server", "slack-mcp-server", "mcp-atlassian", "n8n", "stripe-agent-toolkit", "google-workspace-mcp"],
    ),
    (
        ("年报", "季报", "财报", "利润表", "现金流", "资产负债表", "10-k", "10-q", "xbrl", "sec", "edgar", "回测", "未来函数", "滑点", "因子", "量化", "股票", "期权", "交易所", "排班", "路径优化", "运筹", "backtest", "look-ahead", "financial statements", "vrp", "scheduling"),
        ["edgartools", "openbb", "nautilus-trader", "vectorbt", "ccxt", "yfinance", "google-or-tools", "trading-agents"],
    ),
    (
        ("打包成桌面", "体积小", "不吃内存", "桌面小工具", "桌面客户端", "安装包太大", "tiny desktop", "lightweight desktop", "ios", "android", "模拟器", "真机", "app store", "mobile e2e", "xcode", "swift"),
        ["tauri", "wails", "expo", "flutter", "maestro", "mobile-mcp", "mobile-build-mcp", "capacitor"],
    ),
    (
        ("慢查询", "执行计划", "加索引", "改表结构", "搞崩线上", "数据库分支", "表迁移", "slow query", "explain", "index tuning", "migration", "db branch", "postgres", "supabase", "clickhouse", "k8s", "crashloopbackoff", "terraform", "cloudflare"),
        ["postgres-mcp-pro", "neon-mcp", "supabase-mcp", "prisma-orm", "clickhouse-mcp", "kubernetes-mcp", "terraform-mcp", "cloudflare-mcp"],
    ),
    (
        ("figma", "设计稿", "像素级还原", "间距对不上", "抠图", "去背景", "透明背景", "白底", "生图工作流", "controlnet", "架构草图", "矢量压缩", "svg体积", "remove background", "design-to-code", "comfyui"),
        ["figma-context-mcp", "rembg", "comfyui", "svgo", "excalidraw", "mermaid-cli", "penpot", "rive-wasm"],
    ),
    (
        ("密钥泄漏", "api key", "硬编码", "安全漏洞", "sql注入", "容器漏洞", "cve", "sbom", "压测", "扛不住", "大流量", "p99", "qps", "leaked secret", "sast", "load test", "stress test", "vulnerability"),
        ["gitleaks", "semgrep", "trivy", "grafana-k6", "locust", "checkov", "nuclei", "owasp-zap"],
    ),
    (
        ("电路板", "原理图", "pcb", "drc", "gerber", "单片机", "没板子", "开发板", "esp32", "stm32", "固件", "机器人", "机械臂", "具身智能", "接触动力学", "ros", "kicad", "embedded firmware", "robotics sim"),
        ["kicad", "kicad-mcp-server", "platformio", "wokwi-cli", "esp-idf", "mujoco", "ros2", "ros-mcp-server", "lerobot", "isaac-lab"],
    ),
    (
        ("论文", "文献", "综述", "假doi", "瞎编引用", "参考文献", "zotero", "arxiv", "pubmed", "bibtex", "双栏翻译", "翻译论文", "obsidian", "第二大脑", "笔记库", "基因", "序列", "临床试验", "literature review", "hallucinated citation", "fake doi", "scientific pdf translation"),
        ["zotero-mcp", "arxiv-mcp-server", "paper-search-mcp", "pdf-math-translate", "mcp-obsidian", "basic-memory", "biomcp", "biopython"],
    ),
    (
        ("瞎改代码", "不问清楚", "顺手乱改", "过度设计", "闷头写", "日志撑爆", "废话太多", "省token", "drive-by edit", "silent assumption", "grill me", "worktree", "context bloat", "verbose output"),
        ["mattpocock-skills", "superpowers", "karpathy-guidelines", "context-mode", "caveman-skill", "addy-agent-skills"],
    ),
    (
        ("word文档", "可编辑ppt", "幻灯片", "汇报材料", "母版", "技术分享ppt", "docx", "pptx", "slide deck", "editable slides"),
        ["python-docx", "python-pptx", "ppt-agent", "slidev", "marp-cli", "anthropic-official-skills"],
    ),
    (
        ("歪拍", "红章", "公章", "印章", "盖了", "无框线", "无线表格", "扫描表格", "扫描件", "空白乱码", "票据识别", "发票识别", "图片转表格", "scanned invoice", "stamped receipt", "skewed receipt", "cjk ocr"),
        ["paddleocr", "docling"],
    ),
    (
        ("去ai味", "ai八股", "八股文", "塑料感界面", "紫渐变", "模板脸", "网站流量", "转化下跌", "ga4", "社媒排期", "电子签", "签合同", "智能家居", "home assistant", "whatsapp", "ai writing tells", "humanize prose", "cookie-cutter ui", "e-signature"),
        ["humanizer-skill", "ui-ux-pro-max-skill", "vercel-agent-skills", "anthropic-official-skills", "google-analytics-mcp", "apify-mcp-server", "postiz", "resend-mcp", "documenso", "home-assistant-mcp", "whatsapp-gowa-mcp"],
    ),
    (
        ("长期记忆", "跨会话记住", "时序知识图谱", "多模型网关", "模型宕机切流", "越狱测试", "提示词注入测试", "把fastapi转mcp", "老旧后台填表", "agent memory", "llm gateway", "prompt injection red team", "openapi to mcp"),
        ["mem0", "graphiti", "litellm", "fastmcp", "promptfoo", "browser-use", "crawl4ai", "google-adk", "openai-agents-sdk", "smolagents"],
    ),
    (
        ("unity", "prefab", "gameobject", "scriptableobject", "热更新", "il2cpp", "godot", "gdscript", "tscn", "unreal", "ue5", "蓝图", "cocos", "微信小游戏", "taptap", "游戏打包", "实机试玩", "playmode"),
        ["unity-mcp", "unity-runtime-mcp", "godot-ai-mcp", "unreal-enginewire-mcp", "cocos-mcp-server", "hybridclr", "gameci-unity-builder", "awesome-gamedev-skills", "claude-code-game-studios"],
    ),
    (
        ("数值表", "策划表", "配表", "导表", "掉落表", "技能倍率", "装备属性", "硬编码数值", "分支剧情", "多结局", "对话树", "npc对话", "剧情脚本", "game balance table", "branching dialogue", "rpg narrative"),
        ["luban", "ink-narrative", "awesome-gamedev-skills"],
    ),
    (
        ("尸潮", "割草", "弹幕", "同屏几千", "同屏上万", "寻路", "卡墙", "怪物穿模", "导航网格", "navmesh", "帧同步", "高速子弹穿墙", "horde", "bullet hell", "pathfinding", "crowd avoidance", "ecs"),
        ["flecs", "recast-navigation", "rapier", "awesome-gamedev-skills"],
    ),
    (
        ("h5小游戏", "2d小游戏", "网页小游戏", "肉鸽", "打击感", "没声音", "哑巴游戏", "游戏音效", "枪火", "爆炸特效", "像素画", "序列帧", "精灵图集", "瓦片地图", "排行榜", "防刷分", "云存档", "多人联机", "状态同步", "房间服", "leaderboard", "multiplayer room", "pixel art", "game sfx"),
        ["phaser", "kaplay", "howler-js", "jsfxr", "pixelfx", "nakama", "colyseus", "aseprite-mcp", "sprite-gen", "tiled-cli"],
    ),
    (
        ("code to video", "code-to-video", "代码生成视频", "程序化视频", "html转视频", "不写react", "不想写复杂的 react", "商业人数授权", "商用免费视频", "直接从代码仓", "刚写完", "发布宣传短片", "开源项目宣传片", "公众号转视频", "文章转视频", "remotion动画不动", "remotion卡住", "hyperframes", "launch video"),
        ["hyperframes", "brag-skill", "revideo", "remotion-official-skills", "openmotion", "html-video", "openmontage"],
    ),
    (
        ("数学动画", "公式推导", "公式平滑变形", "3b1b", "3blue1brown", "算法可视化", "几何证明", "manim报错", "manimgl", "新旧库语法搞混", "代码演进动画", "math animation", "algorithm animation"),
        ["manim-ce", "manim-skill", "motion-canvas"],
    ),
    (
        ("终端录屏", "人工录屏", "敲命令", "打错字", "命令行演示", "命令行工具", "cli演示", "tui演示", "terminal demo", ".tape"),
        ["charm-vhs"],
    ),
    (
        ("剪掉静音", "静音停顿", "口癖", "粗剪气口", "真人实录", "实拍叠代码", "花字动效", "cut silence", "dead air", "talking head"),
        ["auto-editor", "video-use", "whisperx", "ffmpeg-skill"],
    ),
]

# Companion dependency graph: if primary tool X is selected AND workload implies service/batch/media/safety, co-suggest Y
COMPANION_RULES: list[tuple[set[str], tuple[str, ...], str, str]] = [
    (
        {"remotion"},
        ("视频", "动效", "字幕", "宣传片", "渲染", "video", "remotion", "render", "animation", "promo"),
        "remotion-official-skills",
        "使用 Remotion 编写视频必须同步加载官方 remotion-dev/skills，防止 Agent 误写基于墙钟时间的 CSS transition 导致无头渲染静止失效",
    ),
    (
        {"manim-ce"},
        ("数学", "公式", "算法", "动画", "推导", "几何", "manim", "3b1b", "math", "animation"),
        "manim-skill",
        "使用 ManimCE 建议同步加载 manim_skill，防止模型把旧版 manimgl 与社区版 ManimCommunity 不兼容 API 混写报错",
    ),
    (
        {"remotion", "blender-cli", "whisperx", "qwen3-tts", "ffmpeg"},
        ("接口", "后端", "服务", "并发", "批量", "超时", "504", "api", "server", "endpoint", "webhook", "batch", "production", "timeout"),
        "redis-celery",
        "耗时媒体/3D/模型任务在服务端必须走异步队列解耦，防止阻塞 HTTP 线程导致 504 超时",
    ),
    (
        {"redis-celery"},
        ("接口", "前端", "api", "http", "gateway", "webhook", "rest", "504", "超时", "timeout"),
        "fastapi",
        "配合 Celery 提供带类型校验与状态查询的异步 API 网关",
    ),
    (
        {"remotion", "video-shotcraft", "explainer-video"},
        ("音频", "配音", "播客", "字幕", "录音", "audio", "voice", "podcast", "caption", "subtitle"),
        "whisperx",
        "为 Remotion 动态字幕组件提供精准的音素级逐词时间戳输入",
    ),
    (
        {"three-r3f", "blender-cli", "babylonjs"},
        ("网页", "加载慢", "移动端", "上线", "发布", "web", "slow", "production", "size", "mb"),
        "gltf-transform",
        "在 Web3D 发布前通过 Meshopt/Draco 与 WebP/KTX2 压缩 GLB 体积，防止首屏白屏",
    ),
    (
        {"e2b", "strands-box", "kern", "betterwright"},
        ("第三方", "合并", "审计", "上线", "third-party", "merge", "audit", "security"),
        "safe-anything",
        "配合运行沙箱做静态安全与 Skill/MCP 越权审计，形成双重纵深防御",
    ),
    (
        {"docling", "pdfctx"},
        ("页数", "截图", "视觉", "坐标", "render", "png", "bbox", "vision", "split"),
        "pymupdf",
        "快速将 PDF 页面渲染为高清图像或提取精确坐标供视觉模型校验",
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
            weight = min(1.5, 0.7 + overlap * 0.12)
            for tid in pb.get("primary_tools", []):
                playbook_boost[tid] = playbook_boost.get(tid, 0.0) + 12.0 * weight
            for tid in pb.get("community_accelerators", []):
                playbook_boost[tid] = playbook_boost.get(tid, 0.0) + 8.0 * weight
            for tid in pb.get("companion_ops", []):
                playbook_boost[tid] = playbook_boost.get(tid, 0.0) + 6.0 * weight

    matched_playbooks.sort(key=lambda x: x["overlap"], reverse=True)

    # 3. Weighted multi-field scoring across all tools
    scored: list[tuple[float, dict[str, Any]]] = []
    for tid, item in tools_by_id.items():
        if prefer_official and item.get("origin") != "official":
            continue
        score = playbook_boost.get(tid, 0.0)

        # Direct ID / name / tag match against query + expanded concepts
        if tid in q_low or item["tool"].lower() in q_low:
            score += 28.0
        for concept in expanded_concepts:
            if concept == tid:
                score += 22.0
            elif concept in (item.get("tags") or []) or concept in item["tool"].lower():
                score += 11.0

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
            comp_item = tools_by_id.get(companion_id)
            if comp_item and (not prefer_official or comp_item.get("origin") == "official"):
                if companion_id not in selected_ids:
                    selected.append(comp_item)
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
