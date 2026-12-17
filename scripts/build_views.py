#!/usr/bin/env python3
"""
Projects registry/tools.json (Maintainer Single Source of Truth) into:
  1. skills/agent-magicbox/references/registry/domains/<domain>.json (lean Agent shards)
  2. skills/agent-magicbox/references/registry/index.json            (lean Agent router)
  3. docs/data.json & docs/index.html                                (human interactive studio)
  4. README.md & README.zh-CN.md                                     (auto-rendered Awesome catalog)
"""

from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
MAINTAINER_REGISTRY_DIR = ROOT / "registry"
SKILL_DIR = ROOT / "skills" / "agent-magicbox"
SKILL_REGISTRY_DIR = SKILL_DIR / "references" / "registry"
SKILL_DOMAINS_DIR = SKILL_REGISTRY_DIR / "domains"
DOCS_DIR = ROOT / "docs"
PENDING_DIR = ROOT / "pending"

REQUIRED_TOOL_FIELDS = [
    "id", "task", "tool", "type", "domains",
    "when_to_use", "avoid_fallback", "last_verified"
]

AGENT_SHARD_KEYS = [
    "id", "task", "tool", "type", "domains", "tags",
    "when_to_use", "avoid_fallback", "invoke_hint", "source_url", "last_verified"
]

DOMAIN_EMOJI = {
    "web-av": "🎬",
    "3d-game": "🧊",
    "agent-ops": "⚙️",
}


def load_json(path: Path, default: Any = None) -> Any:
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def save_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def validate_tools(tools: list[dict[str, Any]], valid_domains: set[str]) -> None:
    seen_ids: set[str] = set()
    for idx, item in enumerate(tools):
        for field in REQUIRED_TOOL_FIELDS:
            if field not in item or not item[field]:
                raise ValueError(f"Tool #{idx} ({item.get('id', 'unknown')}) missing required field: {field}")
        tid = item["id"]
        if tid in seen_ids:
            raise ValueError(f"Duplicate tool id detected: {tid}")
        seen_ids.add(tid)
        if not isinstance(item["domains"], list) or not item["domains"]:
            raise ValueError(f"Tool '{tid}' must have a non-empty 'domains' list.")
        unknown = [d for d in item["domains"] if d not in valid_domains]
        if unknown:
            raise ValueError(f"Tool '{tid}' references unknown domain(s): {unknown}")


def slim_for_agent(tool: dict[str, Any]) -> dict[str, Any]:
    return {k: tool[k] for k in AGENT_SHARD_KEYS if k in tool}


def render_readme_catalog(
    domains_meta: list[dict[str, Any]],
    tools: list[dict[str, Any]],
    lang: str = "en",
) -> str:
    blocks: list[str] = []
    for meta in domains_meta:
        did = meta["id"]
        emoji = DOMAIN_EMOJI.get(did, "📦")
        title = meta["name"] if lang == "en" else meta.get("zh_name", meta["name"])
        scope = meta["scope"]
        d_tools = [t for t in tools if did in t["domains"]]

        blocks.append(f"### {emoji} {title} (`{did}` · {len(d_tools)})")
        blocks.append("")
        if lang == "en":
            blocks.append(f"_{scope}_")
        else:
            zh_scopes = {
                "web-av": "覆盖现代交互前端、时间轴动效、大规模地理空间 WebGL 可视化、代码驱动视频渲染、语音合成/对齐转写与音视频流水线。",
                "3d-game": "覆盖浏览器实时 3D 场景、空间三维图层、无头 Python 3D 建模离线渲染与游戏引擎自动化构建打包。",
                "agent-ops": "覆盖自主编码与多步 Agent 编排、高性能异步 API 网关、分布式任务队列与向量化科学计算底座。",
            }
            blocks.append(f"_{zh_scopes.get(did, scope)}_")
        blocks.append("")

        for t in d_tools:
            icon = t.get("icon", "🧰")
            task_text = t.get("task_en", t["task"]) if lang == "en" else t["task"]
            when_text = t.get("when_to_use_en", t["when_to_use"]) if lang == "en" else t["when_to_use"]
            avoid_text = t.get("avoid_fallback_en", t["avoid_fallback"]) if lang == "en" else t["avoid_fallback"]
            other_domains = [d for d in t["domains"] if d != did]
            if other_domains:
                bridge_label = (
                    f" · `🔀 +{', '.join(other_domains)}`"
                    if lang == "en"
                    else f" · `🔀 跨领域: +{', '.join(other_domains)}`"
                )
            else:
                bridge_label = ""

            blocks.append(
                f"- {icon} **[{t['tool']}]({t.get('source_url', '#')})** "
                f"`{t['type']}`{bridge_label} — {task_text}"
            )
            summary_label = "Routing Guardrails & Quickstart" if lang == "en" else "查看路由准则与调用命令"
            when_label = "When to use" if lang == "en" else "何时使用"
            avoid_label = "Avoid fallback" if lang == "en" else "禁止退化"
            invoke_label = "Quickstart" if lang == "en" else "快速调用"
            blocks.append(f"  <details><summary><sub>{summary_label}</sub></summary>")
            blocks.append("")
            blocks.append(f"  - ✅ **{when_label}**: {when_text}")
            blocks.append(f"  - 🚫 **{avoid_label}**: {avoid_text}")
            if t.get("invoke_hint"):
                blocks.append(f"  - 💻 **{invoke_label}**: `{t['invoke_hint']}`")
            blocks.append("  </details>")
        blocks.append("")
    return "\n".join(blocks).strip()


