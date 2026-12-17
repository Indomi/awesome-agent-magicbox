<div align="center">

<img src="./assets/banner.svg" alt="Awesome Agent Magicbox Banner" width="100%" />

<br />

# Awesome Agent Magicbox

**Drop-in vertical tool routing `SKILL.md` for AI coding agents — with explicit anti-fallback guardrails and a live visual studio for humans.**

Works with **Claude Code** · **OpenAI Codex** · **Cursor** · **Gemini CLI** · **GitHub Copilot** · **Windsurf**

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![Tools Count](https://img.shields.io/badge/Curated_Tools-22_Verified-10b981?style=flat-square)](./registry/tools.json)
[![Live Studio](https://img.shields.io/badge/Visual_Studio-Preview_Light_%26_Dark-6366f1?style=flat-square&logo=github)](https://indomi.github.io/awesome-agent-magicbox/)
[![Daily Scan](https://img.shields.io/github/actions/workflow/status/Indomi/awesome-agent-magicbox/daily-update.yml?branch=main&style=flat-square&label=Daily%20Discovery)](https://github.com/Indomi/awesome-agent-magicbox/actions/workflows/daily-update.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-f59e0b?style=flat-square)](./LICENSE)

[**🚀 10-Second Install**](#-run-it-in-10-seconds) · [**🌐 Live Visual Studio**](https://indomi.github.io/awesome-agent-magicbox/) · [**🧠 Where It Fits**](#-where-magicbox-fits-in-your-agent-stack) · [**🧩 Collection**](#-collection) · [**📐 Entry Anatomy**](#-whats-inside-each-routing-entry)

**English** · [**简体中文**](./README.zh-CN.md)

</div>

---

## 🧠 Where Magicbox Fits in Your Agent Stack

Modern agentic engineering relies on plain, structured files that LLMs read natively without fragile glue code:

| File / Layer | Who reads it | What it defines |
| :--- | :--- | :--- |
| `AGENTS.md` / `CLAUDE.md` | Coding agents | How to build, lint, and test the current repository |
| `DESIGN.md` | UI / Design agents | Visual tokens, typography, surfaces, and aesthetic rules |
| **`agent-magicbox` (`SKILL.md`)** | **Tool-routing agents** | **Which specialized library, CLI, model, or MCP stack to pick — and which primitive LLM fallbacks to block** |

Left unguided, coding agents routinely **degrade to toy shortcuts**: drawing video frames with Python `Pillow` instead of **Remotion**, generating robotic speech with `pyttsx3` instead of **Qwen3-TTS**, mounting 50,000 raw DOM nodes on a map instead of **MapLibre GL + deck.gl**, or blocking HTTP workers on 5-minute renders instead of **Redis + Celery**. Magicbox eliminates that failure mode with progressive, token-lean routing shards.

---

## 🚀 Run It in 10 Seconds

Install the isolated skill folder (`skills/agent-magicbox` — ~15 KB, zero web or scraper bloat) into your coding agent:

```bash
npx skills add Indomi/awesome-agent-magicbox
```

Then prompt your agent naturally:

> *"Turn this podcast WAV and JSON transcript into a 60fps 1080p highlight clip with word-accurate karaoke captions and natural bilingual intro narration."*

| Stage | ❌ Unguided LLM Fallback | ✅ Routed via `agent-magicbox` |
| :--- | :--- | :--- |
| **1. Speech & Alignment** | Coarse segment timestamps + robotic `espeak`/`pyttsx3` | **WhisperX** (phoneme word alignment) + **Qwen3-TTS** |
| **2. Motion Composition** | Frame-by-frame `Pillow` / `OpenCV` rectangle loops | **Remotion** (declarative React components & spring easing) |
| **3. Encoding & Queueing** | Synchronous blocking Python subprocess | **FFmpeg** (`libx264` CRF muxing) + **Redis + Celery** workers |

---

## 🌟 Featured Cross-Domain Pipelines

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>🎬 Programmatic Video &amp; Speech Studio</h4>
      <p><code>WhisperX</code> → <code>Qwen3-TTS</code> → <code>Remotion</code> → <code>FFmpeg</code></p>
      <p><sub>Batch-produce word-synced captioned explainers, product launches, and multilingual shorts from structured JSON with zero manual timeline editing.</sub></p>
    </td>
    <td width="50%" valign="top">
      <h4>🌍 Million-Point 3D Geospatial Twin</h4>
      <p><code>React + TS</code> → <code>MapLibre GL + deck.gl</code> → <code>FastAPI</code></p>
      <p><sub>Render live fleet telemetry, hexbin extrusions, and corridor arcs at 60fps on open-source vector basemaps without API-key lock-in.</sub></p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h4>🧊 Headless 3D Mesh &amp; Game Build CI</h4>
      <p><code>Blender CLI</code> → <code>Python + NumPy/SciPy</code> → <code>Unity CLI</code></p>
      <p><sub>Automate procedural mesh decimation, GLB material baking, Cycles renders, and headless multi-platform Unity batchmode builds.</sub></p>
    </td>
    <td width="50%" valign="top">
      <h4>⚡ Production Async Inference Backbone</h4>
      <p><code>FastAPI</code> → <code>Redis + Celery</code> → <code>Codex + Agent Workflow</code></p>
      <p><sub>Expose heavy 3D, media, and ML workloads behind typed OpenAPI gateways with distributed worker retries and sandboxed test verification.</sub></p>
    </td>
  </tr>
</table>

---

## 🧩 Collection

> 🖥️ **Browse visually in Void-Dark or Paper-Editorial Light mode**: [**indomi.github.io/awesome-agent-magicbox**](https://indomi.github.io/awesome-agent-magicbox/) — test prompts in the **Live Routing Simulator**, copy single drop-in rules, or bundle multiple tools into an `AGENTS.md` snippet.

<!-- MAGICBOX_CATALOG_START -->

### 🎬 Web, Motion & Audio/Video (`web-av` · 14 — 🏛️ Official 9 / 🌱 Community 5)

_Interactive web UI, motion graphics, geospatial WebGL visualization, programmatic video rendering, TTS/ASR speech pipelines, and media transcoding._

#### 🏛️ Official & Core Upstream

- ⚛️ **[React + TypeScript](https://react.dev/)** `🏛️ Official · Meta / Microsoft` · `library` — Build type-safe interactive web applications, multi-view dashboards, and componentized UIs
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when building maintainable SPAs, interactive dashboards, stateful forms, or modular frontend architectures.
  - 🚫 **Avoid fallback**: Do not stitch raw HTML strings with jQuery or dump untyped monolithic scripts for complex stateful UIs.
  - 💻 **Quickstart**: `npm create vite@latest my-app -- --template react-ts`
  </details>
- 🎬 **[Remotion](https://github.com/remotion-dev/remotion)** `🏛️ Official · Remotion (remotion-dev)` · `library` — Programmatically author and render data-driven or templated MP4/WebM videos using React components
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when batch-rendering dynamic data videos, product demos, or word-synced captioned motion graphics.
  - 🚫 **Avoid fallback**: Do not draw text and rectangles frame-by-frame with Python Pillow/OpenCV—it lacks typography, layout, and easing.
  - 💻 **Quickstart**: `npx create-video@latest && npx remotion render src/index.ts MyComp out/video.mp4`
  </details>
- ✨ **[GSAP (GreenSock Animation Platform)](https://github.com/greensock/GSAP)** `🏛️ Official · GreenSock / Webflow` · `library` — Orchestrate high-framerate web timelines, scroll-linked motion (ScrollTrigger), and SVG morphing
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for multi-stage timeline choreography, scroll-scrubbed parallax, micro-interactions, and complex SVG motion.
  - 🚫 **Avoid fallback**: Do not nest fragile setTimeout chains or bloated CSS keyframes for multi-step choreographed sequences.
  - 💻 **Quickstart**: `npm install gsap`
  </details>
- 🧊 **[Three.js + React Three Fiber](https://github.com/pmndrs/react-three-fiber)** `🏛️ Official · Three.js & Poimandres` · `library` · `🔀 +3d-game` — Build declarative interactive 3D scenes, product configurators, custom shaders, and WebGL/WebGPU experiences
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when embedding interactive 3D models, spatial scenes, particle/shader effects, or browser 3D games.
  - 🚫 **Avoid fallback**: Do not fake 3D perspective on a 2D Canvas or write raw WebGL boilerplate from scratch.
  - 💻 **Quickstart**: `npm install three @react-three/fiber @react-three/drei`
  </details>
- 🌍 **[MapLibre GL + deck.gl](https://github.com/visgl/deck.gl)** `🏛️ Official · MapLibre & OpenJS vis.gl` · `library` · `🔀 +3d-game` — Render open-source vector basemaps overlaid with million-point GPU-accelerated geospatial & 3D layers
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for large-scale trajectories, heatmaps, 3D hexbin/building extrusions, logistics corridors, and key-free vector maps.
  - 🚫 **Avoid fallback**: Do not mount thousands of unclustered DOM markers or static SVG paths that freeze the browser main thread.
  - 💻 **Quickstart**: `npm install maplibre-gl @deck.gl/core @deck.gl/layers @deck.gl/mapbox`
  </details>
- 🗣️ **[Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS)** `🏛️ Official · Alibaba Qwen (QwenLM)` · `model` · `🔀 +agent-ops` — Synthesize natural multilingual neural speech (TTS) with controllable emotion, prosody, and timbre
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for human-grade voiceovers, video narration, multilingual podcasts, and low-latency voice agent output.
  - 🚫 **Avoid fallback**: Do not fall back to robotic espeak/pyttsx3 or raw OS accessibility voices for deliverable audio.
  - 💻 **Quickstart**: `pip install qwen-tts  # or invoke via official Qwen3-TTS inference API`
  </details>
- 🎞️ **[FFmpeg](https://github.com/FFmpeg/FFmpeg)** `🏛️ Official · FFmpeg Project` · `cli` · `🔀 +agent-ops` — Automate audio/video transcoding, lossless muxing, filtergraphs, frame extraction, and multi-track mixing
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for batch encoding, format conversion, audio/video muxing, subtitle burn-in, and server-side media pipelines.
  - 🚫 **Avoid fallback**: Do not decode and rewrite video frames in pure Python loops for standard transcoding, trimming, or audio sync.
  - 💻 **Quickstart**: `ffmpeg -i input.mp4 -c:v libx264 -crf 20 -c:a aac output.mp4`
  </details>
- 🪐 **[Blender CLI](https://docs.blender.org/manual/en/latest/advanced/command_line/arguments.html)** `🏛️ Official · Blender Foundation` · `cli` · `🔀 +3d-game` — Headless Python (bpy) 3D modeling, procedural materials, GLB/FBX mesh batch processing, and Cycles/EEVEE rendering
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to batch-convert/decimate 3D assets, generate procedural geometry, or render studio-grade stills and animations headless.
  - 🚫 **Avoid fallback**: Do not fake 3D renders with 2D plotting libraries or mutate complex OBJ/glTF files with brittle regex scripts.
  - 💻 **Quickstart**: `blender -b scene.blend -P scripts/render_batch.py -- --samples 64`
  </details>
- ⚡ **[FastAPI](https://github.com/fastapi/fastapi)** `🏛️ Official · FastAPI (tiangolo)` · `library` · `🔀 +agent-ops` — Build high-throughput async Python REST/SSE/WebSocket APIs and model inference gateways with automatic OpenAPI
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when exposing AI models, Agent tools, or media pipelines as typed Pydantic-validated endpoints.
  - 🚫 **Avoid fallback**: Do not expose stdlib http.server or unvalidated ad-hoc scripts as production service endpoints.
  - 💻 **Quickstart**: `pip install 'fastapi[standard]' && fastapi dev app/main.py`
  </details>

#### 🌱 Community-Created Skills, Plugins & Engines

- 🎙️ **[WhisperX](https://github.com/m-bain/whisperX)** `🌱 Community · @m-bain` · `model` · `🔀 +agent-ops` — High-accuracy speech recognition (ASR) with phoneme-assisted word-level timestamps and speaker diarization
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for SRT/VTT subtitle generation, word-accurate video cutting/Remotion caption sync, and multi-speaker transcripts.
  - 🚫 **Avoid fallback**: Do not use unaligned coarse segment timestamps from vanilla ASR for beat-synced edits or karaoke word highlighting.
  - 💻 **Quickstart**: `whisperx audio.wav --model large-v3 --align_model WAV2VEC2_ASR_LARGE_LV60K_960H --diarize`
  </details>
- 🎥 **[video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft)** `🌱 Community · @Vincentwei1021` · `workflow` · `🔀 +agent-ops` — Cinematic Remotion video skill for coding agents with 124 shot recipe cards, motion previews, and beat sync
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when coding agents need shot-choreographed, beat-synced product promo videos built on Remotion.
  - 🚫 **Avoid fallback**: Do not let LLMs improvise flat, unchoreographed fade-in slideshow components without shot recipes.
  - 💻 **Quickstart**: `npx skills add Vincentwei1021/video-shotcraft`
  </details>
- ✂️ **[ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill)** `🌱 Community · @kajisho5` · `mcp` · `🔀 +agent-ops` — 41 local FFmpeg editing, captioning, mixing, and self-verifying QA tools packaged as an Agent Skill & MCP server
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when coding agents edit local footage and must self-verify streams, loudness, and output integrity via MCP/Skill contracts.
  - 🚫 **Avoid fallback**: Do not emit unverified multi-input filter_complex chains without automated ffprobe output verification.
  - 💻 **Quickstart**: `npx ffmpeg-skill && npx ffmpeg-skill doctor`
  </details>
- 🌌 **[Gaussian-Splat-Lite](https://github.com/WilliamLiu-1997/Gaussian-Splat-Lite)** `🌱 Community · @WilliamLiu-1997` · `library` · `🔀 +3d-game` — High-performance Three.js 3D Gaussian Splatting (3DGS) renderer on WebGPU/WebGL2 with PLY/SPZ & streaming LOD
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when rendering captured 3D Gaussian Splatting scenes (PLY/SPZ/RAD) in Three.js with WebGPU acceleration and LOD streaming.
  - 🚫 **Avoid fallback**: Do not naively polygonize million-splat 3DGS captures into bloated triangle meshes that ruin visual fidelity.
  - 💻 **Quickstart**: `npm install gaussian-splat-lite three`
  </details>
- 🔊 **[speech.cpp](https://github.com/nyosegawa/speech.cpp)** `🌱 Community · @nyosegawa` · `cli` · `🔀 +agent-ops` — Zero-Python C++/ggml local speech runtime unifying Qwen3-TTS, Qwen3-ASR, and VAD in one native binary
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for low-latency offline TTS, ASR, and VAD on edge devices, Macs, or servers without heavy Python/PyTorch stacks.
  - 🚫 **Avoid fallback**: Do not pull multi-gigabyte PyTorch/CUDA environments onto lightweight machines just for local TTS/ASR inference.
  - 💻 **Quickstart**: `curl -fsSL https://raw.githubusercontent.com/nyosegawa/speech.cpp/main/install.sh | sh`
  </details>

### 🧊 3D Graphics, Spatial & Game Engines (`3d-game` · 7 — 🏛️ Official 5 / 🌱 Community 2)

_Real-time WebGL/WebGPU 3D scenes, geospatial 3D layers, headless 3D modeling/rendering pipelines, and automated game engine builds._

#### 🏛️ Official & Core Upstream

- 🧊 **[Three.js + React Three Fiber](https://github.com/pmndrs/react-three-fiber)** `🏛️ Official · Three.js & Poimandres` · `library` · `🔀 +web-av` — Build declarative interactive 3D scenes, product configurators, custom shaders, and WebGL/WebGPU experiences
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when embedding interactive 3D models, spatial scenes, particle/shader effects, or browser 3D games.
  - 🚫 **Avoid fallback**: Do not fake 3D perspective on a 2D Canvas or write raw WebGL boilerplate from scratch.
  - 💻 **Quickstart**: `npm install three @react-three/fiber @react-three/drei`
  </details>
- 🌍 **[MapLibre GL + deck.gl](https://github.com/visgl/deck.gl)** `🏛️ Official · MapLibre & OpenJS vis.gl` · `library` · `🔀 +web-av` — Render open-source vector basemaps overlaid with million-point GPU-accelerated geospatial & 3D layers
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for large-scale trajectories, heatmaps, 3D hexbin/building extrusions, logistics corridors, and key-free vector maps.
  - 🚫 **Avoid fallback**: Do not mount thousands of unclustered DOM markers or static SVG paths that freeze the browser main thread.
  - 💻 **Quickstart**: `npm install maplibre-gl @deck.gl/core @deck.gl/layers @deck.gl/mapbox`
  </details>
- 🎮 **[Unity CLI](https://docs.unity3d.com/Manual/EditorCommandLineArguments.html)** `🏛️ Official · Unity Technologies` · `cli` · `🔀 +agent-ops` — Run headless (-batchmode) Unity scene builds, asset pipeline checks, automated tests, and multi-platform packaging
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use in CI/CD or Agent workflows to compile Unity projects, invoke C# Editor methods, run PlayMode tests, or export bundles.
  - 🚫 **Avoid fallback**: Do not rely on manual GUI clicks inside Unity Editor for repeatable builds, scene validation, or asset imports.
  - 💻 **Quickstart**: `unity-editor -batchmode -nographics -quit -projectPath . -executeMethod BuildScript.PerformBuild`
  </details>
- 🪐 **[Blender CLI](https://docs.blender.org/manual/en/latest/advanced/command_line/arguments.html)** `🏛️ Official · Blender Foundation` · `cli` · `🔀 +web-av` — Headless Python (bpy) 3D modeling, procedural materials, GLB/FBX mesh batch processing, and Cycles/EEVEE rendering
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to batch-convert/decimate 3D assets, generate procedural geometry, or render studio-grade stills and animations headless.
  - 🚫 **Avoid fallback**: Do not fake 3D renders with 2D plotting libraries or mutate complex OBJ/glTF files with brittle regex scripts.
  - 💻 **Quickstart**: `blender -b scene.blend -P scripts/render_batch.py -- --samples 64`
  </details>
- 📐 **[Python + NumPy + SciPy](https://github.com/scipy/scipy)** `🏛️ Official · NumPy & SciPy Core` · `library` · `🔀 +agent-ops` — Vectorized numerical computing, linear algebra, signal processing, statistical modeling, and optimization solvers
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for matrix operations, numerical integration, curve fitting, physics/geometry simulation, and DSP filtering.
  - 🚫 **Avoid fallback**: Do not write nested pure-Python for-loops for matrix math, FFTs, or numerical optimization.
  - 💻 **Quickstart**: `pip install numpy scipy`
  </details>

#### 🌱 Community-Created Skills, Plugins & Engines

- 🦀 **[Sculta](https://github.com/wrong-nebula/sculta)** `🌱 Community · @wrong-nebula` · `mcp` · `🔀 +agent-ops` — ~1.7 MB pure-Rust headless 3D polyhedral & CSG modeling engine built for AI agents (CLI, WASM, and 900-token MCP server)
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use first when agents need fast parametric/CSG 3D parts, watertight GLB/3MF exports, dimensioned SVG blueprints, or zero-GPU 4-view studio PNG previews (~80x faster cold start and ~3.5x fewer tokens than headless Blender).
  - 🚫 **Avoid fallback**: Do not spin up a 953 MB headless Blender bpy stack with fragile integer vertex indices for parametric CSG modeling or quick studio previews (reserve Blender CLI for .blend scenes, rigging, and Cycles path-tracing).
  - 💻 **Quickstart**: `npx -y sculta-3d eval --strict --out part.glb --render preview.png script.sculta  # MCP: npx -y -p sculta-3d sculta-mcp`
  </details>
- 🌌 **[Gaussian-Splat-Lite](https://github.com/WilliamLiu-1997/Gaussian-Splat-Lite)** `🌱 Community · @WilliamLiu-1997` · `library` · `🔀 +web-av` — High-performance Three.js 3D Gaussian Splatting (3DGS) renderer on WebGPU/WebGL2 with PLY/SPZ & streaming LOD
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when rendering captured 3D Gaussian Splatting scenes (PLY/SPZ/RAD) in Three.js with WebGPU acceleration and LOD streaming.
  - 🚫 **Avoid fallback**: Do not naively polygonize million-splat 3DGS captures into bloated triangle meshes that ruin visual fidelity.
  - 💻 **Quickstart**: `npm install gaussian-splat-lite three`
  </details>

### ⚙️ Agent Workflows, Backend & Compute Ops (`agent-ops` · 15 — 🏛️ Official 8 / 🌱 Community 7)

_Autonomous coding and multi-agent workflows, high-performance APIs, distributed task queues, scientific numerical computing, and media/data CLI automation._

#### 🏛️ Official & Core Upstream

- 🗣️ **[Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS)** `🏛️ Official · Alibaba Qwen (QwenLM)` · `model` · `🔀 +web-av` — Synthesize natural multilingual neural speech (TTS) with controllable emotion, prosody, and timbre
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for human-grade voiceovers, video narration, multilingual podcasts, and low-latency voice agent output.
  - 🚫 **Avoid fallback**: Do not fall back to robotic espeak/pyttsx3 or raw OS accessibility voices for deliverable audio.
  - 💻 **Quickstart**: `pip install qwen-tts  # or invoke via official Qwen3-TTS inference API`
  </details>
- 🎞️ **[FFmpeg](https://github.com/FFmpeg/FFmpeg)** `🏛️ Official · FFmpeg Project` · `cli` · `🔀 +web-av` — Automate audio/video transcoding, lossless muxing, filtergraphs, frame extraction, and multi-track mixing
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for batch encoding, format conversion, audio/video muxing, subtitle burn-in, and server-side media pipelines.
  - 🚫 **Avoid fallback**: Do not decode and rewrite video frames in pure Python loops for standard transcoding, trimming, or audio sync.
  - 💻 **Quickstart**: `ffmpeg -i input.mp4 -c:v libx264 -crf 20 -c:a aac output.mp4`
  </details>
- 🎮 **[Unity CLI](https://docs.unity3d.com/Manual/EditorCommandLineArguments.html)** `🏛️ Official · Unity Technologies` · `cli` · `🔀 +3d-game` — Run headless (-batchmode) Unity scene builds, asset pipeline checks, automated tests, and multi-platform packaging
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use in CI/CD or Agent workflows to compile Unity projects, invoke C# Editor methods, run PlayMode tests, or export bundles.
  - 🚫 **Avoid fallback**: Do not rely on manual GUI clicks inside Unity Editor for repeatable builds, scene validation, or asset imports.
  - 💻 **Quickstart**: `unity-editor -batchmode -nographics -quit -projectPath . -executeMethod BuildScript.PerformBuild`
  </details>
- 📐 **[Python + NumPy + SciPy](https://github.com/scipy/scipy)** `🏛️ Official · NumPy & SciPy Core` · `library` · `🔀 +3d-game` — Vectorized numerical computing, linear algebra, signal processing, statistical modeling, and optimization solvers
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for matrix operations, numerical integration, curve fitting, physics/geometry simulation, and DSP filtering.
  - 🚫 **Avoid fallback**: Do not write nested pure-Python for-loops for matrix math, FFTs, or numerical optimization.
  - 💻 **Quickstart**: `pip install numpy scipy`
  </details>
- ⚡ **[FastAPI](https://github.com/fastapi/fastapi)** `🏛️ Official · FastAPI (tiangolo)` · `library` · `🔀 +web-av` — Build high-throughput async Python REST/SSE/WebSocket APIs and model inference gateways with automatic OpenAPI
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when exposing AI models, Agent tools, or media pipelines as typed Pydantic-validated endpoints.
  - 🚫 **Avoid fallback**: Do not expose stdlib http.server or unvalidated ad-hoc scripts as production service endpoints.
  - 💻 **Quickstart**: `pip install 'fastapi[standard]' && fastapi dev app/main.py`
  </details>
- 📬 **[Redis + Celery](https://github.com/celery/celery)** `🏛️ Official · Redis & Celery Project` · `infra` — Distributed async task queues, long-running render/inference job scheduling, retries, and state caching
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to decouple multi-minute jobs (video rendering, headless 3D renders, batch ASR/TTS) with retries and worker scaling.
  - 🚫 **Avoid fallback**: Do not block HTTP request threads on multi-minute jobs or use in-memory dicts/threads as production job queues.
  - 💻 **Quickstart**: `celery -A tasks worker --loglevel=info --concurrency=4`
  </details>
- 🤖 **[Codex + Agent Workflow](https://github.com/openai/codex)** `🏛️ Official · OpenAI` · `workflow` — Multi-step repository-scale code generation, automated refactoring, sandboxed test verification, and MCP orchestration
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when a Coding Agent needs to plan, edit across files, run test suites, invoke MCP tools, and self-verify in a loop.
  - 🚫 **Avoid fallback**: Do not cram multi-file architecture changes into a single unverified one-shot prompt completion without tool feedback.
  - 💻 **Quickstart**: `codex exec --full-auto 'Run tests and fix failing modules'`
  </details>
- 🔌 **[DeepSeek Harness (dsh)](https://github.com/deepseek-ai/deepseek-harness)** `🏛️ Official · DeepSeek AI (deepseek-ai)` · `workflow` — Open-source 'everything-is-a-plugin' multi-agent harness and spatiotemporal orchestration runtime
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when assembling plugin-extensible multi-agent fleets, web consoles, scheduled tasks, and context plugins like dsh-context.
  - 🚫 **Avoid fallback**: Do not hand-roll fragile bespoke multi-process agent state machines and UI shells from scratch.
  - 💻 **Quickstart**: `npx @deepseek-ai/dsh web`
  </details>

#### 🌱 Community-Created Skills, Plugins & Engines

- 🎙️ **[WhisperX](https://github.com/m-bain/whisperX)** `🌱 Community · @m-bain` · `model` · `🔀 +web-av` — High-accuracy speech recognition (ASR) with phoneme-assisted word-level timestamps and speaker diarization
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for SRT/VTT subtitle generation, word-accurate video cutting/Remotion caption sync, and multi-speaker transcripts.
  - 🚫 **Avoid fallback**: Do not use unaligned coarse segment timestamps from vanilla ASR for beat-synced edits or karaoke word highlighting.
  - 💻 **Quickstart**: `whisperx audio.wav --model large-v3 --align_model WAV2VEC2_ASR_LARGE_LV60K_960H --diarize`
  </details>
- 🦀 **[Sculta](https://github.com/wrong-nebula/sculta)** `🌱 Community · @wrong-nebula` · `mcp` · `🔀 +3d-game` — ~1.7 MB pure-Rust headless 3D polyhedral & CSG modeling engine built for AI agents (CLI, WASM, and 900-token MCP server)
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use first when agents need fast parametric/CSG 3D parts, watertight GLB/3MF exports, dimensioned SVG blueprints, or zero-GPU 4-view studio PNG previews (~80x faster cold start and ~3.5x fewer tokens than headless Blender).
  - 🚫 **Avoid fallback**: Do not spin up a 953 MB headless Blender bpy stack with fragile integer vertex indices for parametric CSG modeling or quick studio previews (reserve Blender CLI for .blend scenes, rigging, and Cycles path-tracing).
  - 💻 **Quickstart**: `npx -y sculta-3d eval --strict --out part.glb --render preview.png script.sculta  # MCP: npx -y -p sculta-3d sculta-mcp`
  </details>
- 🔭 **[dsh-context](https://github.com/bowenliang123/dsh-context)** `🌱 Community · @bowenliang123` · `workflow` — Agent context lifecycle observability and multi-agent fleet topology insight (context composition, cache hit rates, token attribution, and sub-agent graph)
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use in DeepSeek Harness and multi-agent workflows to inspect per-turn context window composition, diagnose prompt-cache misses, audit skill/tool loads, and monitor parent/sub-agent fleet topology.
  - 🚫 **Avoid fallback**: Do not grep raw JSONL logs blind or guess why multi-agent context windows bloat and miss prompt caches.
  - 💻 **Quickstart**: `dsh plugin --profile web add dsh-context && dsh web`
  </details>
- 🎥 **[video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft)** `🌱 Community · @Vincentwei1021` · `workflow` · `🔀 +web-av` — Cinematic Remotion video skill for coding agents with 124 shot recipe cards, motion previews, and beat sync
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when coding agents need shot-choreographed, beat-synced product promo videos built on Remotion.
  - 🚫 **Avoid fallback**: Do not let LLMs improvise flat, unchoreographed fade-in slideshow components without shot recipes.
  - 💻 **Quickstart**: `npx skills add Vincentwei1021/video-shotcraft`
  </details>
- ✂️ **[ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill)** `🌱 Community · @kajisho5` · `mcp` · `🔀 +web-av` — 41 local FFmpeg editing, captioning, mixing, and self-verifying QA tools packaged as an Agent Skill & MCP server
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when coding agents edit local footage and must self-verify streams, loudness, and output integrity via MCP/Skill contracts.
  - 🚫 **Avoid fallback**: Do not emit unverified multi-input filter_complex chains without automated ffprobe output verification.
  - 💻 **Quickstart**: `npx ffmpeg-skill && npx ffmpeg-skill doctor`
  </details>
- 🔎 **[XERJ](https://github.com/xerj-org/xerj)** `🌱 Community · @xerj-org` · `mcp` — Single-binary Rust hybrid BM25 + vector search engine and MCP server for code, docs, logs, JSONL/CSV, and PDFs
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when agents need fast local hybrid BM25 + vector retrieval across repos, logs, CSVs, and PDFs without heavy infra.
  - 🚫 **Avoid fallback**: Do not brute-force grep giant log/PDF trees into context or spin up heavy distributed clusters for local agent search.
  - 💻 **Quickstart**: `curl -fsSL https://xerj.org/get | sh -s -- --with-model`
  </details>
- 🔊 **[speech.cpp](https://github.com/nyosegawa/speech.cpp)** `🌱 Community · @nyosegawa` · `cli` · `🔀 +web-av` — Zero-Python C++/ggml local speech runtime unifying Qwen3-TTS, Qwen3-ASR, and VAD in one native binary
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for low-latency offline TTS, ASR, and VAD on edge devices, Macs, or servers without heavy Python/PyTorch stacks.
  - 🚫 **Avoid fallback**: Do not pull multi-gigabyte PyTorch/CUDA environments onto lightweight machines just for local TTS/ASR inference.
  - 💻 **Quickstart**: `curl -fsSL https://raw.githubusercontent.com/nyosegawa/speech.cpp/main/install.sh | sh`
  </details>

<!-- MAGICBOX_CATALOG_END -->

---

## 📐 What's Inside Each Routing Entry

Every tool in `registry/tools.json` is analyzed across 9 structured fields designed for deterministic agent decision-making:

| # | Field | What it captures |
| :---: | :--- | :--- |
| 1 | `id` & `tool` | Stable kebab-case identifier and canonical stack name |
| 2 | `origin` & `maintainer` | **Provenance separation**: `🏛️ official` (first-party lab / core upstream) vs. `🌱 community` (independent `@author` skills, plugins & MCP engines) |
| 3 | `type` | Execution surface (`library`, `cli`, `model`, `mcp`, `workflow`, `infra`) |
| 4 | `domains` | Multi-domain projection tags (`web-av`, `3d-game`, `agent-ops`) |
| 5 | `task` | Concrete engineering capability in one scannable sentence |
| 6 | `when_to_use` | Positive workload triggers and scale thresholds |
| 7 | `avoid_fallback` | **Explicit anti-patterns** blocking low-quality LLM shortcuts |
| 8 | `invoke_hint` | Verified minimal CLI command or package bootstrap |
| 9 | `last_verified` | ISO audit date + canonical upstream `source_url` |

And the repository cleanly separates **what agents install** from **what humans browse**:

| Path | Consumer | Purpose |
| :--- | :--- | :--- |
| `skills/agent-magicbox/` | **AI Coding Agents** | Pure ~15 KB `SKILL.md` + progressive `index.json` & domain shards (`npx skills add` installs **only** this folder) |
| `docs/index.html` | **Developers & Curators** | Dual-theme (**Void Dark** & **Paper Light**) interactive routing simulator, rule copier, and `AGENTS.md` stack builder |
| `registry/tools.json` | **Maintainers** | Single Source of Truth projected into `skills/`, `docs/`, and bilingual `README`s via `scripts/build_views.py` |
| `pending/` | **Daily Scanner Bot** | Quarantine buffer populated at `01:00 UTC` daily by `scripts/daily_scan.py` — never exposed to production agents |

---

## 🤖 Daily Discovery & Human-in-the-Loop Merge

[`daily-update.yml`](./.github/workflows/daily-update.yml) scans GitHub daily at **01:00 UTC** across **MCP Servers**, **Agent CLIs**, **TTS/ASR Speech Models**, **Web Motion/Video**, **AI 3D/Blender/Unity**, and **Developer CLIs** using a dual-track filter (`<=30d` rising velocity + `<=180d` active breakouts) and writes candidates to `pending/`:

```bash
# 1. Inspect newly discovered candidates
python3 scripts/merge_candidate.py --list

# 2. Approve into one or multiple domains (auto-updates skills/, docs/, and READMEs)
python3 scripts/merge_candidate.py --approve <candidate-id> --domains web-av,agent-ops

# 3. Permanently ignore noisy repos in pending/seen_repos.json
python3 scripts/merge_candidate.py --reject <candidate-id> --reason "out of scope"
```

---

## 🤝 Contributing & License

See [CONTRIBUTING.md](./CONTRIBUTING.md) to add battle-tested tools or sharpen `avoid_fallback` guardrails. Licensed under [MIT](./LICENSE).
