#!/usr/bin/env python3
"""
Projects registry/tools.json (Maintainer Single Source of Truth) into:
  1. skills/agent-magicbox/references/registry/domains/<domain>.json (lean Agent shards with origin)
  2. skills/agent-magicbox/references/registry/index.json            (lean Agent router + official/community counts)
  3. docs/data.json & docs/index.html                                (human interactive studio)
  4. README.md & README.zh-CN.md                                     (auto-rendered Awesome catalog with provenance badges)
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
EVALS_DIR = ROOT / "evals"

REQUIRED_TOOL_FIELDS = [
    "id", "origin", "task", "tool", "type", "domains",
    "when_to_use", "avoid_fallback", "last_verified"
]

AGENT_SHARD_KEYS = [
    "id", "origin", "maintainer", "task", "tool", "type", "domains", "tags",
    "when_to_use", "avoid_fallback", "invoke_hint", "source_url", "last_verified"
]

DOMAIN_EMOJI = {
    "web-av": "🎬",
    "3d-game": "🧊",
    "agent-ops": "⚙️",
    "data-docs": "📊",
    "dev-infra": "🛠️",
    "office-biz": "💼",
    "quant-science": "📈",
    "mobile-desktop": "📱",
    "db-cloud": "☁️",
    "design-creative": "🎨",
    "sec-qa": "🔒",
    "hw-robotics": "🤖",
    "research-pkm": "🎓",
    "growth-life": "🚀",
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
        if item["origin"] not in ("official", "community"):
            raise ValueError(f"Tool '{item['id']}' has invalid origin '{item['origin']}' (must be official or community)")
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


def format_stars(n: int | None) -> str:
    if not n:
        return ""
    if n >= 1000:
        return f" · `★ {n / 1000:.1f}k`"
    return f" · `★ {n}`"


def render_tool_bullet(t: dict[str, Any], did: str, lang: str) -> list[str]:
    lines: list[str] = []
    icon = t.get("icon", "🧰")
    is_official = t.get("origin") == "official"
    maint = t.get("maintainer", "")
    if lang == "en":
        origin_tag = f"`🏛️ Official · {maint}`" if is_official else f"`🌱 Community · {maint}`"
    else:
        origin_tag = f"`🏛️ 官方出品 · {maint}`" if is_official else f"`🌱 社区创造 · {maint}`"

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

    lines.append(
        f"- {icon} **[{t['tool']}]({t.get('source_url', '#')})** "
        f"{origin_tag}{format_stars(t.get('stars'))} · `{t['type']}`{bridge_label} — {task_text}"
    )
    summary_label = "Routing Guardrails & Quickstart" if lang == "en" else "查看路由准则与调用命令"
    when_label = "When to use" if lang == "en" else "何时使用"
    avoid_label = "Avoid fallback" if lang == "en" else "禁止退化"
    invoke_label = "Quickstart" if lang == "en" else "快速调用"
    lines.append(f"  <details><summary><sub>{summary_label}</sub></summary>")
    lines.append("")
    lines.append(f"  - ✅ **{when_label}**: {when_text}")
    lines.append(f"  - 🚫 **{avoid_label}**: {avoid_text}")
    if t.get("invoke_hint"):
        lines.append(f"  - 💻 **{invoke_label}**: `{t['invoke_hint']}`")
    lines.append("  </details>")
    return lines


def format_star_short(n: Any) -> str:
    if not isinstance(n, int) or n <= 0:
        return ""
    return f" ★{n / 1000:.1f}k" if n >= 1000 else f" ★{n}"


def render_readme_catalog(
    domains_meta: list[dict[str, Any]],
    tools: list[dict[str, Any]],
    lang: str = "en",
) -> str:
    lines: list[str] = []
    if lang == "en":
        lines.append(
            "👉 **[Browse, filter by 19 real-world scenarios, sort by GitHub Stars, and test live symptom routing in the Interactive Visual Studio →](https://indomi.github.io/awesome-agent-magicbox/)** "
            "*(Full machine-readable registry: [`registry/tools.json`](./registry/tools.json))*"
        )
        lines.append("")
        lines.append("| Domain | Verified (`🏛️ Off / 🌱 Com`) | Top Category-King Representatives | Agent Shard |")
        lines.append("| :--- | :---: | :--- | :---: |")
    else:
        lines.append(
            "👉 **[全部 250 个工具详情、19 个实际场景筛选、Star 排序与零关键词症状实测，请直接访问在线可视化路由工坊 →](https://indomi.github.io/awesome-agent-magicbox/)** "
            "*（完整结构化数据源：[`registry/tools.json`](./registry/tools.json)）*"
        )
        lines.append("")
        lines.append("| 垂直领域 | 收录数 (`🏛️官方 / 🌱社区`) | 赛道冠军代表（按 Star 精选） | 按需分片 |")
        lines.append("| :--- | :---: | :--- | :---: |")

    for meta in domains_meta:
        did = meta["id"]
        emoji = DOMAIN_EMOJI.get(did, "📦")
        title = meta["name"] if lang == "en" else meta.get("zh_name", meta["name"])
        d_tools = [t for t in tools if did in t["domains"]]
        off_c = sum(1 for t in d_tools if t.get("origin") == "official")
        com_c = len(d_tools) - off_c

        top_reps = sorted(d_tools, key=lambda x: -(x.get("stars") or 0))[:3]
        rep_str = " · ".join(
            f"[{t['tool']}]({t['source_url']}){format_star_short(t.get('stars'))}"
            for t in top_reps
        )
        shard_link = f"[`{did}.json`](./skills/agent-magicbox/references/registry/domains/{did}.json)"
        lines.append(f"| {emoji} **{title}** | **{len(d_tools)}** (`{off_c}` / `{com_c}`) | {rep_str} | {shard_link} |")

    return "\n".join(lines).strip()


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
    playbooks_doc = load_json(MAINTAINER_REGISTRY_DIR / "routing_playbooks.json", default={"intent_playbooks": [], "decision_trees": []})
    pending_raw = load_json(PENDING_DIR / "candidates.json", default={"candidates": []})
    pending_candidates = pending_raw.get("candidates", []) if isinstance(pending_raw, dict) else []
    eval_report = load_json(EVALS_DIR / "latest_report.json", default=None)

    valid_domains = {d["id"] for d in domains_meta}
    validate_tools(tools, valid_domains)

    SKILL_DOMAINS_DIR.mkdir(parents=True, exist_ok=True)
    index_domains = []

    for meta in domains_meta:
        did = meta["id"]
        domain_tools = [slim_for_agent(t) for t in tools if did in t["domains"]]
        off_c = sum(1 for t in domain_tools if t["origin"] == "official")
        com_c = len(domain_tools) - off_c
        domain_payload = {
            "domain": did,
            "name": meta["name"],
            "zh_name": meta.get("zh_name", meta["name"]),
            "scope": meta["scope"],
            "last_updated": now_iso,
            "tool_count": len(domain_tools),
            "official_count": off_c,
            "community_count": com_c,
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
            "official_count": off_c,
            "community_count": com_c,
            "tool_ids": [t["id"] for t in domain_tools],
        })

    multi_domain_count = sum(1 for t in tools if len(t["domains"]) > 1)
    official_total = sum(1 for t in tools if t["origin"] == "official")
    community_total = len(tools) - official_total

    micro_catalog = [
        {
            "id": t["id"],
            "tool": t["tool"],
            "origin": t["origin"],
            "type": t["type"],
            "domains": t["domains"],
            "summary": t["task"][:72],
        }
        for t in tools
    ]

    index_payload = {
        "name": "agent-magicbox",
        "repo": "Indomi/awesome-agent-magicbox",
        "schema_version": "1.5.0",
        "last_updated": now_iso,
        "total_tools": len(tools),
        "official_tools": official_total,
        "community_tools": community_total,
        "multi_domain_tools": multi_domain_count,
        "domains": index_domains,
        "intent_playbooks": playbooks_doc.get("intent_playbooks", []),
        "decision_trees": playbooks_doc.get("decision_trees", []),
        "micro_catalog": micro_catalog,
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
        "pending_candidates": pending_candidates[:60],
        "eval_summary": (
            {"passed": eval_report["passed"], "total": eval_report["total"], "pass_rate": eval_report["pass_rate"]}
            if eval_report else None
        ),
        "skill_md": skill_md_text,
    }
    save_json(DOCS_DIR / "data.json", web_payload)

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

    inject_catalog_marker(ROOT / "README.md", render_readme_catalog(domains_meta, tools, lang="en"), len(tools))
    inject_catalog_marker(ROOT / "README.zh-CN.md", render_readme_catalog(domains_meta, tools, lang="zh"), len(tools))

    return index_payload


if __name__ == "__main__":
    summary = build_all()
    print(
        f"[build_views] OK: {summary['total_tools']} tools "
        f"(official={summary['official_tools']}, community={summary['community_tools']}, "
        f"multi-domain={summary['multi_domain_tools']}) across {len(summary['domains'])} domains synced at {summary['last_updated']}"
    )
