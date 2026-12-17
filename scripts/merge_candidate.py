#!/usr/bin/env python3
"""
Human-in-the-loop CLI to review, approve (with multi-domain & bilingual support),
or reject candidates from pending/candidates.json into registry/tools.json, then
rebuild skills/, docs/, and READMEs via build_views.py.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
TOOLS_PATH = ROOT / "registry/tools.json"
DOMAINS_META_PATH = ROOT / "registry/domains_meta.json"
CANDIDATES_PATH = ROOT / "pending/candidates.json"
SEEN_PATH = ROOT / "pending/seen_repos.json"

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_views  # noqa: E402


def load_json(path: Path, default: Any) -> Any:
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def save_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def list_candidates() -> int:
    doc = load_json(CANDIDATES_PATH, default={"candidates": []})
    items = doc.get("candidates", [])
    if not items:
        print("No pending candidates in pending/candidates.json.")
        return 0
    print(f"Pending candidates ({len(items)}):\n")
    for idx, c in enumerate(items, 1):
        stars = c.get("metrics", {}).get("stars", "-")
        doms = ",".join(c.get("domains", []))
        orig = c.get("origin", "community")
        print(f"{idx:2d}. [{c['id']}] {c['tool']} ({orig} · {c['type']}) | domains: {doms} | stars: {stars}")
        print(f"    task: {c['task']}")
        print(f"    url : {c.get('source_url', '')}")
    return 0


def approve_candidate(args: argparse.Namespace) -> int:
    domains_meta = load_json(DOMAINS_META_PATH, default=[])
    valid_domains = {d["id"] for d in domains_meta}

    pending_doc = load_json(CANDIDATES_PATH, default={"candidates": []})
    candidates: list[dict[str, Any]] = pending_doc.get("candidates", [])
    match = next((c for c in candidates if c["id"] == args.approve), None)
    if not match:
        print(f"Error: candidate '{args.approve}' not found in pending/candidates.json.", file=sys.stderr)
        return 1

    if args.domains:
        target_domains = [d.strip() for d in args.domains.split(",") if d.strip()]
    else:
        target_domains = list(match.get("domains", []))

    invalid = [d for d in target_domains if d not in valid_domains]
    if invalid or not target_domains:
        print(f"Error: invalid domains {invalid}. Valid options: {sorted(valid_domains)}", file=sys.stderr)
        return 1

    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    task_zh = args.task or match["task"]
    when_zh = args.when or match["when_to_use"]
    avoid_zh = args.avoid or match["avoid_fallback"]

    new_entry = {
        "id": match["id"],
        "origin": args.origin or match.get("origin", "community"),
        "maintainer": args.maintainer or match.get("maintainer", "Community"),
        "icon": args.icon or "🧰",
        "task": task_zh,
        "task_en": args.task_en or task_zh,
        "tool": args.tool or match["tool"],
        "type": args.type or match["type"],
        "domains": target_domains,
        "tags": match.get("tags", []),
        "when_to_use": when_zh,
        "when_to_use_en": args.when_en or when_zh,
        "avoid_fallback": avoid_zh,
        "avoid_fallback_en": args.avoid_en or avoid_zh,
        "invoke_hint": args.invoke or match.get("invoke_hint", ""),
        "source_url": match.get("source_url", ""),
        "last_verified": today,
    }

    tools: list[dict[str, Any]] = load_json(TOOLS_PATH, default=[])
    replaced = False
    for i, existing in enumerate(tools):
        if existing["id"] == new_entry["id"]:
            tools[i] = new_entry
            replaced = True
            break
    if not replaced:
        tools.append(new_entry)
    save_json(TOOLS_PATH, tools)

    pending_doc["candidates"] = [c for c in candidates if c["id"] != match["id"]]
    save_json(CANDIDATES_PATH, pending_doc)

    seen_doc = load_json(SEEN_PATH, default={"approved": [], "rejected": [], "seen": []})
    repo_key = (match.get("repo_full_name") or match["id"]).lower()
    if repo_key not in seen_doc.get("approved", []):
        seen_doc.setdefault("approved", []).append(repo_key)
    seen_doc["updated_at"] = now_iso
    save_json(SEEN_PATH, seen_doc)

    summary = build_views.build_all()
    action = "Updated" if replaced else "Merged"
    print(
        f"{action} '{new_entry['id']}' -> domains {target_domains}. "
        f"Registry now has {summary['total_tools']} tools (index updated {summary['last_updated']})."
    )
    return 0


def reject_candidate(args: argparse.Namespace) -> int:
    pending_doc = load_json(CANDIDATES_PATH, default={"candidates": []})
    candidates: list[dict[str, Any]] = pending_doc.get("candidates", [])
    match = next((c for c in candidates if c["id"] == args.reject), None)
    if not match:
        print(f"Error: candidate '{args.reject}' not found in pending/candidates.json.", file=sys.stderr)
        return 1

    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    pending_doc["candidates"] = [c for c in candidates if c["id"] != match["id"]]
    save_json(CANDIDATES_PATH, pending_doc)

    seen_doc = load_json(SEEN_PATH, default={"approved": [], "rejected": [], "seen": []})
    repo_key = (match.get("repo_full_name") or match["id"]).lower()
    if repo_key not in seen_doc.get("rejected", []):
        seen_doc.setdefault("rejected", []).append(repo_key)
    seen_doc["updated_at"] = now_iso
    save_json(SEEN_PATH, seen_doc)

    build_views.build_all()
    print(f"Rejected '{match['id']}' ({repo_key}). Reason: {args.reason or 'unspecified'}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Merge or reject pending candidates into awesome-agent-magicbox")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--list", action="store_true", help="List all pending candidates")
    group.add_argument("--approve", metavar="ID", help="Approve candidate ID into registry/tools.json")
    group.add_argument("--reject", metavar="ID", help="Reject candidate ID and add to ignore ledger")
    group.add_argument("--sync", action="store_true", help="Rebuild domain tables, index.json, and docs/")

    parser.add_argument("--domains", help="Comma-separated domain IDs (e.g. web-av,3d-game)")
    parser.add_argument("--origin", choices=["official", "community"], help="Official upstream vs community creation")
    parser.add_argument("--maintainer", help="Maintainer org or @author handle")
    parser.add_argument("--icon", help="Emoji icon for UI cards")
    parser.add_argument("--tool", help="Override canonical tool name")
    parser.add_argument("--type", choices=["library", "cli", "model", "workflow", "mcp", "infra"])
    parser.add_argument("--task", help="Override Chinese task description")
    parser.add_argument("--task-en", dest="task_en", help="Override English task description")
    parser.add_argument("--when", help="Override Chinese when_to_use guidance")
    parser.add_argument("--when-en", dest="when_en", help="Override English when_to_use guidance")
    parser.add_argument("--avoid", help="Override Chinese avoid_fallback rule")
    parser.add_argument("--avoid-en", dest="avoid_en", help="Override English avoid_fallback rule")
    parser.add_argument("--invoke", help="Override invoke_hint command")
    parser.add_argument("--reason", help="Optional rejection reason")

    args = parser.parse_args()
    if args.list:
        return list_candidates()
    if args.approve:
        return approve_candidate(args)
    if args.reject:
        return reject_candidate(args)
    if args.sync:
        summary = build_views.build_all()
        print(f"Synced {summary['total_tools']} tools at {summary['last_updated']}.")
        return 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
