---
name: agent-magicbox
description: Domain-aware vertical tool routing skill for AI Agents across Web/AV, 3D/Game, and Agent Ops. Use whenever choosing libraries, CLIs, MCP servers, speech/3D models, or backend stacks (such as React+TS, Remotion, GSAP, Three.js+R3F, MapLibre+deck.gl, FFmpeg, WhisperX, Qwen3-TTS, Blender/Unity CLI, FastAPI, Celery, NumPy/SciPy) so the agent selects specialized tools and avoids low-quality fallbacks. Do NOT use for plain conversational Q&A that involves no technical stack or tool execution.
---

# Agent Magicbox

Route specialized technical tasks to battle-tested libraries, CLIs, models, and workflows using progressive disclosure instead of falling back to brittle built-ins.

## When to Use

- Choosing a frontend, motion, visualization, or programmatic video stack (`web-av`)
- Generating, converting, rendering, or automating 3D scenes, spatial layers, or game engine builds (`3d-game`)
- Speech synthesis (TTS), word-aligned transcription/diarization (ASR), or media transcoding pipelines (`web-av`, `agent-ops`)
- Designing backend APIs, distributed async queues, numerical/scientific computing, or multi-step coding agent workflows (`agent-ops`)

## Instructions

1. **Inspect the lightweight domain router first**:
   Read `references/registry/index.json` (relative to this skill directory) and match the task against each domain's `scope` and `trigger_keywords`.
2. **Load only the matching domain shard(s)**:
   Read `references/registry/domains/<domain>.json`. Cross-domain tools (such as `maplibre-deckgl`, `three-r3f`, `ffmpeg`, `whisperx`, `qwen3-tts`) are pre-projected into every applicable domain shard, so loading one shard gives complete coverage for that domain.
3. **Enforce routing rules**:
   - Select tools whose `when_to_use` matches the task requirements.
   - Strictly obey `avoid_fallback` to block common quality regressions (for example, do not render data videos frame-by-frame with Pillow when `Remotion` applies; do not fake 3D or parse meshes with regex when `Three.js + R3F` or `Blender CLI` applies).
   - Start execution from `invoke_hint` and verify version/arguments against `source_url` if needed.

## Schema Fields

Each entry in `references/registry/domains/<domain>.json` provides:
`id`, `task`, `tool`, `type` (`library` | `cli` | `model` | `workflow` | `mcp` | `infra`), `domains`, `tags`, `when_to_use`, `avoid_fallback`, `invoke_hint`, `source_url`, and `last_verified`.
