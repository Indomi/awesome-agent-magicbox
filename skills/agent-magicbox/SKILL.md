---
name: agent-magicbox
description: Domain-aware vertical tool routing skill for AI Agents across Web/AV, 3D/Game, and Agent Ops. Use whenever planning architecture or choosing libraries, CLIs, MCP servers, speech/3D models, or backend stacks so the agent selects battle-tested tools, pairs required companion infrastructure, distinguishes official vs. community packages, and blocks low-quality LLM fallbacks.
---

# Agent Magicbox

Route technical tasks to verified **official** stacks and **community** accelerators without wasting context tokens or falling prey to naive keyword mismatches.

## Why Not Keyword Matching Alone?

User prompts usually describe **symptoms or end goals** ("200k map points freeze the browser", "2-minute video API times out with 504", "flange with 4 counterbore holes for 3D printing") rather than tool names (`deck.gl`, `Celery`, `Sculta`). Route by **intent playbooks, companion dependencies, and constraint decision trees** instead of literal keyword grep.

## Routing Protocol (Choose Fast Path A or Path B)

### Path A — Shell-Capable Agents (Lowest Context Cost: ~350 Tokens)
Run the bundled zero-dependency hybrid router (combines symptom-to-concept expansion, intent playbooks, companion co-retrieval, and disambiguation trees):

```bash
python3 scripts/route.py "<user task or symptom>" --top 5
```

Add `--official-only` when strict enterprise policy forbids third-party community packages, or `--json` for structured output.

### Path B — Read-Only Agents (Progressive Semantic Read)
1. **Read `references/registry/index.json` first**:
   - Match the user's goal against **`intent_playbooks`** (to catch multi-stage pipelines and hidden `companion_ops` like async queues).
   - Consult **`decision_trees`** whenever multiple tools share a domain (e.g., parametric CAD `sculta` vs. `.blend`/Cycles `blender-cli` vs. browser `three-r3f` vs. 3DGS `gaussian-splat-lite`).
   - Scan **`micro_catalog`** (1-line semantic digest of every tool) so no tool is missed due to vocabulary mismatch.
2. **Load only the selected domain shard(s)** (`references/registry/domains/<domain>.json`) to inspect full `when_to_use`, `avoid_fallback`, and `invoke_hint`.

## Provenance & Guardrail Rules

1. **Official (`origin: "official"`) vs. Community (`origin: "community"`)**:
   - Anchor core architecture on `official` upstream tools (`React+TS`, `Remotion`, `FFmpeg`, `Blender CLI`, `FastAPI`, `Redis+Celery`, `Qwen3-TTS`, `OpenAI Codex`, `DeepSeek Harness`).
   - Layer `community` tools (`Sculta`, `dsh-context`, `WhisperX`, `video-shotcraft`, `ffmpeg-skill`, `XERJ`, `speech.cpp`) when their agent-native contract offers decisive speed, token, or alignment wins, respecting user supply-chain policy on third-party scripts.
2. **Enforce `avoid_fallback`**: Never degrade to the anti-patterns explicitly banned in the matched entries.
