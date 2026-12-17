#!/usr/bin/env python3
"""
Daily GitHub vertical scanner for awesome-agent-magicbox.
- Dual-track search: rising new repos (<=30d) + active breakout repos (<=180d, pushed <=14d)
- Expanded vertical sources: MCP servers, CLI tools, AI 3D, TTS/ASR models, WebGL/AV, Agent Ops
- Deduplicates against registry/tools.json and pending/seen_repos.json
- Writes ONLY to pending/candidates.json and pending/daily_summary.md (never overwrites registry/)
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
REGISTRY_TOOLS = ROOT / "registry/tools.json"
PENDING_DIR = ROOT / "pending"
CANDIDATES_PATH = PENDING_DIR / "candidates.json"
SEEN_PATH = PENDING_DIR / "seen_repos.json"
SUMMARY_PATH = PENDING_DIR / "daily_summary.md"

GITHUB_API = "https://api.github.com/search/repositories"

# Vertical query profiles: each query maps to default domain(s) and inferred type
SEARCH_PROFILES: list[dict[str, Any]] = [
    {
        "name": "mcp-servers",
        "query": '(topic:mcp OR topic:mcp-server OR "model context protocol" in:name,description)',
        "domains": ["agent-ops"],
        "default_type": "mcp",
        "min_stars_new": 50,
        "min_stars_active": 200,
    },
    {
        "name": "agent-cli-workflows",
        "query": '(topic:ai-agent OR topic:coding-agent OR "agent cli" in:name,description) (cli OR workflow OR orchestration)',
        "domains": ["agent-ops"],
        "default_type": "workflow",
        "min_stars_new": 80,
        "min_stars_active": 300,
    },
    {
        "name": "tts-asr-speech-models",
        "query": '(tts OR "text-to-speech" OR asr OR "speech-to-text" OR diarization OR "voice cloning") (model OR inference OR whisper OR qwen)',
        "domains": ["web-av", "agent-ops"],
        "default_type": "model",
        "min_stars_new": 60,
        "min_stars_active": 250,
    },
    {
        "name": "web-motion-video",
        "query": '(remotion OR "programmatic video" OR ffmpeg OR webgl OR "motion graphics" OR gsap OR maplibre OR deckgl)',
        "domains": ["web-av"],
        "default_type": "library",
        "min_stars_new": 50,
        "min_stars_active": 200,
    },
    {
        "name": "ai-3d-gaussian-blender-unity",
        "query": '("3d generation" OR "gaussian splatting" OR "text-to-3d" OR "image-to-3d" OR "blender mcp" OR "unity mcp" OR "three.js")',
        "domains": ["3d-game"],
        "default_type": "model",
        "min_stars_new": 60,
        "min_stars_active": 250,
    },
    {
        "name": "developer-cli-utilities",
        "query": '(topic:cli OR topic:command-line-tool) (automation OR media OR 3d OR agent OR fastapi OR redis)',
        "domains": ["agent-ops"],
        "default_type": "cli",
        "min_stars_new": 80,
        "min_stars_active": 300,
    },
]

DOMAIN_KEYWORDS: dict[str, tuple[str, ...]] = {
    "web-av": (
        "react", "typescript", "video", "audio", "tts", "asr", "speech", "ffmpeg",
        "remotion", "gsap", "animation", "subtitle", "maplibre", "deck.gl", "canvas", "svg"
    ),
    "3d-game": (
        "3d", "threejs", "three.js", "webgl", "webgpu", "blender", "unity", "unreal",
        "godot", "mesh", "gltf", "glb", "gaussian", "splat", "shader", "spatial", "game"
    ),
    "agent-ops": (
        "agent", "mcp", "cli", "workflow", "orchestration", "codex", "fastapi", "redis",
        "celery", "queue", "worker", "scipy", "numpy", "automation", "sandbox", "server"
    ),
}


def load_json(path: Path, default: Any) -> Any:
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def save_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def slugify(text: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "-", text.lower()).strip("-")
    return s[:48] or "tool"


def normalize_repo_from_url(url: str) -> str | None:
    m = re.search(r"github\.com/([^/]+/[^/#?]+)", url or "", re.IGNORECASE)
    if not m:
        return None
    return m.group(1).removesuffix(".git").lower()


def github_search(query: str, per_page: int, token: str | None) -> list[dict[str, Any]]:
    params = urllib.parse.urlencode({
        "q": query,
        "sort": "stars",
        "order": "desc",
        "per_page": per_page,
    })
    url = f"{GITHUB_API}?{params}"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "awesome-agent-magicbox-scanner/1.1",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    for attempt in range(3):
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                return data.get("items", [])
        except urllib.error.HTTPError as e:
            if e.code in (403, 429) and attempt < 2:
                wait_s = 10 * (attempt + 1)
                print(f"[daily_scan] Rate limited ({e.code}), sleeping {wait_s}s...", file=sys.stderr)
                time.sleep(wait_s)
                continue
            print(f"[daily_scan] GitHub HTTP error {e.code} for query: {query}", file=sys.stderr)
            return []
        except Exception as e:
            print(f"[daily_scan] Request error: {e}", file=sys.stderr)
            return []
    return []


def infer_domains(repo: dict[str, Any], default_domains: list[str]) -> list[str]:
    blob = " ".join([
        repo.get("name") or "",
        repo.get("description") or "",
        " ".join(repo.get("topics") or []),
    ]).lower()
    matched = list(default_domains)
    for dom, kws in DOMAIN_KEYWORDS.items():
        if dom not in matched and any(kw in blob for kw in kws):
            matched.append(dom)
    return matched


def infer_type(repo: dict[str, Any], default_type: str) -> str:
    blob = " ".join([
        repo.get("name") or "",
        repo.get("description") or "",
        " ".join(repo.get("topics") or []),
    ]).lower()
    if "mcp" in blob or "model-context-protocol" in blob:
        return "mcp"
    if any(k in blob for k in ("cli", "command-line", "terminal")):
        return "cli"
    if any(k in blob for k in ("tts", "asr", "checkpoint", "weights", "gaussian", "diffusion", "model")):
        return "model"
    if any(k in blob for k in ("workflow", "agent", "orchestrat")):
        return "workflow"
    return default_type


def build_candidate(repo: dict[str, Any], profile: dict[str, Any], track: str, today: str) -> dict[str, Any]:
    full_name = repo["full_name"]
    name = repo["name"]
    desc = (repo.get("description") or "No description provided.").strip()
    domains = infer_domains(repo, profile["domains"])
    inferred_type = infer_type(repo, profile["default_type"])
    topics = (repo.get("topics") or [])[:8]

    return {
        "id": slugify(name),
        "repo_full_name": full_name,
        "task": desc[:140],
        "tool": name,
        "type": inferred_type,
        "domains": domains,
        "tags": topics or [profile["name"]],
        "when_to_use": f"TODO(review): 当任务涉及 {desc[:100]} 且需要开源专用工具时评估使用。",
        "avoid_fallback": "TODO(review): 确认是否可替代手工脚本或低质通用方案。",
        "invoke_hint": f"git clone {repo['html_url']}  # check README for CLI/MCP/package install",
        "source_url": repo["html_url"],
        "last_verified": today,
        "metrics": {
            "stars": repo.get("stargazers_count", 0),
            "language": repo.get("language") or "Unknown",
            "created_at": (repo.get("created_at") or "")[:10],
            "pushed_at": (repo.get("pushed_at") or "")[:10],
            "track": track,
            "profile": profile["name"],
        },
        "discovered_at": today,
    }


def write_summary(
    today: str,
    new_items: list[dict[str, Any]],
    total_pending: int,
    scanned_profiles: int,
) -> None:
    lines = [
        f"# Daily Scan Summary ({today})",
        "",
        f"- **Profiles scanned**: {scanned_profiles} (dual-track: rising `<=30d` + active breakout `<=180d`)",
        f"- **New candidates added today**: {len(new_items)}",
        f"- **Total pending review**: {total_pending}",
        "",
    ]
    if not new_items:
        lines.append("No new qualifying repositories discovered today (all results were already registered, seen, or below thresholds).")
    else:
        lines.extend([
            "## Newly Discovered Candidates",
            "",
            "| ID | Repo | Type | Domains | Stars | Track | Description |",
            "| --- | --- | --- | --- | ---: | --- | --- |",
        ])
        for item in sorted(new_items, key=lambda x: x["metrics"]["stars"], reverse=True):
            doms = ", ".join(item["domains"])
            desc = item["task"].replace("|", "/").replace("\n", " ")[:90]
            lines.append(
                f"| `{item['id']}` | [{item['repo_full_name']}]({item['source_url']}) "
                f"| `{item['type']}` | `{doms}` | {item['metrics']['stars']} "
                f"| {item['metrics']['track']} | {desc} |"
            )
        lines.extend([
            "",
            "## Next Steps",
            "",
            "```bash",
            "python3 scripts/merge_candidate.py --list",
            "python3 scripts/merge_candidate.py --approve <id> --domains web-av,agent-ops",
            "python3 scripts/merge_candidate.py --reject <id> --reason 'not relevant'",
            "```",
        ])
    SUMMARY_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Daily GitHub vertical tool scanner")
    parser.add_argument("--per-page", type=int, default=8, help="Results fetched per query track")
    parser.add_argument("--dry-run", action="store_true", help="Print planned queries without calling GitHub API")
    args = parser.parse_args()

    now = datetime.now(timezone.utc)
    today = now.strftime("%Y-%m-%d")
    d30 = (now - timedelta(days=30)).strftime("%Y-%m-%d")
    d180 = (now - timedelta(days=180)).strftime("%Y-%m-%d")
    d14 = (now - timedelta(days=14)).strftime("%Y-%m-%d")

    if args.dry_run:
        print(f"[daily_scan] Dry run ({today}): {len(SEARCH_PROFILES)} profiles x 2 tracks")
        for p in SEARCH_PROFILES:
            print(f"  - {p['name']} ({','.join(p['domains'])}): new>={p['min_stars_new']} | active>={p['min_stars_active']}")
        return 0

    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    delay = 2.2 if token else 6.5

    existing_tools = load_json(REGISTRY_TOOLS, default=[])
    existing_repos = {
        r for t in existing_tools if (r := normalize_repo_from_url(t.get("source_url", "")))
    }
    existing_ids = {t["id"] for t in existing_tools}

    pending_doc = load_json(CANDIDATES_PATH, default={"candidates": []})
    pending_list: list[dict[str, Any]] = pending_doc.get("candidates", [])
    pending_repos = {c.get("repo_full_name", "").lower() for c in pending_list}

    seen_doc = load_json(SEEN_PATH, default={"approved": [], "rejected": [], "seen": []})
    skip_repos = (
        existing_repos
        | pending_repos
        | {r.lower() for r in seen_doc.get("approved", [])}
        | {r.lower() for r in seen_doc.get("rejected", [])}
    )

    newly_added: list[dict[str, Any]] = []
    seen_this_run: set[str] = set()

    for profile in SEARCH_PROFILES:
        tracks = [
            ("rising-30d", f"{profile['query']} created:>={d30} stars:>={profile['min_stars_new']} archived:false"),
            ("breakout-180d", f"{profile['query']} created:>={d180} pushed:>={d14} stars:>={profile['min_stars_active']} archived:false"),
        ]
        for track_name, q in tracks:
            repos = github_search(q, args.per_page, token)
            for repo in repos:
                if repo.get("fork") or repo.get("archived"):
                    continue
                full_lower = repo["full_name"].lower()
                if full_lower in skip_repos or full_lower in seen_this_run:
                    continue
                seen_this_run.add(full_lower)

                cand = build_candidate(repo, profile, track_name, today)
                # Ensure unique candidate id
                if cand["id"] in existing_ids or any(c["id"] == cand["id"] for c in pending_list):
                    cand["id"] = slugify(repo["full_name"].replace("/", "-"))
                pending_list.append(cand)
                newly_added.append(cand)

            time.sleep(delay)

    # Sort pending by stars descending
    pending_list.sort(key=lambda x: x.get("metrics", {}).get("stars", 0), reverse=True)

    # Only update candidates.json / summary if there are new discoveries or file doesn't exist
    if newly_added or not CANDIDATES_PATH.exists():
        save_json(CANDIDATES_PATH, {
            "generated_at": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "scanner_version": "1.1.0",
            "candidates": pending_list,
        })
        seen_set = set(seen_doc.get("seen", [])) | {c["repo_full_name"].lower() for c in newly_added}
        seen_doc["updated_at"] = now.strftime("%Y-%m-%dT%H:%M:%SZ")
        seen_doc["seen"] = sorted(seen_set)
        save_json(SEEN_PATH, seen_doc)
        write_summary(today, newly_added, len(pending_list), len(SEARCH_PROFILES))
        print(f"[daily_scan] Added {len(newly_added)} new candidates (total pending: {len(pending_list)}).")
    else:
        print(f"[daily_scan] No new candidates found today (total pending unchanged: {len(pending_list)}).")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
