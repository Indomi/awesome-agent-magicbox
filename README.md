# awesome-agent-magicbox

> **Agent-First Vertical Tool Routing Skill + Human-Friendly Visual Explorer**

`awesome-agent-magicbox` curates battle-tested libraries, CLIs, AI models, MCP servers, and backend stacks across **Web & AV**, **3D & Game**, and **Agent & Ops**.

Following the standard multi-skill repository convention (`anthropics/skills`, `vercel-labs/agent-skills`), the installable Agent Skill is strictly isolated inside **`skills/agent-magicbox/`** — ensuring `npx skills add` installs **only** the lean `SKILL.md` and runtime JSON routing shards, never bloating the Agent's skill folder with the GitHub Pages website (`docs/`), scraper scripts (`scripts/`), or unverified daily discoveries (`pending/`).

## One-Command Skill Installation

```bash
# Works with Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot, Windsurf, etc.
npx skills add Indomi/awesome-agent-magicbox

# Or target the skill explicitly
npx skills add Indomi/awesome-agent-magicbox --skill agent-magicbox
```

**Human Visual Explorer**: [https://indomi.github.io/awesome-agent-magicbox/](https://indomi.github.io/awesome-agent-magicbox/)

## Repository Architecture

```text
awesome-agent-magicbox/
├── skills/
│   └── agent-magicbox/                   # [DISTRIBUTED TO AGENTS] Pure, lightweight Skill package
│       ├── SKILL.md                      # Frontmatter name matches folder (`agent-magicbox`)
│       └── references/
│           └── registry/
│               ├── index.json            # Generated lightweight domain router
│               └── domains/              # Generated per-domain shards for low-token reads
│                   ├── web-av.json
│                   ├── 3d-game.json
│                   └── agent-ops.json
├── registry/                             # [MAINTAINER SSOT] Not installed into end-user Agents
│   ├── tools.json                        # Canonical tool database (supports multi-domain tags)
│   └── domains_meta.json                 # Domain scopes & trigger keywords
├── pending/                              # [STAGING BUFFER] Physical isolation from installed Skill
│   ├── candidates.json                   # Daily GitHub discoveries awaiting human review
│   ├── daily_summary.md                  # Daily Markdown diff & review commands
│   └── seen_repos.json                   # Persistent deduplication ledger
├── scripts/                              # [AUTOMATION] Maintainer CLI & projection builders
│   ├── daily_scan.py                     # Dual-track GitHub vertical scanner
│   ├── merge_candidate.py                # One-command approve / reject CLI
│   └── build_views.py                    # Projects registry/tools.json -> skills/ & docs/
├── docs/                                 # [HUMAN WEB UI] GitHub Pages interactive explorer
│   ├── index.html
│   └── data.json
└── .github/workflows/
    ├── daily-update.yml                  # Runs daily at 01:00 UTC; commits only on real diffs
    └── deploy-pages.yml                  # Auto-publishes docs/ to GitHub Pages
```

## Maintainer Workflow

```bash
# 1. View daily discovered candidates
python3 scripts/merge_candidate.py --list

# 2. Approve a candidate into one or multiple domains (auto-updates skills/ & docs/)
python3 scripts/merge_candidate.py --approve <candidate-id> --domains web-av,agent-ops

# 3. Permanently ignore an irrelevant candidate
python3 scripts/merge_candidate.py --reject <candidate-id> --reason "out of scope"

# 4. Rebuild projections manually after editing registry/tools.json
python3 scripts/build_views.py
```
