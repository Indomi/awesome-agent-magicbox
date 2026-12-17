# awesome-agent-magicbox

> **Agent-First Tool Routing Skill + Human-Friendly Visual Explorer**

`awesome-agent-magicbox` is a curated, continuously discovered tool routing registry designed primarily for AI Agents via `SKILL.md` progressive disclosure, while automatically rendering an interactive static web explorer (`docs/index.html`) for human browsing and review.

## Architecture

```text
awesome-agent-magicbox/
├── SKILL.md                        # Agent entry point (progressive disclosure protocol)
├── registry/
│   ├── tools.json                  # Canonical Single Source of Truth (supports multi-domain tags)
│   ├── index.json                  # Generated lightweight domain router & metadata
│   └── domains/                    # Generated per-domain views for low-token Agent reads
│       ├── web-av.json
│       ├── 3d-game.json
│       └── agent-ops.json
├── pending/
│   ├── candidates.json             # Daily GitHub scan staging buffer (never auto-merged)
│   ├── daily_summary.md            # Human-readable daily diff & discovery digest
│   └── seen_repos.json             # Deduplication ledger (approved / rejected / seen)
├── scripts/
│   ├── daily_scan.py               # Dual-track GitHub scanner (MCP, CLI, 3D, TTS/ASR, AV, Ops)
│   ├── merge_candidate.py          # One-command approve/reject CLI with multi-domain support
│   └── build_views.py              # Projects tools.json -> domains/*.json, index.json, docs/
├── docs/
│   ├── index.html                  # Interactive visual explorer (GitHub Pages ready)
│   └── data.json                   # Structured payload powering the web explorer
└── .github/workflows/
    ├── daily-update.yml            # Runs daily at UTC 01:00 and commits only on real changes
    └── deploy-pages.yml            # Auto-deploys docs/ to GitHub Pages on registry updates
```

## Quick Start

### 1. Use as an Agent Skill
Point your Agent / Skill loader at this repository (reading `SKILL.md` first, then `registry/index.json` and the matching `registry/domains/*.json`).

### 2. Review & Merge Daily Discoveries
```bash
# View pending candidates discovered by GitHub Actions
python3 scripts/merge_candidate.py --list

# Approve a candidate into one or multiple domains
python3 scripts/merge_candidate.py --approve <candidate-id> --domains web-av,agent-ops

# Reject a noisy candidate so it never reappears
python3 scripts/merge_candidate.py --reject <candidate-id> --reason "out of scope"
```

### 3. Enable Automated Daily Scan & Visual Webpage on GitHub
1. Push this repository to GitHub (`git init && git add . && git commit -m "init" && git push`).
2. In **Settings -> Actions -> General -> Workflow permissions**, ensure **Read and write permissions** is enabled (already declared in `daily-update.yml`).
3. In **Settings -> Pages**, set **Source** to **GitHub Actions** to publish `docs/index.html` automatically.
4. *(Optional)* Add an `OPENAI_API_KEY` repository secret if you want `daily_scan.py` to draft richer `when_to_use` / `avoid_fallback` notes via LLM; otherwise it uses deterministic rule-based templates with zero external API keys required.