def inject_catalog_marker(path: Path, rendered: str, total_count: int = 0) -> None:
    if not path.exists():
        return
    text = path.read_text(encoding="utf-8")
    if total_count:
        text = re.sub(r"Curated_Tools-\d+_Verified", f"Curated_Tools-{total_count}_Verified", text)
        text = re.sub(r"已验证核心工具-\d+_项", f"已验证核心工具-{total_count}_项", text)
    pattern = re.compile(
        r"(<!-- MAGICBOX_CATALOG_START -->)(.*?)(<!-- MAGICBOX_CATALOG_END -->)",
        re.DOTALL,
    )
    if pattern.search(text):
        updated = pattern.sub(lambda m: f"{m.group(1)}\n\n{rendered}\n\n{m.group(3)}", text, count=1)
        path.write_text(updated, encoding="utf-8")


def build_all() -> dict[str, Any]:
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    domains_meta = load_json(MAINTAINER_REGISTRY_DIR / "domains_meta.json")
    tools = load_json(MAINTAINER_REGISTRY_DIR / "tools.json")
    pending_raw = load_json(PENDING_DIR / "candidates.json", default={"candidates": []})
    pending_candidates = pending_raw.get("candidates", []) if isinstance(pending_raw, dict) else []

    valid_domains = {d["id"] for d in domains_meta}
    validate_tools(tools, valid_domains)

    SKILL_DOMAINS_DIR.mkdir(parents=True, exist_ok=True)
    index_domains = []

    for meta in domains_meta:
        did = meta["id"]
        domain_tools = [slim_for_agent(t) for t in tools if did in t["domains"]]
        domain_payload = {
            "domain": did,
            "name": meta["name"],
            "zh_name": meta.get("zh_name", meta["name"]),
            "scope": meta["scope"],
            "last_updated": now_iso,
            "tool_count": len(domain_tools),
            "tools": domain_tools,
        }
        save_json(SKILL_DOMAINS_DIR / f"{did}.json", domain_payload)
        index_domains.append({
            "id": did,
            "name": meta["name"],
            "zh_name": meta.get("zh_name", meta["name"]),
            "file": f"references/registry/domains/{did}.json",
            "scope": meta["scope"],
            "trigger_keywords": meta.get("trigger_keywords", []),
            "tool_count": len(domain_tools),
            "tool_ids": [t["id"] for t in domain_tools],
        })

    multi_domain_count = sum(1 for t in tools if len(t["domains"]) > 1)
    index_payload = {
        "name": "agent-magicbox",
        "repo": "Indomi/awesome-agent-magicbox",
        "schema_version": "1.2.0",
        "last_updated": now_iso,
        "total_tools": len(tools),
        "multi_domain_tools": multi_domain_count,
        "domains": index_domains,
    }
    save_json(SKILL_REGISTRY_DIR / "index.json", index_payload)

    skill_md_path = SKILL_DIR / "SKILL.md"
    skill_md_text = skill_md_path.read_text(encoding="utf-8") if skill_md_path.exists() else ""
    web_payload = {
        "generated_at": now_iso,
        "install_cmd": "npx skills add Indomi/awesome-agent-magicbox",
        "repo_url": "https://github.com/Indomi/awesome-agent-magicbox",
        "pages_url": "https://indomi.github.io/awesome-agent-magicbox/",
        "skill_path": "skills/agent-magicbox",
        "index": index_payload,
        "tools": tools,
        "pending_count": len(pending_candidates),
        "pending_candidates": pending_candidates[:50],
        "skill_md": skill_md_text,
    }
    save_json(DOCS_DIR / "data.json", web_payload)

    # Inject inline JSON snapshot into docs/index.html
    index_html = DOCS_DIR / "index.html"
    if index_html.exists():
        html = index_html.read_text(encoding="utf-8")
        marker_pattern = re.compile(
            r'(<script id="magicbox-fallback-data" type="application/json">)(.*?)(</script>)',
            re.DOTALL,
        )
        safe_json = json.dumps(web_payload, ensure_ascii=False).replace("</", "<\\/")
        if marker_pattern.search(html):
            html = marker_pattern.sub(lambda m: m.group(1) + safe_json + m.group(3), html, count=1)
            index_html.write_text(html, encoding="utf-8")

    # Sync categorized catalogs into README.md and README.zh-CN.md
    inject_catalog_marker(ROOT / "README.md", render_readme_catalog(domains_meta, tools, lang="en"), len(tools))
    inject_catalog_marker(ROOT / "README.zh-CN.md", render_readme_catalog(domains_meta, tools, lang="zh"), len(tools))

    return index_payload


if __name__ == "__main__":
    summary = build_all()
    print(
        f"[build_views] OK: {summary['total_tools']} tools "
        f"({summary['multi_domain_tools']} multi-domain) synced to skills/, docs/, and READMEs at {summary['last_updated']}"
    )
