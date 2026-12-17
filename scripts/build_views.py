#!/usr/bin/env python3
"""
Projects registry/tools.json (Single Source of Truth) into:
  1. registry/domains/<domain>.json  (per-domain views for low-token Agent loading)
  2. registry/index.json             (lightweight domain router & counts)
  3. docs/data.json                  (structured data for human visual web explorer)
  4. docs/index.html                 (updates inline fallback JSON snapshot)
"""

from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
REGISTRY_DIR = ROOT / "registry"
DOMAINS_DIR = REGISTRY_DIR / "domains"
DOCS_DIR = ROOT / "docs"
PENDING_DIR = ROOT / "pending"

REQUIRED_TOOL_FIELDS = [
    "id", "task", "tool", "type", "domains",
    "when_to_use", "avoid_fallback", "last_verified"
]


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


def build_all() -> dict[str, Any]:
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    domains_meta = load_json(REGISTRY_DIR / "domains_meta.json")
    tools = load_json(REGISTRY_DIR / "tools.json")
    pending_raw = load_json(PENDING_DIR / "candidates.json", default={"candidates": []})
    pending_candidates = pending_raw.get("candidates", []) if isinstance(pending_raw, dict) else []

    valid_domains = {d["id"] for d in domains_meta}
    validate_tools(tools, valid_domains)

    DOMAINS_DIR.mkdir(parents=True, exist_ok=True)
    index_domains = []

    for meta in domains_meta:
        did = meta["id"]
        domain_tools = [t for t in tools if did in t["domains"]]
        domain_payload = {
            "domain": did,
            "name": meta["name"],
            "zh_name": meta.get("zh_name", meta["name"]),
            "scope": meta["scope"],
            "last_updated": now_iso,
            "tool_count": len(domain_tools),
            "tools": domain_tools,
        }
        save_json(DOMAINS_DIR / f"{did}.json", domain_payload)
        index_domains.append({
            "id": did,
            "name": meta["name"],
            "zh_name": meta.get("zh_name", meta["name"]),
            "file": f"registry/domains/{did}.json",
            "scope": meta["scope"],
            "trigger_keywords": meta.get("trigger_keywords", []),
            "tool_count": len(domain_tools),
            "tool_ids": [t["id"] for t in domain_tools],
        })

    multi_domain_count = sum(1 for t in tools if len(t["domains"]) > 1)
    index_payload = {
        "name": "awesome-agent-magicbox",
        "schema_version": "1.1.0",
        "last_updated": now_iso,
        "total_tools": len(tools),
        "multi_domain_tools": multi_domain_count,
        "source_of_truth": "registry/tools.json",
        "domains": index_domains,
    }
    save_json(REGISTRY_DIR / "index.json", index_payload)

    skill_md_text = (ROOT / "SKILL.md").read_text(encoding="utf-8") if (ROOT / "SKILL.md").exists() else ""
    web_payload = {
        "generated_at": now_iso,
        "index": index_payload,
        "tools": tools,
        "pending_count": len(pending_candidates),
        "pending_candidates": pending_candidates[:30],
        "skill_md": skill_md_text,
    }
    save_json(DOCS_DIR / "data.json", web_payload)

    # Also refresh embedded fallback data in docs/index.html if markers exist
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

    return index_payload


if __name__ == "__main__":
    summary = build_all()
    print(
        f"[build_views] OK: {summary['total_tools']} tools "
        f"({summary['multi_domain_tools']} multi-domain) projected across "
        f"{len(summary['domains'])} domains at {summary['last_updated']}"
    )
