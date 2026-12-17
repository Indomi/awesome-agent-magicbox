#!/usr/bin/env python3
"""
Daily GitHub vertical scanner for awesome-agent-magicbox.
- Uses atomic, GitHub-Search-API-safe vertical queries (no multi-group parentheses or `topic: OR` traps)
- Uses curl (HTTP/2 fast path) with urllib fallback so both CI runners and containers run in seconds
- Dual-track search: rising new repos (<=30d) + active breakout repos (<=180d, pushed <=14d)
- Deduplicates against registry/tools.json and pending/seen_repos.json
- Writes ONLY to pending/candidates.json and pending/daily_summary.md (never overwrites registry/)
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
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
KNOWN_OFFICIAL_ORGS = {
    "anthropics", "astral-sh", "blender", "celery", "cloudflare", "deepseek-ai", "facebook", "fastapi", "ffmpeg", "google", "google-deepmind", "google-gemini", "greensock", "huggingface", "langchain-ai", "maplibre", "meta-llama", "microsoft", "modelcontextprotocol", "mrdoob", "numpy", "openai", "pmndrs", "qwenlm", "redis", "remotion-dev", "scipy", "supabase", "unity-technologies", "vercel", "vercel-labs", "visgl"
}
USER_AGENT = "Mozilla/5.0 (compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)"

# Atomic, high-precision vertical search profiles (no nested boolean parens)
SEARCH_PROFILES: list[dict[str, Any]] = [
    {
        "name": "mcp-servers",
        "query": "mcp server",
        "domains": ["agent-ops"],
        "default_type": "mcp",
        "min_stars_new": 120,
        "min_stars_active": 400,
    },
    {
        "name": "agent-native-engines",
        "query": '"for ai agents"',
        "domains": ["agent-ops"],
        "default_type": "cli",
        "min_stars_new": 120,
        "min_stars_active": 400,
    },
    {
        "name": "agent-harness-context",
        "query": "deepseek-harness",
        "domains": ["agent-ops"],
        "default_type": "workflow",
        "min_stars_new": 150,
        "min_stars_active": 500,
    },
    {
        "name": "agent-skills-ecosystem",
        "query": '"SKILL.md" agent',
        "domains": ["agent-ops"],
        "default_type": "workflow",
        "min_stars_new": 120,
        "min_stars_active": 400,
    },
    {
        "name": "programmatic-video-motion",
        "query": "remotion video",
        "domains": ["web-av"],
        "default_type": "library",
        "min_stars_new": 60,
        "min_stars_active": 250,
    },
    {
        "name": "tts-asr-voice-ai",
        "query": "tts speech",
        "domains": ["web-av", "agent-ops"],
        "default_type": "model",
        "min_stars_new": 80,
        "min_stars_active": 300,
    },
    {
        "name": "3d-gltf-blender-spatial",
        "query": "blender mcp",
        "domains": ["3d-game", "agent-ops"],
        "default_type": "mcp",
        "min_stars_new": 50,
        "min_stars_active": 180,
    },
    {
        "name": "webgpu-geospatial-viz",
        "query": "webgpu 3d",
        "domains": ["3d-game", "web-av"],
        "default_type": "library",
        "min_stars_new": 60,
        "min_stars_active": 220,
    },
]

DOMAIN_KEYWORDS: dict[str, tuple[str, ...]] = {
    "web-av": (
        "react", "typescript", "video", "audio", "tts", "asr", "speech", "ffmpeg",
        "remotion", "gsap", "animation", "subtitle", "maplibre", "deck.gl", "canvas", "svg"
    ),
    "3d-game": (
        "3d", "threejs", "three.js", "webgl", "webgpu", "blender", "unity", "unreal",
        "godot", "mesh", "gltf", "glb", "gaussian", "splat", "shader", "spatial", "cad", "game"
    ),
    "agent-ops": (
        "agent", "mcp", "cli", "workflow", "orchestration", "codex", "fastapi", "redis",
        "celery", "queue", "worker", "scipy", "numpy", "harness", "context", "sandbox", "server"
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


def sanitize_text(text: str) -> str:
    cleaned = re.sub(r"[\x00-\x1f\x7f]", " ", text or "")
    cleaned = re.sub(r"<[^>]+>", "", cleaned)
    return re.sub(r"\s+", " ", cleaned).strip()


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
    curl_bin = shutil.which("curl")

    if curl_bin:
        cmd = [
            curl_bin, "-fsSL", "--max-time", "12",
            "-H", "Accept: application/vnd.github+json",
            "-H", "X-GitHub-Api-Version: 2022-11-28",
            "-A", USER_AGENT,
        ]
        if token:
            cmd.extend(["-H", f"Authorization: Bearer {token}"])
        cmd.append(url)
        for attempt in range(2):
            res = subprocess.run(cmd, text=True, capture_output=True)
            if res.returncode == 0 and res.stdout:
                try:
                    return json.loads(res.stdout).get("items", [])
                except json.JSONDecodeError:
                    return []
            time.sleep(3 * (attempt + 1))
        return []

    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": USER_AGENT,
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            return json.loads(resp.read().decode("utf-8")).get("items", [])
    except Exception as e:
        print(f"[daily_scan] Request error: {e}", file=sys.stderr)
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
    if any(k in blob for k in ("tts", "asr", "checkpoint", "weights", "gaussian", "diffusion", "voice")):
        return "model"
    if any(k in blob for k in ("workflow", "agent", "harness", "skill", "orchestrat")):
        return "workflow"
    return default_type


def build_candidate(repo: dict[str, Any], profile: dict[str, Any], track: str, today: str) -> dict[str, Any]:
    full_name = repo["full_name"]
    name = repo["name"]
    desc = sanitize_text(repo.get("description") or "No description provided.")
    domains = infer_domains(repo, profile["domains"])
    inferred_type = infer_type(repo, profile["default_type"])
    topics = (repo.get("topics") or [])[:8]

    owner_login = (repo.get("owner") or {}).get("login") or full_name.split("/")[0]
    origin = "official" if owner_login.lower() in KNOWN_OFFICIAL_ORGS else "community"
    maintainer = owner_login if origin == "official" else f"@{owner_login}"
    return {
        "id": slugify(name),
        "origin": origin,
        "maintainer": maintainer,
        "repo_full_name": full_name,
        "task": desc[:150],
        "tool": name,
        "type": inferred_type,
        "domains": domains,
        "tags": topics or [profile["name"]],
        "when_to_use": f"TODO(review): 当任务涉及 {desc[:100]} 且需要专用开源方案时评估选用。",
        "avoid_fallback": "TODO(review): 补充大模型在无该工具时常见的低质退化做法。",
        "invoke_hint": f"git clone {repo['html_url']}  # inspect README for CLI/MCP/package quickstart",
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
        lines.append("No new qualifying repositories discovered today.")
    else:
        lines.extend([
            "## Newly Discovered Candidates",
            "",
            "| ID | Origin | Repo | Type | Domains | Stars | Track | Description |",
            "| --- | --- | --- | --- | --- | ---: | --- | --- |",
        ])
        for item in sorted(new_items, key=lambda x: x["metrics"]["stars"], reverse=True):
            doms = ", ".join(item["domains"])
            desc = item["task"].replace("|", "/").replace("\n", " ")[:95]
            lines.append(
                f"| `{item['id']}` | {'🏛️ Official' if item.get('origin') == 'official' else '🌱 ' + item.get('maintainer', 'Community')} | [{item['repo_full_name']}]({item['source_url']}) "
                f"| `{item['type']}` | `{doms}` | {item['metrics']['stars']} "
                f"| {item['metrics']['track']} | {desc} |"
            )
        lines.extend([
            "",
            "## One-Command Maintainer Review",
            "",
            "```bash",
            "python3 scripts/merge_candidate.py --list",
            "python3 scripts/merge_candidate.py --approve <id> --domains web-av,agent-ops",
            "python3 scripts/merge_candidate.py --reject <id> --reason 'out of scope'",
            "```",
        ])
    SUMMARY_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Daily GitHub vertical tool scanner")
    parser.add_argument("--per-page", type=int, default=4, help="Results fetched per query track")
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
    delay = 0.8 if token else 4.5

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
    by_repo: dict[str, dict[str, Any]] = {}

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
                if not (repo.get("description") or "").strip():
                    continue
                full_lower = repo["full_name"].lower()
                if full_lower in skip_repos:
                    continue
                if full_lower in by_repo:
                    # Merge inferred domains if discovered across multiple vertical profiles
                    extra_doms = infer_domains(repo, profile["domains"])
                    for d in extra_doms:
                        if d not in by_repo[full_lower]["domains"]:
                            by_repo[full_lower]["domains"].append(d)
                    continue

                cand = build_candidate(repo, profile, track_name, today)
                if cand["id"] in existing_ids or any(c["id"] == cand["id"] for c in pending_list) or any(c["id"] == cand["id"] for c in newly_added):
                    cand["id"] = slugify(repo["full_name"].replace("/", "-"))
                by_repo[full_lower] = cand
                pending_list.append(cand)
                newly_added.append(cand)

            time.sleep(delay)

    pending_list.sort(key=lambda x: x.get("metrics", {}).get("stars", 0), reverse=True)

    if newly_added or not CANDIDATES_PATH.exists():
        save_json(CANDIDATES_PATH, {
            "generated_at": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "scanner_version": "1.2.0",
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
