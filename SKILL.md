---
name: awesome-agent-magicbox
description: Domain-aware tool routing skill for AI Agents. Use whenever selecting specialized libraries, CLIs, MCP servers, AI models, or backend stacks across Web/AV, 3D/Game, and Agent Ops tasks so the agent picks battle-tested tools and avoids low-quality fallbacks.
---

# awesome-agent-magicbox

A structured, progressive-disclosure tool routing registry for AI Agents. Instead of guessing or falling back to primitive built-ins, consult this registry to pick the right specialized tool for each task.

## Progressive Disclosure Routing Protocol

1. **Read the lightweight index first**: Open `registry/index.json` to identify which domain(s) match the user's task (`web-av`, `3d-game`, `agent-ops`).
2. **Load only the relevant domain table(s)**: Read `registry/domains/<domain>.json`. Because a single tool may span multiple domains (e.g., `maplibre-deckgl` bridges `web-av` and `3d-game`, `ffmpeg` bridges `web-av` and `agent-ops`), every domain file already contains all tools tagged for that domain.
3. **Apply `when_to_use` and enforce `avoid_fallback`**:
   - Match the task against `when_to_use`.
   - Strictly obey `avoid_fallback` to prevent quality degradation (for example, do not draw complex UI/charts with Pillow or hand-write raw Canvas shaders when a dedicated library or CLI applies).
   - Use `invoke_hint` as the starting command or package entrypoint.
4. **Never read `pending/` during normal execution**: `pending/candidates.json` contains unverified GitHub discoveries awaiting human review. Do not route production tasks to `pending/` entries.

## Multi-Domain Design

- **Single Source of Truth (SSOT)**: All canonical tool entries live in `registry/tools.json`, where each entry carries a `domains` array (one or more domain IDs).
- **Domain Views**: `registry/domains/*.json` and `registry/index.json` are generated projections built via `python3 scripts/build_views.py`. Never hand-edit `registry/domains/*.json` directly; edit `registry/tools.json` or use `scripts/merge_candidate.py`.

## Schema Reference

Each tool entry contains:
- `id`: Stable kebab-case identifier
- `task`: Core problem the tool solves
- `tool`: Canonical tool/stack name
- `type`: `library` | `cli` | `model` | `workflow` | `mcp` | `infra`
- `domains`: Array of applicable domain IDs (`web-av`, `3d-game`, `agent-ops`)
- `tags`: Searchable capability tags
- `when_to_use`: Clear positive trigger criteria
- `avoid_fallback`: Explicit anti-patterns the agent must avoid
- `invoke_hint`: Minimal CLI/package invocation reference
- `source_url`: Official repository or documentation URL
- `last_verified`: ISO date (`YYYY-MM-DD`) of last human verification

## Maintenance Commands (For Maintainers)

- Scan GitHub for new high-signal tools: `python3 scripts/daily_scan.py`
- List pending candidates: `python3 scripts/merge_candidate.py --list`
- Approve candidate into one or more domains: `python3 scripts/merge_candidate.py --approve <id> --domains web-av,agent-ops`
- Reject candidate permanently: `python3 scripts/merge_candidate.py --reject <id> --reason "duplicate"`
- Rebuild domain tables, index, and visual web data: `python3 scripts/build_views.py`
