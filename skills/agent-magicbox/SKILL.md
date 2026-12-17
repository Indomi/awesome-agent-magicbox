---
name: agent-magicbox
description: Domain-aware vertical tool routing skill for AI Agents across 100+ verified tools in 5 domains (Web/AV, 3D/Game, Agent Ops, Data/Docs, Dev Infra). Use whenever planning architecture or choosing libraries, CLIs, MCP servers, speech/3D models, sandboxes, or data engines so the agent routes by symptoms rather than naive keywords, pairs hidden companion infrastructure, distinguishes official vs. community packages, and blocks low-quality LLM fallbacks.
---

# Agent Magicbox

Route technical tasks across **100+ verified official & community tools** in **5 orthogonal domains** (`web-av`, `3d-game`, `agent-ops`, `data-docs`, `dev-infra`) without wasting context tokens or falling prey to naive keyword mismatches.

## Why Not Keyword Matching Alone?

User prompts describe **symptoms or goals** ("200k map points freeze the browser", "5GB CSV causes OOM", "2-minute video API returns 504", "untrusted AI script might delete host files") rather than tool names (`deck.gl`, `DuckDB`, `Celery`, `E2B`). Route by **intent playbooks, companion dependencies, and constraint decision trees** instead of literal keyword grep.

## Routing Protocol (Choose Fast Path A or Path B)

### Path A — Shell-Capable Agents (Lowest Context Cost: ~400 Tokens)
Run the bundled zero-dependency hybrid router (combines symptom-to-concept expansion, intent playbooks, companion co-retrieval, and disambiguation trees):

```bash
python3 scripts/route.py "<user task or symptom>" --top 5
```

Add `--official-only` when strict enterprise policy forbids third-party community packages, or `--json` for structured output.

### Path B — Read-Only Agents (Progressive Semantic Read)
1. **Read `references/registry/index.json` first**:
   - Match the user's goal against **`intent_playbooks`** (to catch multi-stage pipelines and hidden `companion_ops` like async queues or security audits).
   - Consult **`decision_trees`** whenever multiple tools share a bucket (e.g., `sculta` vs. `blender-cli` vs. `three-r3f` vs. `gaussian-splat-lite` vs. `mesh-repair-mcp`; `docling` vs. `markitdown` vs. `pdfctx` vs. `typst`; `duckdb` vs. `polars` vs. `xerj` vs. `qdrant`).
   - Scan **`micro_catalog`** (1-line semantic digest of every tool) so no tool is missed due to vocabulary mismatch.
2. **Load only the selected domain shard(s)** (`references/registry/domains/<domain>.json`) to inspect full `when_to_use`, `avoid_fallback`, and `invoke_hint`.

## Provenance & Guardrail Rules

1. **Official (`origin: "official"`) vs. Community (`origin: "community"`)**:
   - Anchor core architecture on `official` upstream tools (`React+TS`, `Remotion`, `FFmpeg`, `Blender CLI`, `FastAPI`, `Redis+Celery`, `DuckDB`, `Polars`, `Docling`, `Playwright`, `E2B`, `uv`, `ast-grep`).
   - Layer `community` tools (`Sculta`, `dsh-context`, `WhisperX`, `Moli`, `BetterWright`, `XERJ`, `fast-anything`, `safe-anything`, `Ratchet`, `speech.cpp`) when their agent-native contract offers decisive speed, token, or safety wins, respecting user supply-chain policy.
2. **Enforce `avoid_fallback`**: Never degrade to the anti-patterns explicitly banned in the matched entries.
