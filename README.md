<div align="center">

<img src="./assets/hero-banner.jpg" alt="Awesome Agent Magicbox Banner" width="100%" />

<br />

# Awesome Agent Magicbox

**Drop-in vertical tool routing `SKILL.md` for AI coding agents — with explicit anti-fallback guardrails and a live visual studio for humans.**

Works with **Claude Code** · **OpenAI Codex** · **Cursor** · **Gemini CLI** · **GitHub Copilot** · **Windsurf**

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![Tools Count](https://img.shields.io/badge/Curated_Tools-250_Verified-10b981?style=flat-square)](./registry/tools.json)
[![Live Studio](https://img.shields.io/badge/Visual_Studio-Preview_Light_%26_Dark-6366f1?style=flat-square&logo=github)](https://indomi.github.io/awesome-agent-magicbox/)
[![Daily Scan](https://img.shields.io/github/actions/workflow/status/Indomi/awesome-agent-magicbox/daily-update.yml?branch=main&style=flat-square&label=Daily%20Discovery)](https://github.com/Indomi/awesome-agent-magicbox/actions/workflows/daily-update.yml)
[![Routing Eval CI](https://github.com/Indomi/awesome-agent-magicbox/actions/workflows/routing-eval.yml/badge.svg)](https://github.com/Indomi/awesome-agent-magicbox/actions/workflows/routing-eval.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-f59e0b?style=flat-square)](./LICENSE)

[**🚀 10-Second Install**](#-run-it-in-10-seconds) · [**🌐 Live Visual Studio**](https://indomi.github.io/awesome-agent-magicbox/) · [**🧠 Where It Fits**](#-where-magicbox-fits-in-your-agent-stack) · [**🧩 Collection**](#-collection) · [**📐 Entry Anatomy**](#-whats-inside-each-routing-entry)

**English** · [**简体中文**](./README.zh-CN.md)

</div>

---

## 🎯 Why Keyword Search Fails AI Agents (The 3 Structural Blind Spots)

Under a tight context window, naive keyword grep cannot pick the right tool stack. **`awesome-agent-magicbox`** exists to solve three structural blind spots:

| Blind Spot | What Breaks With Keyword Search | How Magicbox Solves It |
| :--- | :--- | :--- |
| **1. Symptom ≠ Tool Name** | Users describe pain (*"200k map points freeze the UI"*, *"5GB CSV causes OOM"*, *"API times out with 504"*), never naming `deck.gl`, `DuckDB`, or `Celery`. | **Concept Expansion + Intent Playbooks** (`route.py` & `index.json`) map natural-language symptoms directly to battle-tested stacks in ~400 tokens. |
| **2. Hidden Companion Ops** | Searching *"video generator"* misses phoneme caption alignment (`WhisperX`) and async job queues (`Redis + Celery`) required in production. | **Companion Dependency Co-Retrieval** automatically pairs missing production infrastructure (queues, gateways, GLB optimizers, security audits). |
| **3. Intra-Domain Ambiguity & Provenance** | Searching *"3D"* or *"PDF"* mixes CAD, Cycles raytracing, 3DGS, and mesh repair—and blurs official upstream tools with unvetted scripts. | **6 Disambiguation Decision Trees** + strict **`🏛️ Official` vs. `🌱 Community`** provenance tagging (`--official-only` policy flag), verified on every commit by our **18-case Zero-Keyword Routing Eval CI** (`evals/run_evals.py`). |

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

### 🎬 Web, Motion & Audio/Video (`web-av` · 72 — 🏛️ Official 43 / 🌱 Community 29)

_Interactive web UI, motion graphics, geospatial WebGL visualization, programmatic video rendering, TTS/ASR speech pipelines, and media transcoding._

#### 🏛️ Official & Core Upstream

- ⚛️ **[React + TypeScript](https://react.dev/)** `🏛️ Official · Meta / Microsoft` · `★ 251.4k` · `library` — Build type-safe interactive web applications, multi-view dashboards, and componentized UIs
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when building maintainable SPAs, interactive dashboards, stateful forms, or modular frontend architectures.
  - 🚫 **Avoid fallback**: Do not stitch raw HTML strings with jQuery or dump untyped monolithic scripts for complex stateful UIs.
  - 💻 **Quickstart**: `npm create vite@latest my-app -- --template react-ts`
  </details>
- 🎬 **[Remotion](https://github.com/remotion-dev/remotion)** `🏛️ Official · Remotion (remotion-dev)` · `★ 79.9k` · `library` — Programmatically author and render data-driven or templated MP4/WebM videos using React components
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when batch-rendering dynamic data videos, product demos, or word-synced captioned motion graphics.
  - 🚫 **Avoid fallback**: Do not draw text and rectangles frame-by-frame with Python Pillow/OpenCV—it lacks typography, layout, and easing.
  - 💻 **Quickstart**: `npx create-video@latest && npx remotion render src/index.ts MyComp out/video.mp4`
  </details>
- ✨ **[GSAP (GreenSock Animation Platform)](https://github.com/greensock/GSAP)** `🏛️ Official · GreenSock / Webflow` · `★ 32.4k` · `library` — Orchestrate high-framerate web timelines, scroll-linked motion (ScrollTrigger), and SVG morphing
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for multi-stage timeline choreography, scroll-scrubbed parallax, micro-interactions, and complex SVG motion.
  - 🚫 **Avoid fallback**: Do not nest fragile setTimeout chains or bloated CSS keyframes for multi-step choreographed sequences.
  - 💻 **Quickstart**: `npm install gsap`
  </details>
- 🧊 **[Three.js + React Three Fiber](https://github.com/pmndrs/react-three-fiber)** `🏛️ Official · Three.js & Poimandres` · `★ 34.5k` · `library` · `🔀 +3d-game` — Build declarative interactive 3D scenes, product configurators, custom shaders, and WebGL/WebGPU experiences
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when embedding interactive 3D models, spatial scenes, particle/shader effects, or browser 3D games.
  - 🚫 **Avoid fallback**: Do not fake 3D perspective on a 2D Canvas or write raw WebGL boilerplate from scratch.
  - 💻 **Quickstart**: `npm install three @react-three/fiber @react-three/drei`
  </details>
- 🌍 **[MapLibre GL + deck.gl](https://github.com/visgl/deck.gl)** `🏛️ Official · MapLibre & OpenJS vis.gl` · `★ 14.9k` · `library` · `🔀 +3d-game` — Render open-source vector basemaps overlaid with million-point GPU-accelerated geospatial & 3D layers
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for large-scale trajectories, heatmaps, 3D hexbin/building extrusions, logistics corridors, and key-free vector maps.
  - 🚫 **Avoid fallback**: Do not mount thousands of unclustered DOM markers or static SVG paths that freeze the browser main thread.
  - 💻 **Quickstart**: `npm install maplibre-gl @deck.gl/core @deck.gl/layers @deck.gl/mapbox`
  </details>
- 🗣️ **[Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS)** `🏛️ Official · Alibaba Qwen (QwenLM)` · `★ 15.2k` · `model` · `🔀 +agent-ops` — Synthesize natural multilingual neural speech (TTS) with controllable emotion, prosody, and timbre
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for human-grade voiceovers, video narration, multilingual podcasts, and low-latency voice agent output.
  - 🚫 **Avoid fallback**: Do not fall back to robotic espeak/pyttsx3 or raw OS accessibility voices for deliverable audio.
  - 💻 **Quickstart**: `pip install qwen-tts  # or invoke via official Qwen3-TTS inference API`
  </details>
- 🎞️ **[FFmpeg](https://github.com/FFmpeg/FFmpeg)** `🏛️ Official · FFmpeg Project` · `★ 69.7k` · `cli` · `🔀 +agent-ops, design-creative` — Automate audio/video transcoding, lossless muxing, filtergraphs, frame extraction, and multi-track mixing
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for batch encoding, format conversion, audio/video muxing, subtitle burn-in, and server-side media pipelines.
  - 🚫 **Avoid fallback**: Do not decode and rewrite video frames in pure Python loops for standard transcoding, trimming, or audio sync.
  - 💻 **Quickstart**: `ffmpeg -i input.mp4 -c:v libx264 -crf 20 -c:a aac output.mp4`
  </details>
- 🪐 **[Blender CLI](https://docs.blender.org/manual/en/latest/advanced/command_line/arguments.html)** `🏛️ Official · Blender Foundation` · `★ 23.8k` · `cli` · `🔀 +3d-game` — Headless Python (bpy) 3D modeling, procedural materials, GLB/FBX mesh batch processing, and Cycles/EEVEE rendering
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to batch-convert/decimate 3D assets, generate procedural geometry, or render studio-grade stills and animations headless.
  - 🚫 **Avoid fallback**: Do not fake 3D renders with 2D plotting libraries or mutate complex OBJ/glTF files with brittle regex scripts.
  - 💻 **Quickstart**: `blender -b scene.blend -P scripts/render_batch.py -- --samples 64`
  </details>
- ⚡ **[FastAPI](https://github.com/fastapi/fastapi)** `🏛️ Official · FastAPI (tiangolo)` · `★ 105.5k` · `library` · `🔀 +agent-ops, db-cloud` — Build high-throughput async Python REST/SSE/WebSocket APIs and model inference gateways with automatic OpenAPI
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when exposing AI models, Agent tools, or media pipelines as typed Pydantic-validated endpoints.
  - 🚫 **Avoid fallback**: Do not expose stdlib http.server or unvalidated ad-hoc scripts as production service endpoints.
  - 💻 **Quickstart**: `pip install 'fastapi[standard]' && fastapi dev app/main.py`
  </details>
- ▲ **[Next.js](https://github.com/vercel/next.js)** `🏛️ Official · Vercel` · `★ 144.1k` · `library` · `🔀 +dev-infra` — Build full-stack React web apps with SSR, Server Components, API routes, and edge caching
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when a web app requires SEO, server-side rendering, API endpoints, or full-stack React deployment.
  - 🚫 **Avoid fallback**: Do not ship a client-only SPA for SEO-critical sites or hand-roll custom Express+React SSR glue.
  - 💻 **Quickstart**: `npx create-next-app@latest`
  </details>
- 🎨 **[Tailwind CSS](https://github.com/tailwindlabs/tailwindcss)** `🏛️ Official · Tailwind Labs` · `★ 99.2k` · `library` — Utility-first CSS framework for consistent design tokens, responsive grids, and zero-runtime styling
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for rapid, consistent responsive layouts, dark/light theming, and conflict-free UI styling.
  - 🚫 **Avoid fallback**: Do not pile up sprawling global CSS sheets with !important overrides or scattered inline style objects.
  - 💻 **Quickstart**: `npm install tailwindcss @tailwindcss/vite`
  </details>
- 🧩 **[shadcn/ui](https://github.com/shadcn-ui/ui)** `🏛️ Official · shadcn / Vercel` · `★ 130.8k` · `library` — Copy-paste accessible React + Tailwind UI components built on Radix primitives with full source ownership
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for accessible modals, command palettes, comboboxes, and data tables with keyboard/ARIA compliance.
  - 🚫 **Avoid fallback**: Do not hand-code raw div modals and dropdowns lacking focus traps, keyboard navigation, and ARIA roles.
  - 💻 **Quickstart**: `npx shadcn@latest init && npx shadcn@latest add dialog table`
  </details>
- 🌊 **[Motion (Framer Motion)](https://github.com/motiondivision/motion)** `🏛️ Official · Motion Division` · `★ 36.8k` · `library` — Declarative spring physics, shared-element layout transitions, and gesture animations for React & JS
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for React state transitions, list layout animations, drag gestures, and shared-element morphs.
  - 🚫 **Avoid fallback**: Do not hack list-reordering or pointer-tracking gestures with rigid CSS transition: all rules.
  - 💻 **Quickstart**: `npm install motion`
  </details>
- ⚡ **[PixiJS](https://github.com/pixijs/pixijs)** `🏛️ Official · PixiJS` · `★ 49.1k` · `library` · `🔀 +3d-game` — Ultra-fast WebGL/WebGPU 2D rendering engine for tens of thousands of sprites, particles, and interactive canvases
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for high-density 2D node canvases, particle effects, interactive boards, or 60fps browser 2D games.
  - 🚫 **Avoid fallback**: Do not push thousands of moving sprites through DOM/SVG nodes or unbatched Canvas 2D draw calls.
  - 💻 **Quickstart**: `npm install pixi.js`
  </details>
- 📊 **[Apache ECharts](https://github.com/apache/echarts)** `🏛️ Official · Apache Software Foundation` · `★ 68.0k` · `library` · `🔀 +data-docs, office-biz, quant-science` — Enterprise open-source charting library with rich statistical charts, dashboards, zooming, and large-data sampling
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for production business charts, financial candlesticks, sankey/graph views, and large-dataset Canvas plotting.
  - 🚫 **Avoid fallback**: Do not hand-calculate SVG axes, tick labels, and tooltip collision logic for standard statistical charts.
  - 💻 **Quickstart**: `npm install echarts`
  </details>
- 📈 **[D3.js](https://github.com/d3/d3)** `🏛️ Official · Observable / Mike Bostock` · `★ 114.1k` · `library` · `🔀 +data-docs` — Low-level data-driven visualization primitives for custom SVG/Canvas layouts, scales, projections, and force graphs
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for bespoke editorial graphics, custom force-directed layouts, treemaps, or custom geo projections.
  - 🚫 **Avoid fallback**: Do not fight rigid chart templates for bespoke layouts or hand-roll unstable force-simulation loops.
  - 💻 **Quickstart**: `npm install d3`
  </details>
- 🧜 **[Mermaid](https://github.com/mermaid-js/mermaid)** `🏛️ Official · Mermaid.js` · `★ 91.5k` · `library` · `🔀 +data-docs` — Text-to-diagram engine for flowcharts, sequence diagrams, ERDs, Gantt charts, and state machines in Markdown
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use whenever an agent needs version-controlled flowcharts, sequence diagrams, or ERDs rendered cleanly.
  - 🚫 **Avoid fallback**: Do not draw misaligned ASCII box-art diagrams or hardcode raw SVG arrow coordinates.
  - 💻 **Quickstart**: `npm install mermaid  # or npx @mermaid-js/mermaid-cli -i in.mmd -o out.svg`
  </details>
- 📡 **[LiveKit Agents](https://github.com/livekit/agents)** `🏛️ Official · LiveKit` · `★ 15.6k` · `library` · `🔀 +agent-ops` — Production WebRTC framework for real-time multimodal voice & video AI agents with turn detection and interruption handling
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for real-time WebRTC voice/video agents needing barge-in interruption handling, VAD, and room orchestration.
  - 🚫 **Avoid fallback**: Do not cobble together real-time voice calls over HTTP polling or raw unbuffered WebSocket PCM streams.
  - 💻 **Quickstart**: `pip install 'livekit-agents[openai,silero]'`
  </details>
- ⬇️ **[yt-dlp](https://github.com/yt-dlp/yt-dlp)** `🏛️ Official · yt-dlp Maintainers` · `★ 216.1k` · `cli` · `🔀 +dev-infra` — Command-line audio, video, subtitle, and metadata extractor supporting 1,000+ media platforms
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to fetch public video/podcast streams, subtitles, and metadata as inputs for WhisperX or FFmpeg pipelines.
  - 🚫 **Avoid fallback**: Do not write brittle regex scrapers to parse HLS/DASH manifest URLs from video pages.
  - 💻 **Quickstart**: `yt-dlp -f 'bv*+ba/b' --write-auto-subs --sub-lang en,zh <URL>`
  </details>
- 🪄 **[ImageMagick](https://github.com/ImageMagick/ImageMagick)** `🏛️ Official · ImageMagick Studio` · `★ 18.1k` · `cli` · `🔀 +dev-infra` — Comprehensive CLI image processing suite supporting 200+ formats, batch resizing, compositing, and color profiles
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for scripted batch format conversion, sprite sheets, watermarking, or CMYK/TIFF/ICO processing.
  - 🚫 **Avoid fallback**: Do not launch headless browsers or heavy desktop image suites just for scripted batch resizing/conversion.
  - 💻 **Quickstart**: `magick input.png -resize 1200x -strip -quality 85 output.webp`
  </details>
- 🔪 **[Sharp (libvips)](https://github.com/lovell/sharp)** `🏛️ Official · Lovell Fuller / libvips` · `★ 32.9k` · `library` · `🔀 +dev-infra, design-creative` — High-speed Node.js image processing powered by libvips for WebP/AVIF resizing, cropping, and compositing
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use in Node.js/TypeScript backends or build pipelines for high-throughput thumbnailing and AVIF/WebP conversion.
  - 🚫 **Avoid fallback**: Do not use pure-JS pixel decoders or browser canvas polyfills for high-throughput Node.js image pipelines.
  - 💻 **Quickstart**: `npm install sharp`
  </details>
- 🏛️ **[Babylon.js](https://github.com/BabylonJS/Babylon.js)** `🏛️ Official · Microsoft / Babylon.js` · `★ 26.7k` · `library` · `🔀 +3d-game` — Full-featured WebGL/WebGPU 3D engine with built-in physics, PBR, WebXR, collision, and visual Inspector
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for full-featured Web 3D games, digital twins, or WebXR apps needing built-in physics and scene inspection.
  - 🚫 **Avoid fallback**: Do not glue together a dozen mismatched micro-plugins when a batteries-included Web3D engine fits better.
  - 💻 **Quickstart**: `npm install @babylonjs/core @babylonjs/loaders`
  </details>
- 🌐 **[CesiumJS](https://github.com/CesiumGS/cesium)** `🏛️ Official · CesiumGS` · `★ 16.1k` · `library` · `🔀 +3d-game` — Planetary-scale WGS84 3D globe engine supporting OGC 3D Tiles photogrammetry, terrain, and aerospace trajectories
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for true 3D globe curvature, OGC 3D Tiles photogrammetry, terrain elevation, or satellite/aerospace tracks.
  - 🚫 **Avoid fallback**: Do not force flat Web Mercator maps to render polar satellite orbits or multi-GB 3D Tiles photogrammetry.
  - 💻 **Quickstart**: `npm install cesium`
  </details>
- 📦 **[glTF-Transform](https://github.com/donmccurdy/glTF-Transform)** `🏛️ Official · Don McCurdy / Khronos Ecosystem` · `★ 2.2k` · `cli` · `🔀 +3d-game` — CLI & SDK to optimize glTF/GLB assets with Draco/Meshopt compression, KTX2/WebP textures, and pruning
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to shrink bloated 50MB GLB exports down to fast-loading Web/mobile sizes with Meshopt/Draco and WebP/KTX2.
  - 🚫 **Avoid fallback**: Do not ship uncompressed multi-megabyte raw GLB files directly to browsers where they stall loads or crash mobile GPUs.
  - 💻 **Quickstart**: `npx @gltf-transform/cli optimize input.glb output.glb --compress meshopt --texture-compress webp`
  </details>
- 🔌 **[MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)** `🏛️ Official · Model Context Protocol` · `★ 13.9k` · `mcp` · `🔀 +agent-ops` — Official Model Context Protocol TypeScript SDK supporting stdio and Streamable HTTP transports with Zod schemas
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to build Node.js/TypeScript MCP servers or client hosts with strict Zod schema validation and Streamable HTTP.
  - 🚫 **Avoid fallback**: Do not invent ad-hoc unvalidated JSON HTTP endpoints when standard MCP enables drop-in interoperability.
  - 💻 **Quickstart**: `npm install @modelcontextprotocol/sdk zod`
  </details>
- 📄 **[Typst](https://github.com/typst/typst)** `🏛️ Official · Typst GmbH` · `★ 57.9k` · `cli` · `🔀 +data-docs, design-creative, office-biz, research-pkm` — Modern Rust programmable typesetting system compiling publication-grade PDFs, math, and reports in milliseconds
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when agents generate publication-grade PDFs, technical specs, or math-heavy reports with millisecond compile times.
  - 🚫 **Avoid fallback**: Do not fight brittle multi-pass LaTeX package conflicts or sloppy browser print-to-PDF dumps for clean reports.
  - 💻 **Quickstart**: `typst compile report.typ report.pdf`
  </details>
- 🎭 **[Playwright](https://github.com/microsoft/playwright)** `🏛️ Official · Microsoft` · `★ 102.7k` · `cli` · `🔀 +dev-infra, sec-qa` — Cross-browser automation and E2E testing framework with auto-waiting, network interception, and trace viewer
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for reliable browser E2E testing, rendered UI screenshot verification, authenticated flows, and network mocking.
  - 🚫 **Avoid fallback**: Do not write flaky sleep-riddled Selenium scripts or curl-scrape JS-hydrated SPAs.
  - 💻 **Quickstart**: `npx playwright install chromium && npx playwright test`
  </details>
- 🥟 **[Bun](https://github.com/oven-sh/bun)** `🏛️ Official · Oven` · `★ 97.3k` · `cli` · `🔀 +dev-infra` — All-in-one fast JS/TS runtime, package manager, bundler, and test runner executing .ts/.tsx natively
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for rapid dependency installs, zero-config TypeScript script execution, and fast built-in test runs.
  - 🚫 **Avoid fallback**: Do not configure heavyweight ts-node + webpack + jest toolchains just to run lightweight TS scripts.
  - 💻 **Quickstart**: `bun install && bun test && bun run index.ts`
  </details>
- 🌿 **[Biome](https://github.com/biomejs/biome)** `🏛️ Official · Biome` · `★ 26.4k` · `cli` · `🔀 +dev-infra` — Fast Rust all-in-one formatter and linter for JS/TS/JSX/JSON/CSS replacing ESLint + Prettier without config fights
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use in JS/TS repos for instant unified linting and formatting without ESLint/Prettier plugin conflicts.
  - 🚫 **Avoid fallback**: Do not waste agent iterations resolving conflicting ESLint and Prettier formatting rules.
  - 💻 **Quickstart**: `npx @biomejs/biome check --write .`
  </details>
- 🦋 **[Flutter](https://github.com/flutter/flutter)** `🏛️ Official · Google` · `★ 181.6k` · `framework` · `🔀 +mobile-desktop` — Google's single-codebase UI toolkit compiling natively to iOS, Android, desktop, and web
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when you need consistent 60/120fps custom UI across both iOS and Android from a single codebase.
  - 🚫 **Avoid fallback**: Do not maintain duplicate native UIs or wrap sluggish WebViews when native cross-platform rendering is required.
  - 💻 **Quickstart**: `flutter create my_app && flutter run`
  </details>
- ⚛️ **[Electron](https://github.com/electron/electron)** `🏛️ Official · OpenJS / Electron` · `★ 124.4k` · `framework` · `🔀 +mobile-desktop` — Battle-tested cross-platform desktop framework combining Chromium and Node.js
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when desktop apps require full Node.js native modules and identical Chromium rendering across OSes.
  - 🚫 **Avoid fallback**: Do not default to Electron's full Chromium bundle for tiny utility apps where Tauri is 10x smaller.
  - 💻 **Quickstart**: `npm create electron-app@latest my-app`
  </details>
- 📱 **[Expo (React Native)](https://github.com/expo/expo)** `🏛️ Official · Expo` · `★ 54.1k` · `framework` · `🔀 +mobile-desktop` — Official React Native platform providing managed native APIs, cloud builds (EAS), and OTA updates
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when React/TypeScript teams want to ship native iOS/Android apps fast with managed native APIs and OTA.
  - 🚫 **Avoid fallback**: Do not eject or hand-configure raw Xcode/Gradle bridges when Expo Config Plugins cover your native needs.
  - 💻 **Quickstart**: `npx create-expo-app@latest`
  </details>
- ⚡ **[Capacitor](https://github.com/ionic-team/capacitor)** `🏛️ Official · Ionic` · `★ 17.3k` · `framework` · `🔀 +mobile-desktop` — Native bridge turning any modern web app into an iOS/Android app with full native plugin access
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to wrap an existing production web SPA into native iOS/Android store builds with native plugins.
  - 🚫 **Avoid fallback**: Do not use legacy Cordova or rewrite an entire web app from scratch when Capacitor bridges it cleanly.
  - 💻 **Quickstart**: `npm i @capacitor/core @capacitor/cli && npx cap init`
  </details>
- 🔺 **[Prisma ORM](https://github.com/prisma/orm)** `🏛️ Official · Prisma` · `★ 47.8k` · `library` · `🔀 +db-cloud` — Type-safe TypeScript ORM with declarative schema modeling and automated SQL migrations
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use in TypeScript backends for end-to-end type-safe DB queries and reproducible schema migrations.
  - 🚫 **Avoid fallback**: Do not scatter untyped raw SQL strings or apply ad-hoc manual DDL changes to production databases.
  - 💻 **Quickstart**: `npx prisma init && npx prisma migrate dev`
  </details>
- 🟠 **[Cloudflare Official MCP](https://github.com/cloudflare/mcp-server-cloudflare)** `🏛️ Official · Cloudflare` · `★ 4.5k` · `mcp-server` · `🔀 +db-cloud, agent-ops` — Official Cloudflare MCP servers for Workers, D1 SQL, R2 storage, KV, observability logs, and DNS
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to deploy and debug Cloudflare Workers, query D1/R2/KV bindings, and inspect live edge logs.
  - 🚫 **Avoid fallback**: Do not manually click through dashboards to debug Workers logs when Cloudflare MCP inspects them directly.
  - 💻 **Quickstart**: `npx mcp-remote https://observability.mcp.cloudflare.com/sse`
  </details>
- ⚡ **[Supabase Official MCP](https://github.com/supabase/mcp)** `🏛️ Official · Supabase` · `★ 3.1k` · `mcp-server` · `🔀 +db-cloud, agent-ops` — Official Supabase MCP server for schema migrations, RLS policies, Edge Functions, logs, and TS types
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when building on Supabase so agents manage migrations, generate TS types, and debug RLS/Edge logs.
  - 🚫 **Avoid fallback**: Do not paste ad-hoc DDL in the web dashboard and let local migrations drift out of sync.
  - 💻 **Quickstart**: `npx -y @supabase/mcp-server-supabase@latest`
  </details>
- 🎨 **[ComfyUI](https://github.com/Comfy-Org/ComfyUI)** `🏛️ Official · Comfy Org` · `★ 151.7k` · `engine` · `🔀 +design-creative` — Modular node-graph diffusion engine and headless API for Flux, SDXL, ControlNet, and video generation
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for reproducible local image/video generation pipelines with ControlNet, LoRAs, and headless API execution.
  - 🚫 **Avoid fallback**: Do not rely on unreproducible manual prompt roulette for batch visual assets needing ControlNet consistency.
  - 💻 **Quickstart**: `python main.py --listen 0.0.0.0 --port 8188`
  </details>
- 📐 **[Penpot](https://github.com/penpot/penpot)** `🏛️ Official · Penpot` · `★ 63.6k` · `platform` · `🔀 +design-creative` — Open-source UI/UX design & prototyping platform built natively on open SVG and CSS Grid/Flexbox standards
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for self-hosted design systems exporting native SVG, Design Tokens, and real CSS Grid/Flexbox specs.
  - 🚫 **Avoid fallback**: Do not hand off flat PNG mockups forcing developers to eyeball spacing when structured SVG/CSS specs exist.
  - 💻 **Quickstart**: `docker compose up -d # https://github.com/penpot/penpot`
  </details>
- ✂️ **[Rembg](https://github.com/danielgatis/rembg)** `🏛️ Official · Daniel Gatis` · `★ 26.2k` · `cli` · `🔀 +design-creative` — One-line CLI and Python library for high-precision batch image background removal to transparent PNG
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for automated, high-precision batch background removal on product photos, sprites, and portraits.
  - 🚫 **Avoid fallback**: Do not use crude RGB threshold masking for hair or complex edges when neural matting (Rembg) is one command.
  - 💻 **Quickstart**: `pip install 'rembg[cli]' && rembg i input.png output.png`
  </details>
- 🗜️ **[SVGO](https://github.com/svg/svgo)** `🏛️ Official · SVG Team` · `★ 22.9k` · `cli` · `🔀 +design-creative` — Node.js CLI and library for stripping metadata and aggressively optimizing SVG vector files
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to strip editor bloat, resolve ID collisions, and shrink SVG assets by 50–80% before shipping to web.
  - 🚫 **Avoid fallback**: Do not inline bloated raw editor-exported SVGs directly into production web bundles.
  - 💻 **Quickstart**: `npx svgo -f ./icons -o ./icons-min`
  </details>
- ✨ **[Rive Runtime (Web/App)](https://github.com/rive-app/rive-wasm)** `🏛️ Official · Rive` · `★ 1.1k` · `library` · `🔀 +design-creative, mobile-desktop` — Tiny-footprint interactive state-machine vector animation runtime for web, iOS, Android, and Flutter
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for lightweight interactive state-machine animations that react in real time to user inputs.
  - 🚫 **Avoid fallback**: Do not ship multi-megabyte GIFs or static video loops for interactive UI animations.
  - 💻 **Quickstart**: `npm install @rive-app/canvas`
  </details>
- ▲ **[Vercel Official React & Design Skills](https://github.com/vercel-labs/agent-skills)** `🏛️ Official · Vercel Labs` · `★ 36.0k` · `skill` · `🔀 +design-creative` — Vercel's official skills encoding 70+ React/Next.js performance rules, clean composition patterns, and Web Design Guidelines
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use on React and Next.js apps to prevent request waterfalls, bundle bloat, boolean-prop sprawl, and accessibility bugs.
  - 🚫 **Avoid fallback**: Do not write serial client-side fetch waterfalls or brittle 15-boolean-prop components in React/Next.js.
  - 💻 **Quickstart**: `npx skills add vercel-labs/agent-skills`
  </details>
- 🖥️ **[Slidev](https://github.com/slidevjs/slidev)** `🏛️ Official · Slidev` · `★ 49.9k` · `framework` · `🔀 +office-biz, design-creative` — 50k-star Markdown-based presentation framework for developers with live code walkthroughs, Shiki highlighting, and PDF/PPTX export
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for technical talks, architecture reviews, and animated code-walkthrough decks authored cleanly in Markdown.
  - 🚫 **Avoid fallback**: Do not paste blurry code screenshots into traditional slide tools for technical presentations.
  - 💻 **Quickstart**: `npm init slidev@latest`
  </details>

#### 🌱 Community-Created Skills, Plugins & Engines

- 🎙️ **[WhisperX](https://github.com/m-bain/whisperX)** `🌱 Community · @m-bain` · `★ 26.9k` · `model` · `🔀 +agent-ops` — High-accuracy speech recognition (ASR) with phoneme-assisted word-level timestamps and speaker diarization
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for SRT/VTT subtitle generation, word-accurate video cutting/Remotion caption sync, and multi-speaker transcripts.
  - 🚫 **Avoid fallback**: Do not use unaligned coarse segment timestamps from vanilla ASR for beat-synced edits or karaoke word highlighting.
  - 💻 **Quickstart**: `whisperx audio.wav --model large-v3 --align_model WAV2VEC2_ASR_LARGE_LV60K_960H --diarize`
  </details>
- 🎥 **[video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft)** `🌱 Community · @Vincentwei1021` · `★ 27.5k` · `workflow` · `🔀 +agent-ops` — Cinematic Remotion video skill for coding agents with 124 shot recipe cards, motion previews, and beat sync
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when coding agents need shot-choreographed, beat-synced product promo videos built on Remotion.
  - 🚫 **Avoid fallback**: Do not let LLMs improvise flat, unchoreographed fade-in slideshow components without shot recipes.
  - 💻 **Quickstart**: `npx skills add Vincentwei1021/video-shotcraft`
  </details>
- ✂️ **[ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill)** `🌱 Community · @kajisho5` · `★ 17.3k` · `mcp` · `🔀 +agent-ops` — 41 local FFmpeg editing, captioning, mixing, and self-verifying QA tools packaged as an Agent Skill & MCP server
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when coding agents edit local footage and must self-verify streams, loudness, and output integrity via MCP/Skill contracts.
  - 🚫 **Avoid fallback**: Do not emit unverified multi-input filter_complex chains without automated ffprobe output verification.
  - 💻 **Quickstart**: `npx ffmpeg-skill && npx ffmpeg-skill doctor`
  </details>
- 🌌 **[Gaussian-Splat-Lite](https://github.com/WilliamLiu-1997/Gaussian-Splat-Lite)** `🌱 Community · @WilliamLiu-1997` · `★ 892` · `library` · `🔀 +3d-game` — High-performance Three.js 3D Gaussian Splatting (3DGS) renderer on WebGPU/WebGL2 with PLY/SPZ & streaming LOD
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when rendering captured 3D Gaussian Splatting scenes (PLY/SPZ/RAD) in Three.js with WebGPU acceleration and LOD streaming.
  - 🚫 **Avoid fallback**: Do not naively polygonize million-splat 3DGS captures into bloated triangle meshes that ruin visual fidelity.
  - 💻 **Quickstart**: `npm install gaussian-splat-lite three`
  </details>
- 🔊 **[speech.cpp](https://github.com/nyosegawa/speech.cpp)** `🌱 Community · @nyosegawa` · `★ 798` · `cli` · `🔀 +agent-ops` — Zero-Python C++/ggml local speech runtime unifying Qwen3-TTS, Qwen3-ASR, and VAD in one native binary
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for low-latency offline TTS, ASR, and VAD on edge devices, Macs, or servers without heavy Python/PyTorch stacks.
  - 🚫 **Avoid fallback**: Do not pull multi-gigabyte PyTorch/CUDA environments onto lightweight machines just for local TTS/ASR inference.
  - 💻 **Quickstart**: `curl -fsSL https://raw.githubusercontent.com/nyosegawa/speech.cpp/main/install.sh | sh`
  </details>
- 🎞️ **[rea-video](https://github.com/JuneYaooo/rea-video)** `🌱 Community · @JuneYaooo` · `★ 19.7k` · `workflow` · `🔀 +agent-ops` — Reverse-engineer any filmed, AI-generated, or coded video shot-by-shot into an open VIDEO.md remake blueprint
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to deconstruct reference videos shot-by-shot into structured VIDEO.md specs for faithful Remotion/FFmpeg remakes.
  - 🚫 **Avoid fallback**: Do not ask LLMs to eyeball reference video pacing and camera transitions from a vague prose summary.
  - 💻 **Quickstart**: `npx skills add JuneYaooo/rea-video  # outputs structured VIDEO.md shot breakdowns`
  </details>
- 🎬 **[OpenChatCut](https://github.com/0xsline/OpenChatCut)** `🌱 Community · @0xsline` · `★ 3.7k` · `mcp` · `🔀 +agent-ops` — Open-source, local-first conversational AI video editor with a professional multi-track timeline
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when you want conversational AI video editing paired with a real local multi-track timeline for fine-tuning.
  - 🚫 **Avoid fallback**: Do not iterate blindly on complex multi-track edits via opaque cloud tools or repeated full FFmpeg re-encodes.
  - 💻 **Quickstart**: `git clone https://github.com/0xsline/OpenChatCut  # local-first conversational video editor`
  </details>
- 🎧 **[qwen-audio-agent](https://github.com/QwenAudio/qwen-audio-agent)** `🌱 Community · @QwenAudio` · `★ 3.4k` · `model` · `🔀 +agent-ops` — Real-time voice runtime for AI agents keeping them talking, working, and present across coding sessions
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to attach a real-time conversational voice layer to terminal coding agents while they execute tasks.
  - 🚫 **Avoid fallback**: Do not build sluggish turn-locked voice wrappers that freeze speech while background agent tools run.
  - 💻 **Quickstart**: `git clone https://github.com/QwenAudio/qwen-audio-agent  # realtime voice runtime for agents`
  </details>
- ✨ **[motion-skills (56 Skills)](https://github.com/iart-ai/motion-skills)** `🌱 Community · @iart-ai` · `★ 3.2k` · `mcp` · `🔀 +3d-game, agent-ops` — 56 open-source Agent Skills teaching coding agents motion graphics, choreography, and interactive animation
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to give coding agents curated motion-design recipes, easing curves, and choreography rules.
  - 🚫 **Avoid fallback**: Do not settle for robotic linear easing and generic fade-ins when crafting polished motion graphics.
  - 💻 **Quickstart**: `npx skills add iart-ai/motion-skills  # 56 motion graphics agent skills`
  </details>
- 🎥 **[explainer-video](https://github.com/doorlessai/explainer-video)** `🌱 Community · @doorlessai` · `★ 2.8k` · `mcp` · `🔀 +3d-game, agent-ops` — Recreate visual styles of 100+ viral YouTube 3D & explainer channels (Vox, Kurzgesagt, 3Blue1Brown) in Three.js/Canvas
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to generate Vox/3Blue1Brown/Kurzgesagt-style animated explainer videos directly in Three.js and Canvas.
  - 🚫 **Avoid fallback**: Do not substitute static slide decks for rich visual-metaphor explainer animations.
  - 💻 **Quickstart**: `npx skills add doorlessai/explainer-video  # 100+ explainer channel styles`
  </details>
- 📥 **[Captae](https://github.com/sol1560/Captae)** `🌱 Community · @sol1560` · `★ 2.5k` · `mcp` · `🔀 +agent-ops` — Cross-platform local media downloader & library (Rust/Tauri) with browser extension and AI assistant MCP server
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to archive web media locally and expose searchable media libraries to AI assistants via MCP.
  - 🚫 **Avoid fallback**: Do not scatter unnamed downloaded clips across random folders with no structured metadata for agents.
  - 💻 **Quickstart**: `git clone https://github.com/sol1560/Captae  # local media library + MCP`
  </details>
- 🦉 **[Gufo](https://github.com/gufo-org/gufo)** `🌱 Community · @gufo-org` · `★ 1.6k` · `model` · `🔀 +agent-ops, dev-infra` — Open-source all-in-one AI inference engine for AMD Strix Halo unifying text, embeddings, speech, image, and video
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use on AMD Strix Halo unified-memory workstations to serve text, speech, image, and video models locally.
  - 🚫 **Avoid fallback**: Do not force CUDA-only inference scripts onto AMD Strix Halo hardware when native engines exist.
  - 💻 **Quickstart**: `git clone https://github.com/gufo-org/gufo  # AMD Strix Halo multimodal AI engine`
  </details>
- 🔥 **[Crucible](https://github.com/codepawl/crucible)** `🌱 Community · @codepawl` · `★ 1.2k` · `mcp` · `🔀 +3d-game, agent-ops` — Agent-driven 3D engine built from the ground up for programmatic AI scene creation and Gaussian Splatting
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when AI agents need a clean programmatic 3D engine designed around agentic iteration and feedback.
  - 🚫 **Avoid fallback**: Do not force agents through mouse-centric legacy 3D editors when an agent-native engine fits.
  - 💻 **Quickstart**: `git clone https://github.com/codepawl/crucible  # 3D engine driven by AI agents`
  </details>
- 🪶 **[tiny-voca](https://github.com/n4ze3m/tiny-voca)** `🌱 Community · @n4ze3m` · `★ 1.0k` · `model` · `🔀 +agent-ops` — Ultra-lightweight 4.5M-parameter two-voice English TTS model trained from scratch with ONNX runtime
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for ultra-low-footprint, CPU-only or edge English speech synthesis where model size must stay tiny.
  - 🚫 **Avoid fallback**: Do not load multi-GB speech foundation models onto edge CPUs just for lightweight English TTS.
  - 💻 **Quickstart**: `git clone https://github.com/n4ze3m/tiny-voca  # 4.5M-param ONNX English TTS`
  </details>
- 📱 **[LumReels](https://github.com/lumtekvn/lumreels)** `🌱 Community · @lumtekvn` · `★ 883` · `mcp` · `🔀 +3d-game, agent-ops` — Text-to-9:16 vertical video MCP with 160+ styles: AI codes each scene (HTML/SVG/WebGL) and renders voiced MP4s
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to batch-produce 9:16 vertical Shorts/Reels with coded HTML/SVG/WebGL scenes, music, and narration.
  - 🚫 **Avoid fallback**: Do not center-crop 16:9 horizontal templates for 9:16 vertical short-form video.
  - 💻 **Quickstart**: `git clone https://github.com/lumtekvn/lumreels  # 9:16 vertical video MCP`
  </details>
- 🎙️ **[sophon-realtime](https://github.com/adventists-ai/sophon-realtime)** `🌱 Community · @adventists-ai` · `★ 864` · `model` · `🔀 +agent-ops` — Open full-duplex speech models that hear tone and respond expressively on 1 GPU (vLLM-Omni) or offline Mac MLX
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for open-source full-duplex conversational voice agents with tone awareness on 1 GPU or Apple Silicon MLX.
  - 🚫 **Avoid fallback**: Do not rely on rigid half-duplex ASR→LLM→TTS chains when expressive full-duplex voice interaction is needed.
  - 💻 **Quickstart**: `git clone https://github.com/adventists-ai/sophon-realtime  # full-duplex voice model`
  </details>
- 🎥 **[splat-walkthrough](https://github.com/michaelrubloff/splat-walkthrough)** `🌱 Community · @michaelrubloff` · `★ 169` · `workflow` · `🔀 +3d-game, agent-ops` — Free Coding Agent skill to direct 3D Gaussian Splatting scenes into controllable camera-path videos with Remotion
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to turn captured 3D Gaussian Splatting scenes into choreographed camera-walkthrough videos via Remotion.
  - 🚫 **Avoid fallback**: Do not manually drag a mouse and screen-record shaky 3DGS walkthroughs.
  - 💻 **Quickstart**: `npx skills add michaelrubloff/splat-walkthrough  # controllable 3DGS walkthrough video skill`
  </details>
- 🎬 **[anything2explainer](https://github.com/Vincentwei1021/anything2explainer)** `🌱 Community · @Vincentwei1021` · `★ 4.1k` · `workflow` · `🔀 +agent-ops` — Topic-in, narrated explainer-video-out skill generating black-canvas motion graphics with TTS voiceover
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to turn any technical topic or paper into a clean black-canvas motion-graphics explainer video with narration.
  - 🚫 **Avoid fallback**: Do not turn technical explainers into flat text slides when coded motion graphics explain concepts faster.
  - 💻 **Quickstart**: `git clone https://github.com/Vincentwei1021/anything2explainer.git`
  </details>
- 🦴 **[Rigby2D](https://github.com/jaisurya-dev-art/rigby2d)** `🌱 Community · @jaisurya-dev-art` · `★ 593` · `mcp` · `🔀 +3d-game, agent-ops` — Open-source 2D skeletal animation editor with layered PSD auto-rigging and game/film export
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to auto-rig layered PSD artwork into 2D skeletal animations for games and motion videos.
  - 🚫 **Avoid fallback**: Do not redraw dozens of frame-by-frame sprite sheets when 2D skeletal rigging handles smooth motion.
  - 💻 **Quickstart**: `git clone https://github.com/jaisurya-dev-art/rigby2d.git`
  </details>
- 👁️ **[OpenLive](https://github.com/katipally/openlive)** `🌱 Community · @katipally` · `★ 447` · `cli` · `🔀 +agent-ops, dev-infra` — Open-source on-device voice + vision layer attachable to any LLM or coding agent
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to add a local on-device voice and vision interaction layer on top of any coding agent or model.
  - 🚫 **Avoid fallback**: Do not manually screenshot and paste UI frames repeatedly when a live voice+vision layer fits.
  - 💻 **Quickstart**: `git clone https://github.com/katipally/openlive.git`
  </details>
- 🎨 **[world-taste](https://github.com/StarKnightt/world-taste)** `🌱 Community · @StarKnightt` · `★ 411` · `workflow` · `🔀 +3d-game, agent-ops` — Coding agent skill providing 3D art direction, real visual references, and automated browser checks for Three.js
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when agent-built Three.js scenes look flat or plastic and need art direction plus browser visual verification.
  - 🚫 **Avoid fallback**: Do not ship flat default-lit graybox Three.js scenes without art direction and rendered browser inspection.
  - 💻 **Quickstart**: `npx skills add StarKnightt/world-taste`
  </details>
- 📽️ **[oil-slide](https://github.com/oil-oil/oil-slide)** `🌱 Community · @oil-oil` · `★ 342` · `workflow` · `🔀 +agent-ops` — Image-first presentation generator skill for agents: designs each slide visually first, then rebuilds editable decks
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when agents need visually striking slide decks instead of repetitive bullet-point templates.
  - 🚫 **Avoid fallback**: Do not churn out monotonous text-only bullet slides for high-impact visual presentations.
  - 💻 **Quickstart**: `npx skills add oil-oil/oil-slide`
  </details>
- 📼 **[vhs-productions](https://github.com/dmitrykurash/vhs-productions)** `🌱 Community · @dmitrykurash` · `★ 169` · `library` · `🔀 +3d-game` — 69 browser-ready analogue video filters (VHS tape, CRT tubes, film grain, video-synth GLSL shaders) for Remotion/Web
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to apply authentic VHS, CRT, film-grain, and analogue synth GLSL shaders to browser visuals or Remotion videos.
  - 🚫 **Avoid fallback**: Do not fake authentic VHS/CRT scanline and phosphor aesthetics with basic CSS blur/sepia filters.
  - 💻 **Quickstart**: `git clone https://github.com/dmitrykurash/vhs-productions.git`
  </details>
- 🧍 **[ai-3d-character-pipeline](https://github.com/bakboem/ai-3d-character-pipeline)** `🌱 Community · @bakboem` · `★ 160` · `mcp` · `🔀 +3d-game, agent-ops` — Text-to-60fps WebGPU-ready rigged & animated 3D character pipeline (~1.1 MB GLB via Codex, Tripo MCP, Blender, Mixamo)
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to generate rigged, animated, WebGPU-ready (~1.1 MB GLB) 3D characters end-to-end from text prompts.
  - 🚫 **Avoid fallback**: Do not drop unrigged, 100MB static AI mesh exports straight into interactive browser character scenes.
  - 💻 **Quickstart**: `git clone https://github.com/bakboem/ai-3d-character-pipeline.git`
  </details>
- 💎 **[typegpu-kit](https://github.com/software-mansion/typegpu-kit)** `🌱 Community · @software-mansion` · `★ 127` · `library` · `🔀 +3d-game` — Type-safe WebGPU 3D modules on TypeGPU for lit scenes, post-processing, particles, text, and glTF models
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for type-safe TypeScript WebGPU rendering pipelines with custom shaders, particles, and post-processing.
  - 🚫 **Avoid fallback**: Do not hand-concatenate untyped WGSL shader strings when type-safe TypeGPU modules catch errors at compile time.
  - 💻 **Quickstart**: `npm install typegpu`
  </details>
- 🗣️ **[Libra-TTS](https://github.com/ekambrar100/Libra-TTS)** `🌱 Community · @ekambrar100` · `★ 100` · `model` · `🔀 +agent-ops` — Compact 0.3B-parameter multilingual TTS supporting 16 languages and 8 voices faster than real time on Mac/PC
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for fast, lightweight 16-language local TTS on a Mac or PC when VRAM is limited.
  - 🚫 **Avoid fallback**: Do not deploy massive multi-GPU speech models when a 0.3B faster-than-realtime multilingual TTS fits.
  - 💻 **Quickstart**: `pip install 'libra-tts[ja] @ git+https://github.com/ekambrar100/Libra-TTS'`
  </details>
- 🎯 **[Framelink Figma MCP](https://github.com/GLips/Figma-Context-MCP)** `🌱 Community · @GLips` · `★ 16.5k` · `mcp-server` · `🔀 +design-creative, agent-ops` — MCP server distilling Figma design files into clean layout trees, typography, and color tokens for coding agents
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for high-fidelity design-to-code from Figma links so agents read exact layout, spacing, and tokens.
  - 🚫 **Avoid fallback**: Do not rely solely on a blurry screenshot for pixel-accurate UI implementation when Figma MCP gives exact specs.
  - 💻 **Quickstart**: `npx -y figma-developer-mcp --figma-api-key=YOUR_KEY --stdio`
  </details>
- 📐 **[Addy Osmani Production Engineering Skills](https://github.com/addyosmani/agent-skills)** `🌱 Community · Addy Osmani` · `★ 125.3k` · `skill` · `🔀 +agent-ops, dev-infra` — Addy Osmani's 125k-star suite of 26 senior-engineer workflows covering `/spec`, `/plan`, `/build`, `/test`, `/review`, and `/ship`
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to standardize spec-driven engineering, performance budgets, accessibility checks, and release gates across coding agents.
  - 🚫 **Avoid fallback**: Do not skip structured engineering specs and quality gates on production software deliveries.
  - 💻 **Quickstart**: `npx skills add addyosmani/agent-skills`
  </details>
- ✨ **[UI/UX Pro Max Skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)** `🌱 Community · NextLevelBuilder` · `★ 164.7k` · `skill` · `🔀 +design-creative` — 164k-star design intelligence skill supplying curated industry palettes, typography scales, UX rules, and anti-generic-UI checks
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when building greenfield web/mobile UIs without a designer so agents apply cohesive typography, contrast, and industry palettes.
  - 🚫 **Avoid fallback**: Do not let coding agents improvise clashing neon colors, inconsistent spacing, and cookie-cutter AI cards.
  - 💻 **Quickstart**: `npx skills add nextlevelbuilder/ui-ux-pro-max-skill`
  </details>

### 🧊 3D Graphics, Spatial & Game Engines (`3d-game` · 40 — 🏛️ Official 17 / 🌱 Community 23)

_Real-time WebGL/WebGPU 3D scenes, parametric CAD/CSG, 3D Gaussian Splatting, headless Blender pipelines, and automated game engine builds (Unity, Godot, Bevy)._

#### 🏛️ Official & Core Upstream

- 🧊 **[Three.js + React Three Fiber](https://github.com/pmndrs/react-three-fiber)** `🏛️ Official · Three.js & Poimandres` · `★ 34.5k` · `library` · `🔀 +web-av` — Build declarative interactive 3D scenes, product configurators, custom shaders, and WebGL/WebGPU experiences
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when embedding interactive 3D models, spatial scenes, particle/shader effects, or browser 3D games.
  - 🚫 **Avoid fallback**: Do not fake 3D perspective on a 2D Canvas or write raw WebGL boilerplate from scratch.
  - 💻 **Quickstart**: `npm install three @react-three/fiber @react-three/drei`
  </details>
- 🌍 **[MapLibre GL + deck.gl](https://github.com/visgl/deck.gl)** `🏛️ Official · MapLibre & OpenJS vis.gl` · `★ 14.9k` · `library` · `🔀 +web-av` — Render open-source vector basemaps overlaid with million-point GPU-accelerated geospatial & 3D layers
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
- 🪐 **[Blender CLI](https://docs.blender.org/manual/en/latest/advanced/command_line/arguments.html)** `🏛️ Official · Blender Foundation` · `★ 23.8k` · `cli` · `🔀 +web-av` — Headless Python (bpy) 3D modeling, procedural materials, GLB/FBX mesh batch processing, and Cycles/EEVEE rendering
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to batch-convert/decimate 3D assets, generate procedural geometry, or render studio-grade stills and animations headless.
  - 🚫 **Avoid fallback**: Do not fake 3D renders with 2D plotting libraries or mutate complex OBJ/glTF files with brittle regex scripts.
  - 💻 **Quickstart**: `blender -b scene.blend -P scripts/render_batch.py -- --samples 64`
  </details>
- 📐 **[Python + NumPy + SciPy](https://github.com/scipy/scipy)** `🏛️ Official · NumPy & SciPy Core` · `★ 15.3k` · `library` · `🔀 +data-docs, agent-ops, quant-science` — Vectorized numerical computing, linear algebra, signal processing, statistical modeling, and optimization solvers
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for matrix operations, numerical integration, curve fitting, physics/geometry simulation, and DSP filtering.
  - 🚫 **Avoid fallback**: Do not write nested pure-Python for-loops for matrix math, FFTs, or numerical optimization.
  - 💻 **Quickstart**: `pip install numpy scipy`
  </details>
- ⚡ **[PixiJS](https://github.com/pixijs/pixijs)** `🏛️ Official · PixiJS` · `★ 49.1k` · `library` · `🔀 +web-av` — Ultra-fast WebGL/WebGPU 2D rendering engine for tens of thousands of sprites, particles, and interactive canvases
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for high-density 2D node canvases, particle effects, interactive boards, or 60fps browser 2D games.
  - 🚫 **Avoid fallback**: Do not push thousands of moving sprites through DOM/SVG nodes or unbatched Canvas 2D draw calls.
  - 💻 **Quickstart**: `npm install pixi.js`
  </details>
- 🤖 **[Godot Engine CLI](https://github.com/godotengine/godot)** `🏛️ Official · Godot Foundation` · `★ 122.3k` · `cli` · `🔀 +dev-infra` — Open-source 2D/3D game engine with headless CLI builds and human/agent-readable text .tscn scenes
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for open-source 2D/3D games where agents directly edit text-based .tscn scenes and export via headless CLI.
  - 🚫 **Avoid fallback**: Do not pull multi-gigabyte proprietary engine toolchains for lightweight 2D/3D games or agent-authored prototypes.
  - 💻 **Quickstart**: `godot --headless --path . --export-release 'Web' build/index.html`
  </details>
- 🐦 **[Bevy Engine](https://github.com/bevyengine/bevy)** `🏛️ Official · Bevy Foundation` · `★ 50.5k` · `library` — Data-driven pure-Rust ECS game and simulation engine targeting native desktop and WebGPU/WASM
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for high-entity-count simulations or code-first 2D/3D games in Rust with native + WebGPU/WASM targets.
  - 🚫 **Avoid fallback**: Do not hand-roll unsafe entity managers and raw wgpu rendering pipelines from scratch for Rust simulations.
  - 💻 **Quickstart**: `cargo add bevy`
  </details>
- 🏛️ **[Babylon.js](https://github.com/BabylonJS/Babylon.js)** `🏛️ Official · Microsoft / Babylon.js` · `★ 26.7k` · `library` · `🔀 +web-av` — Full-featured WebGL/WebGPU 3D engine with built-in physics, PBR, WebXR, collision, and visual Inspector
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for full-featured Web 3D games, digital twins, or WebXR apps needing built-in physics and scene inspection.
  - 🚫 **Avoid fallback**: Do not glue together a dozen mismatched micro-plugins when a batteries-included Web3D engine fits better.
  - 💻 **Quickstart**: `npm install @babylonjs/core @babylonjs/loaders`
  </details>
- 🌐 **[CesiumJS](https://github.com/CesiumGS/cesium)** `🏛️ Official · CesiumGS` · `★ 16.1k` · `library` · `🔀 +web-av` — Planetary-scale WGS84 3D globe engine supporting OGC 3D Tiles photogrammetry, terrain, and aerospace trajectories
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for true 3D globe curvature, OGC 3D Tiles photogrammetry, terrain elevation, or satellite/aerospace tracks.
  - 🚫 **Avoid fallback**: Do not force flat Web Mercator maps to render polar satellite orbits or multi-GB 3D Tiles photogrammetry.
  - 💻 **Quickstart**: `npm install cesium`
  </details>
- 🔺 **[Trimesh](https://github.com/mikedh/trimesh)** `🏛️ Official · Michael Dawson-Haggerty` · `★ 3.8k` · `library` · `🔀 +data-docs` — Python library for loading, repairing, measuring, slicing, and converting triangular 3D meshes (STL/OBJ/GLB)
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use in Python pipelines to validate mesh watertightness, compute volume/inertia, slice, or convert STL/OBJ/GLB.
  - 🚫 **Avoid fallback**: Do not spawn a full headless Blender process just to inspect mesh bounds, watertightness, or convert STL/GLB.
  - 💻 **Quickstart**: `pip install 'trimesh[easy]'`
  </details>
- ☁️ **[Open3D](https://github.com/isl-org/Open3D)** `🏛️ Official · Intel ISL / Open3D` · `★ 14.3k` · `library` · `🔀 +data-docs` — Modern library for 3D point cloud processing, ICP registration, surface reconstruction, and RGB-D perception
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for LiDAR point cloud filtering, ICP registration, Poisson surface reconstruction, or RGB-D fusion.
  - 🚫 **Avoid fallback**: Do not write naive pure-Python loops for point-cloud nearest-neighbor search or normal estimation.
  - 💻 **Quickstart**: `pip install open3d`
  </details>
- 📦 **[glTF-Transform](https://github.com/donmccurdy/glTF-Transform)** `🏛️ Official · Don McCurdy / Khronos Ecosystem` · `★ 2.2k` · `cli` · `🔀 +web-av` — CLI & SDK to optimize glTF/GLB assets with Draco/Meshopt compression, KTX2/WebP textures, and pruning
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to shrink bloated 50MB GLB exports down to fast-loading Web/mobile sizes with Meshopt/Draco and WebP/KTX2.
  - 🚫 **Avoid fallback**: Do not ship uncompressed multi-megabyte raw GLB files directly to browsers where they stall loads or crash mobile GPUs.
  - 💻 **Quickstart**: `npx @gltf-transform/cli optimize input.glb output.glb --compress meshopt --texture-compress webp`
  </details>
- 📐 **[OpenSCAD](https://github.com/openscad/openscad)** `🏛️ Official · OpenSCAD Project` · `★ 10.9k` · `cli` · `🔀 +dev-infra, hw-robotics` — Script-only declarative solid 3D CAD compiler for parametric STL/3MF/DXF parts via headless CLI
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when leveraging mature .scad libraries (e.g., BOSL2 threads/gears) or batch-compiling parametric STL variants.
  - 🚫 **Avoid fallback**: Do not approximate millimeter-accurate threads or parametric enclosures by manually nudging polygon meshes.
  - 💻 **Quickstart**: `openscad -o part.stl -D 'width=40' model.scad`
  </details>
- 🦾 **[MuJoCo](https://github.com/google-deepmind/mujoco)** `🏛️ Official · Google DeepMind` · `★ 19.1k` · `engine` · `🔀 +hw-robotics, quant-science` — Google DeepMind's high-precision multi-joint contact dynamics physics simulator for robotics and biomechanics
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for accurate multi-joint contact physics, robotic manipulation, locomotion RL, and biomechanics.
  - 🚫 **Avoid fallback**: Do not substitute approximate game-engine physics when accurate contact forces and joint dynamics matter.
  - 💻 **Quickstart**: `pip install mujoco`
  </details>
- 🤖 **[NVIDIA Isaac Lab](https://github.com/isaac-sim/IsaacLab)** `🏛️ Official · NVIDIA / Isaac Sim` · `★ 8.9k` · `framework` · `🔀 +hw-robotics` — GPU-accelerated massively parallel physics simulation framework for robot learning and Sim2Real transfer
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when training robot RL policies across thousands of parallel GPU-simulated environments for Sim2Real.
  - 🚫 **Avoid fallback**: Do not run billion-step whole-body locomotion RL on single-threaded CPU simulators.
  - 💻 **Quickstart**: `https://github.com/isaac-sim/IsaacLab`
  </details>
- 🎛️ **[KiCad (kicad-cli)](https://github.com/KiCad/kicad-source-mirror)** `🏛️ Official · KiCad` · `★ 3.3k` · `cli` · `🔀 +hw-robotics` — Open-source professional EDA suite with headless `kicad-cli` for automated Gerber, STEP 3D, PDF, and BOM exports
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for schematic/PCB design and headless CI exports of Gerbers, 3D STEP assemblies, BOMs, and ERC/DRC reports.
  - 🚫 **Avoid fallback**: Do not manually click through fabrication export dialogs when `kicad-cli` automates reproducible Gerber/BOM outputs.
  - 💻 **Quickstart**: `kicad-cli pcb export gerbers board.kicad_pcb -o ./gerbers`
  </details>

#### 🌱 Community-Created Skills, Plugins & Engines

- 🦀 **[Sculta](https://github.com/wrong-nebula/sculta)** `🌱 Community · @wrong-nebula` · `★ 30.3k` · `mcp` · `🔀 +agent-ops, hw-robotics` — ~1.7 MB pure-Rust headless 3D polyhedral & CSG modeling engine built for AI agents (CLI, WASM, and 900-token MCP server)
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use first when agents need fast parametric/CSG 3D parts, watertight GLB/3MF exports, dimensioned SVG blueprints, or zero-GPU 4-view studio PNG previews (~80x faster cold start and ~3.5x fewer tokens than headless Blender).
  - 🚫 **Avoid fallback**: Do not spin up a 953 MB headless Blender bpy stack with fragile integer vertex indices for parametric CSG modeling or quick studio previews (reserve Blender CLI for .blend scenes, rigging, and Cycles path-tracing).
  - 💻 **Quickstart**: `npx -y sculta-3d eval --strict --out part.glb --render preview.png script.sculta  # MCP: npx -y -p sculta-3d sculta-mcp`
  </details>
- 🌌 **[Gaussian-Splat-Lite](https://github.com/WilliamLiu-1997/Gaussian-Splat-Lite)** `🌱 Community · @WilliamLiu-1997` · `★ 892` · `library` · `🔀 +web-av` — High-performance Three.js 3D Gaussian Splatting (3DGS) renderer on WebGPU/WebGL2 with PLY/SPZ & streaming LOD
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when rendering captured 3D Gaussian Splatting scenes (PLY/SPZ/RAD) in Three.js with WebGPU acceleration and LOD streaming.
  - 🚫 **Avoid fallback**: Do not naively polygonize million-splat 3DGS captures into bloated triangle meshes that ruin visual fidelity.
  - 💻 **Quickstart**: `npm install gaussian-splat-lite three`
  </details>
- 🔩 **[SolidCraft](https://github.com/tangency-labs/solidcraft)** `🌱 Community · @tangency-labs` · `★ 21.9k` · `mcp` · `🔀 +agent-ops` — Open-source parametric 3D CAD application built in pure Rust for desktop, web, and agent-driven modeling
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for interactive or agent-assisted parametric solid CAD modeling with native desktop/web Rust performance.
  - 🚫 **Avoid fallback**: Do not model feature-tree parametric mechanical assemblies in polygon-only mesh editors.
  - 💻 **Quickstart**: `git clone https://github.com/tangency-labs/solidcraft  # Rust parametric 3D CAD`
  </details>
- 🎭 **[blender-skills (94 Specialists)](https://github.com/arjun988/blender-skills)** `🌱 Community · @arjun988` · `★ 8.3k` · `mcp` · `🔀 +agent-ops` — 94 specialist Blender skills for Cursor, Claude Code, Kiro & Codex via an MCP-powered production pipeline
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when agents drive Blender across multi-stage 3D production from blockout to game-engine export.
  - 🚫 **Avoid fallback**: Do not have LLMs improvise monolithic fragile bpy scripts without specialist stage-by-stage Blender skills.
  - 💻 **Quickstart**: `npx skills add arjun988/blender-skills  # 94 specialist Blender MCP skills`
  </details>
- 🎮 **[OpenGame](https://github.com/nexu-io/opengame)** `🌱 Community · @nexu-io` · `★ 7.1k` · `mcp` · `🔀 +agent-ops` — AI game-dev agent & MCP toolkit driving Unity and Unreal Engine across 20+ coding agents
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when coding agents build Unity or Unreal game prototypes with engine-connected MCP tools and templates.
  - 🚫 **Avoid fallback**: Do not generate disconnected Unity/Unreal scripts without engine-connected scene and build feedback.
  - 💻 **Quickstart**: `git clone https://github.com/nexu-io/opengame  # Unity & Unreal MCP game agent`
  </details>
- ✨ **[motion-skills (56 Skills)](https://github.com/iart-ai/motion-skills)** `🌱 Community · @iart-ai` · `★ 3.2k` · `mcp` · `🔀 +web-av, agent-ops` — 56 open-source Agent Skills teaching coding agents motion graphics, choreography, and interactive animation
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to give coding agents curated motion-design recipes, easing curves, and choreography rules.
  - 🚫 **Avoid fallback**: Do not settle for robotic linear easing and generic fade-ins when crafting polished motion graphics.
  - 💻 **Quickstart**: `npx skills add iart-ai/motion-skills  # 56 motion graphics agent skills`
  </details>
- 🎥 **[explainer-video](https://github.com/doorlessai/explainer-video)** `🌱 Community · @doorlessai` · `★ 2.8k` · `mcp` · `🔀 +web-av, agent-ops` — Recreate visual styles of 100+ viral YouTube 3D & explainer channels (Vox, Kurzgesagt, 3Blue1Brown) in Three.js/Canvas
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to generate Vox/3Blue1Brown/Kurzgesagt-style animated explainer videos directly in Three.js and Canvas.
  - 🚫 **Avoid fallback**: Do not substitute static slide decks for rich visual-metaphor explainer animations.
  - 💻 **Quickstart**: `npx skills add doorlessai/explainer-video  # 100+ explainer channel styles`
  </details>
- 🔌 **[dsh-blender-plugin](https://github.com/sixtysevenlf/dsh-blender-plugin)** `🌱 Community · @sixtysevenlf` · `★ 2.5k` · `mcp` · `🔀 +agent-ops` — Direct DeepSeek Harness × Blender plugin with 15 tools, viewport capture, headless worker, and transaction rollback
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use in DeepSeek Harness to drive Blender scenes with visual viewport feedback and transactional rollback.
  - 🚫 **Avoid fallback**: Do not let agents mutate production .blend files in place without transactional rollback safety.
  - 💻 **Quickstart**: `dsh plugin add dsh-blender-plugin  # 15 Blender tools with rollback`
  </details>
- 🦀 **[rust-blender-mcp](https://github.com/EL4CTEO/rust-blender-mcp)** `🌱 Community · @EL4CTEO` · `★ 1.6k` · `mcp` · `🔀 +agent-ops` — High-performance Blender MCP bridge written in Rust delivering ~20x faster tool calls
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when high-frequency agent-to-Blender tool calls bottleneck on slower Python MCP bridges.
  - 🚫 **Avoid fallback**: Do not tolerate high per-call bridge latency during dense iterative 3D scene edits.
  - 💻 **Quickstart**: `git clone https://github.com/EL4CTEO/rust-blender-mcp  # 20x faster Rust Blender MCP`
  </details>
- 🔥 **[Crucible](https://github.com/codepawl/crucible)** `🌱 Community · @codepawl` · `★ 1.2k` · `mcp` · `🔀 +web-av, agent-ops` — Agent-driven 3D engine built from the ground up for programmatic AI scene creation and Gaussian Splatting
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when AI agents need a clean programmatic 3D engine designed around agentic iteration and feedback.
  - 🚫 **Avoid fallback**: Do not force agents through mouse-centric legacy 3D editors when an agent-native engine fits.
  - 💻 **Quickstart**: `git clone https://github.com/codepawl/crucible  # 3D engine driven by AI agents`
  </details>
- ⚡ **[Baku](https://github.com/anomalyco/baku)** `🌱 Community · @anomalyco` · `★ 941` · `mcp` · `🔀 +agent-ops` — Agent-first headless Blender warm daemon with CLI + MCP and JavaScript bpy bindings (zero cold-start penalty)
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to eliminate repeated headless Blender startup latency via a persistent warm daemon with CLI and MCP.
  - 🚫 **Avoid fallback**: Do not cold-boot headless Blender on every single iterative agent edit when a warm daemon is available.
  - 💻 **Quickstart**: `git clone https://github.com/anomalyco/baku  # warm headless Blender daemon + MCP`
  </details>
- 📱 **[LumReels](https://github.com/lumtekvn/lumreels)** `🌱 Community · @lumtekvn` · `★ 883` · `mcp` · `🔀 +web-av, agent-ops` — Text-to-9:16 vertical video MCP with 160+ styles: AI codes each scene (HTML/SVG/WebGL) and renders voiced MP4s
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to batch-produce 9:16 vertical Shorts/Reels with coded HTML/SVG/WebGL scenes, music, and narration.
  - 🚫 **Avoid fallback**: Do not center-crop 16:9 horizontal templates for 9:16 vertical short-form video.
  - 💻 **Quickstart**: `git clone https://github.com/lumtekvn/lumreels  # 9:16 vertical video MCP`
  </details>
- 🩹 **[mesh-repair-mcp](https://github.com/alphadl/mesh-repair-mcp)** `🌱 Community · @alphadl` · `★ 132` · `mcp` · `🔀 +agent-ops` — Local MCP server for 3D mesh repair: inspect Blender, STL, and OBJ meshes, preview fixes, and export watertight models
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when AI-generated or scanned STL/OBJ meshes have holes or non-manifold edges blocking 3D printing.
  - 🚫 **Avoid fallback**: Do not send unverified AI-generated meshes with holes or inverted normals straight to 3D print slicers.
  - 💻 **Quickstart**: `git clone https://github.com/alphadl/mesh-repair-mcp  # local 3D mesh repair MCP`
  </details>
- 🎥 **[splat-walkthrough](https://github.com/michaelrubloff/splat-walkthrough)** `🌱 Community · @michaelrubloff` · `★ 169` · `workflow` · `🔀 +web-av, agent-ops` — Free Coding Agent skill to direct 3D Gaussian Splatting scenes into controllable camera-path videos with Remotion
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to turn captured 3D Gaussian Splatting scenes into choreographed camera-walkthrough videos via Remotion.
  - 🚫 **Avoid fallback**: Do not manually drag a mouse and screen-record shaky 3DGS walkthroughs.
  - 💻 **Quickstart**: `npx skills add michaelrubloff/splat-walkthrough  # controllable 3DGS walkthrough video skill`
  </details>
- 🦴 **[Rigby2D](https://github.com/jaisurya-dev-art/rigby2d)** `🌱 Community · @jaisurya-dev-art` · `★ 593` · `mcp` · `🔀 +web-av, agent-ops` — Open-source 2D skeletal animation editor with layered PSD auto-rigging and game/film export
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to auto-rig layered PSD artwork into 2D skeletal animations for games and motion videos.
  - 🚫 **Avoid fallback**: Do not redraw dozens of frame-by-frame sprite sheets when 2D skeletal rigging handles smooth motion.
  - 💻 **Quickstart**: `git clone https://github.com/jaisurya-dev-art/rigby2d.git`
  </details>
- 🎨 **[world-taste](https://github.com/StarKnightt/world-taste)** `🌱 Community · @StarKnightt` · `★ 411` · `workflow` · `🔀 +web-av, agent-ops` — Coding agent skill providing 3D art direction, real visual references, and automated browser checks for Three.js
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when agent-built Three.js scenes look flat or plastic and need art direction plus browser visual verification.
  - 🚫 **Avoid fallback**: Do not ship flat default-lit graybox Three.js scenes without art direction and rendered browser inspection.
  - 💻 **Quickstart**: `npx skills add StarKnightt/world-taste`
  </details>
- 🏠 **[3D New Era AI](https://github.com/3dneweraai/3d-new-era-ai)** `🌱 Community · @3dneweraai` · `★ 408` · `mcp` · `🔀 +agent-ops` — Open-source Rust home design and 3D floor-plan editor driven by AI conversation
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for AI-assisted architectural floor-plan drafting and interactive 3D interior visualization.
  - 🚫 **Avoid fallback**: Do not manually assemble walls and doors vertex-by-vertex in generic polygon editors for floor plans.
  - 💻 **Quickstart**: `git clone https://github.com/3dneweraai/3d-new-era-ai.git`
  </details>
- ✏️ **[SketchCraft](https://github.com/jasonsutter87/sketchcraft)** `🌱 Community · @jasonsutter87` · `★ 306` · `mcp` · `🔀 +agent-ops` — Open-source SketchUp alternative with intuitive outline drawing, Push/Pull 3D extrusion, and scripting
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for fast architectural massing, woodworking, or scripted Push/Pull 3D extrusion workflows.
  - 🚫 **Avoid fallback**: Do not reach for complex NURBS surfacing suites for quick architectural massing and Push/Pull extrusions.
  - 💻 **Quickstart**: `git clone https://github.com/jasonsutter87/sketchcraft.git`
  </details>
- ⚡ **[OpenECraft](https://github.com/nilres/OpenECraft)** `🌱 Community · @nilres` · `★ 213` · `mcp` · `🔀 +agent-ops` — Open-source Rust electrical CAE editor for schematics, engineering reports, and 3D control-panel layout
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for industrial electrical schematics, automated BOM/wiring reports, and 3D panel layouts.
  - 🚫 **Avoid fallback**: Do not draw industrial electrical schematics in generic diagram tools lacking netlist and BOM validation.
  - 💻 **Quickstart**: `cargo run --release -p openecraft`
  </details>
- 🛡️ **[game-release-guard](https://github.com/huangzhuzhu75-bit/game-release-guard)** `🌱 Community · @huangzhuzhu75-bit` · `★ 182` · `mcp` · `🔀 +dev-infra, agent-ops` — Release hardening MCP for Unity, Godot, Unreal, Cocos & GameMaker: strip symbols, obfuscate, and audit builds
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use before shipping Unity, Godot, or Unreal builds to strip debug symbols, obfuscate, and audit release artifacts.
  - 🚫 **Avoid fallback**: Do not ship game builds containing unstripped debug symbols, plaintext dev keys, or unaudited binaries.
  - 💻 **Quickstart**: `git clone https://github.com/huangzhuzhu75-bit/game-release-guard.git`
  </details>
- 📼 **[vhs-productions](https://github.com/dmitrykurash/vhs-productions)** `🌱 Community · @dmitrykurash` · `★ 169` · `library` · `🔀 +web-av` — 69 browser-ready analogue video filters (VHS tape, CRT tubes, film grain, video-synth GLSL shaders) for Remotion/Web
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to apply authentic VHS, CRT, film-grain, and analogue synth GLSL shaders to browser visuals or Remotion videos.
  - 🚫 **Avoid fallback**: Do not fake authentic VHS/CRT scanline and phosphor aesthetics with basic CSS blur/sepia filters.
  - 💻 **Quickstart**: `git clone https://github.com/dmitrykurash/vhs-productions.git`
  </details>
- 🧍 **[ai-3d-character-pipeline](https://github.com/bakboem/ai-3d-character-pipeline)** `🌱 Community · @bakboem` · `★ 160` · `mcp` · `🔀 +web-av, agent-ops` — Text-to-60fps WebGPU-ready rigged & animated 3D character pipeline (~1.1 MB GLB via Codex, Tripo MCP, Blender, Mixamo)
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to generate rigged, animated, WebGPU-ready (~1.1 MB GLB) 3D characters end-to-end from text prompts.
  - 🚫 **Avoid fallback**: Do not drop unrigged, 100MB static AI mesh exports straight into interactive browser character scenes.
  - 💻 **Quickstart**: `git clone https://github.com/bakboem/ai-3d-character-pipeline.git`
  </details>
- 💎 **[typegpu-kit](https://github.com/software-mansion/typegpu-kit)** `🌱 Community · @software-mansion` · `★ 127` · `library` · `🔀 +web-av` — Type-safe WebGPU 3D modules on TypeGPU for lit scenes, post-processing, particles, text, and glTF models
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for type-safe TypeScript WebGPU rendering pipelines with custom shaders, particles, and post-processing.
  - 🚫 **Avoid fallback**: Do not hand-concatenate untyped WGSL shader strings when type-safe TypeGPU modules catch errors at compile time.
  - 💻 **Quickstart**: `npm install typegpu`
  </details>

### ⚙️ Agent Workflows, MCP & Backend Ops (`agent-ops` · 138 — 🏛️ Official 61 / 🌱 Community 77)

_Autonomous coding and multi-agent harnesses, context observability, MCP servers/SDKs, skill ecosystems, high-performance APIs, and distributed task queues._

#### 🏛️ Official & Core Upstream

- 🗣️ **[Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS)** `🏛️ Official · Alibaba Qwen (QwenLM)` · `★ 15.2k` · `model` · `🔀 +web-av` — Synthesize natural multilingual neural speech (TTS) with controllable emotion, prosody, and timbre
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for human-grade voiceovers, video narration, multilingual podcasts, and low-latency voice agent output.
  - 🚫 **Avoid fallback**: Do not fall back to robotic espeak/pyttsx3 or raw OS accessibility voices for deliverable audio.
  - 💻 **Quickstart**: `pip install qwen-tts  # or invoke via official Qwen3-TTS inference API`
  </details>
- 🎞️ **[FFmpeg](https://github.com/FFmpeg/FFmpeg)** `🏛️ Official · FFmpeg Project` · `★ 69.7k` · `cli` · `🔀 +web-av, design-creative` — Automate audio/video transcoding, lossless muxing, filtergraphs, frame extraction, and multi-track mixing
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
- 📐 **[Python + NumPy + SciPy](https://github.com/scipy/scipy)** `🏛️ Official · NumPy & SciPy Core` · `★ 15.3k` · `library` · `🔀 +data-docs, 3d-game, quant-science` — Vectorized numerical computing, linear algebra, signal processing, statistical modeling, and optimization solvers
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for matrix operations, numerical integration, curve fitting, physics/geometry simulation, and DSP filtering.
  - 🚫 **Avoid fallback**: Do not write nested pure-Python for-loops for matrix math, FFTs, or numerical optimization.
  - 💻 **Quickstart**: `pip install numpy scipy`
  </details>
- ⚡ **[FastAPI](https://github.com/fastapi/fastapi)** `🏛️ Official · FastAPI (tiangolo)` · `★ 105.5k` · `library` · `🔀 +web-av, db-cloud` — Build high-throughput async Python REST/SSE/WebSocket APIs and model inference gateways with automatic OpenAPI
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when exposing AI models, Agent tools, or media pipelines as typed Pydantic-validated endpoints.
  - 🚫 **Avoid fallback**: Do not expose stdlib http.server or unvalidated ad-hoc scripts as production service endpoints.
  - 💻 **Quickstart**: `pip install 'fastapi[standard]' && fastapi dev app/main.py`
  </details>
- 📬 **[Redis + Celery](https://github.com/celery/celery)** `🏛️ Official · Redis & Celery Project` · `★ 29.4k` · `infra` · `🔀 +db-cloud` — Distributed async task queues, long-running render/inference job scheduling, retries, and state caching
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to decouple multi-minute jobs (video rendering, headless 3D renders, batch ASR/TTS) with retries and worker scaling.
  - 🚫 **Avoid fallback**: Do not block HTTP request threads on multi-minute jobs or use in-memory dicts/threads as production job queues.
  - 💻 **Quickstart**: `celery -A tasks worker --loglevel=info --concurrency=4`
  </details>
- 🤖 **[Codex + Agent Workflow](https://github.com/openai/codex)** `🏛️ Official · OpenAI` · `★ 138.8k` · `workflow` · `🔀 +dev-infra` — Multi-step repository-scale code generation, automated refactoring, sandboxed test verification, and MCP orchestration
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when a Coding Agent needs to plan, edit across files, run test suites, invoke MCP tools, and self-verify in a loop.
  - 🚫 **Avoid fallback**: Do not cram multi-file architecture changes into a single unverified one-shot prompt completion without tool feedback.
  - 💻 **Quickstart**: `codex exec --full-auto 'Run tests and fix failing modules'`
  </details>
- 🔌 **[DeepSeek Harness (dsh)](https://github.com/deepseek-ai/deepseek-harness)** `🏛️ Official · DeepSeek AI (deepseek-ai)` · `★ 296.3k` · `workflow` — Open-source 'everything-is-a-plugin' multi-agent harness and spatiotemporal orchestration runtime
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when assembling plugin-extensible multi-agent fleets, web consoles, scheduled tasks, and context plugins like dsh-context.
  - 🚫 **Avoid fallback**: Do not hand-roll fragile bespoke multi-process agent state machines and UI shells from scratch.
  - 💻 **Quickstart**: `npx @deepseek-ai/dsh web`
  </details>
- 📡 **[LiveKit Agents](https://github.com/livekit/agents)** `🏛️ Official · LiveKit` · `★ 15.6k` · `library` · `🔀 +web-av` — Production WebRTC framework for real-time multimodal voice & video AI agents with turn detection and interruption handling
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for real-time WebRTC voice/video agents needing barge-in interruption handling, VAD, and room orchestration.
  - 🚫 **Avoid fallback**: Do not cobble together real-time voice calls over HTTP polling or raw unbuffered WebSocket PCM streams.
  - 💻 **Quickstart**: `pip install 'livekit-agents[openai,silero]'`
  </details>
- 🔌 **[MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)** `🏛️ Official · Model Context Protocol` · `★ 25.2k` · `mcp` — Official Model Context Protocol Python SDK (with FastMCP) for building compliant MCP servers and clients
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to expose Python pipelines, local tools, or internal APIs as standard MCP servers for any coding agent.
  - 🚫 **Avoid fallback**: Do not hand-roll non-standard stdio JSON-RPC wrappers that break MCP capability negotiation and transport specs.
  - 💻 **Quickstart**: `uv add 'mcp[cli]' && mcp dev server.py`
  </details>
- 🔌 **[MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)** `🏛️ Official · Model Context Protocol` · `★ 13.9k` · `mcp` · `🔀 +web-av` — Official Model Context Protocol TypeScript SDK supporting stdio and Streamable HTTP transports with Zod schemas
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to build Node.js/TypeScript MCP servers or client hosts with strict Zod schema validation and Streamable HTTP.
  - 🚫 **Avoid fallback**: Do not invent ad-hoc unvalidated JSON HTTP endpoints when standard MCP enables drop-in interoperability.
  - 💻 **Quickstart**: `npm install @modelcontextprotocol/sdk zod`
  </details>
- 🧠 **[Claude Code](https://github.com/anthropics/claude-code)** `🏛️ Official · Anthropic` · `★ 159.5k` · `workflow` · `🔀 +dev-infra` — Anthropic's official terminal coding agent with native SKILL.md, MCP, sub-agent delegation, and test-loop verification
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for terminal-native repo refactoring, hook-governed workflows, MCP integration, and skill-driven delivery.
  - 🚫 **Avoid fallback**: Do not copy-paste dozens of code snippets back and forth in a web chat for multi-file repository refactors.
  - 💻 **Quickstart**: `npm install -g @anthropic-ai/claude-code && claude`
  </details>
- 🛡️ **[PydanticAI](https://github.com/pydantic/pydantic-ai)** `🏛️ Official · Pydantic` · `★ 21.7k` · `library` — Type-safe Python agent framework with Pydantic structured outputs, dependency injection, and model-agnostic routing
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use in production Python services requiring strongly typed structured outputs, DI, and validated tool calls.
  - 🚫 **Avoid fallback**: Do not parse LLM JSON responses with fragile regexes and hope schema fields match at runtime.
  - 💻 **Quickstart**: `uv add pydantic-ai`
  </details>
- 🕸️ **[LangGraph](https://github.com/langchain-ai/langgraph)** `🏛️ Official · LangChain AI` · `★ 46.4k` · `workflow` — Stateful cyclic graph orchestration engine for multi-agent workflows with durable checkpoints and human-in-the-loop
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for long-running multi-agent state machines requiring durable checkpoints, cycles, and human approval interrupts.
  - 🚫 **Avoid fallback**: Do not manage stateful human-in-the-loop multi-agent workflows with brittle in-memory while-loops.
  - 💻 **Quickstart**: `pip install langgraph`
  </details>
- ⏳ **[Temporal](https://github.com/temporalio/temporal)** `🏛️ Official · Temporal Technologies` · `★ 25.1k` · `infra` · `🔀 +dev-infra` — Durable execution platform ensuring multi-hour/multi-day agent and microservice workflows survive crashes and retries
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when agent workflows span hours/days or touch critical external side effects requiring crash-proof replay.
  - 🚫 **Avoid fallback**: Do not coordinate crash-sensitive multi-day workflows with ad-hoc cron jobs and manual DB status flags.
  - 💻 **Quickstart**: `temporal server start-dev`
  </details>
- 🚀 **[vLLM](https://github.com/vllm-project/vllm)** `🏛️ Official · vLLM Project` · `★ 99.0k` · `infra` — High-throughput open-source LLM serving engine with PagedAttention, prefix caching, and OpenAI-compatible APIs
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to serve open-weight LLMs on GPUs with continuous batching and prefix caching for multi-turn agent workloads.
  - 🚫 **Avoid fallback**: Do not serve concurrent production traffic with unbatched HuggingFace transformers model.generate() loops.
  - 💻 **Quickstart**: `vllm serve Qwen/Qwen2.5-Coder-32B-Instruct --enable-prefix-caching`
  </details>
- 🦙 **[Ollama](https://github.com/ollama/ollama)** `🏛️ Official · Ollama` · `★ 190.4k` · `cli` · `🔀 +dev-infra` — One-command local runner for open-weight LLMs and embeddings with tool calling and OpenAI-compatible APIs
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for zero-config local LLM/embedding development, offline agent testing, and private workstation inference.
  - 🚫 **Avoid fallback**: Do not manually compile CUDA inference stacks just to run local open models during development.
  - 💻 **Quickstart**: `ollama run qwen2.5-coder:14b`
  </details>
- ⚙️ **[llama.cpp](https://github.com/ggml-org/llama.cpp)** `🏛️ Official · ggml-org` · `★ 139.5k` · `cli` · `🔀 +dev-infra` — Zero-dependency C/C++ LLM inference engine supporting GGUF quantization across Metal, CUDA, Vulkan, and CPU
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for maximum quantization efficiency and zero-Python native LLM deployment on Metal, Vulkan, CUDA, or CPU.
  - 🚫 **Avoid fallback**: Do not bundle full Python + PyTorch stacks onto memory-constrained edge devices or native desktop apps.
  - 💻 **Quickstart**: `llama-server -hf Qwen/Qwen2.5-Coder-7B-Instruct-GGUF --port 8080`
  </details>
- 🔍 **[Langfuse](https://github.com/langfuse/langfuse)** `🏛️ Official · Langfuse` · `★ 38.7k` · `infra` — Open-source LLM engineering platform for nested agent traces, token cost analytics, prompt versioning, and evals
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to trace multi-step agent runs, track token costs, version prompts, and run production LLM evaluations.
  - 🚫 **Avoid fallback**: Do not debug production multi-step agent failures and runaway token spend with scattered print() logs.
  - 💻 **Quickstart**: `docker compose up -d  # self-hosted LLM tracing & evals`
  </details>
- 📉 **[dbt-charts](https://github.com/dbt-labs/dbt-charts)** `🏛️ Official · dbt Labs` · `★ 616` · `workflow` · `🔀 +data-docs` — Official dbt Labs declarative YAML dashboard layer over SQL — easy for AI agents to author and humans to review
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when agents generate Git-reviewable dashboards directly on top of dbt SQL models.
  - 🚫 **Avoid fallback**: Do not rely on unversioned click-ops BI dashboards or disconnected ad-hoc SQL snippets.
  - 💻 **Quickstart**: `pip install dbt-charts  # declarative YAML dashboards over dbt SQL`
  </details>
- 🦆 **[DuckDB](https://github.com/duckdb/duckdb)** `🏛️ Official · DuckDB Foundation` · `★ 44.0k` · `cli` · `🔀 +data-docs, quant-science, db-cloud, office-biz` — In-process analytical SQL database querying multi-GB Parquet, CSV, JSON, and S3 files directly in milliseconds
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use whenever agents need fast SQL aggregations, joins, or window functions over large CSV/Parquet/JSONL files.
  - 🚫 **Avoid fallback**: Do not OOM by loading multi-GB CSVs into pandas in memory or spin up a full Postgres cluster for local OLAP.
  - 💻 **Quickstart**: `duckdb -c "SELECT * FROM 'data/*.parquet' LIMIT 10;"`
  </details>
- 🐻‍❄️ **[Polars](https://github.com/pola-rs/polars)** `🏛️ Official · Polars` · `★ 40.8k` · `library` · `🔀 +data-docs, quant-science, office-biz` — Multi-threaded Rust DataFrame engine for Python/Rust with lazy query optimization and out-of-core streaming
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for high-speed Python ETL, feature engineering, and million-row transforms (5–50x faster than Pandas).
  - 🚫 **Avoid fallback**: Do not run row-by-row Pandas .apply(lambda) loops over million-row datasets.
  - 💻 **Quickstart**: `uv add polars`
  </details>
- 📑 **[Docling](https://github.com/docling-project/docling)** `🏛️ Official · IBM / LF AI (docling-project)` · `★ 72.1k` · `cli` · `🔀 +data-docs, office-biz, research-pkm` — High-accuracy document parser converting complex multi-column PDFs, scans, DOCX, and PPTX into structured Markdown/JSON
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to parse complex multi-column PDFs, scanned reports, and intricate tables into clean LLM-ready Markdown/JSON.
  - 🚫 **Avoid fallback**: Do not use naive raw text extractors that scramble multi-column layouts and destroy financial table structure.
  - 💻 **Quickstart**: `docling report.pdf --to md`
  </details>
- 📝 **[MarkItDown](https://github.com/microsoft/markitdown)** `🏛️ Official · Microsoft` · `★ 202.4k` · `cli` · `🔀 +data-docs` — Microsoft's lightweight utility converting Office docs (DOCX/XLSX/PPTX), PDFs, HTML, and zips into clean Markdown
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for fast, lightweight conversion of everyday Office attachments and HTML into token-efficient Markdown.
  - 🚫 **Avoid fallback**: Do not dump raw Office XML or noisy unstripped HTML straight into an agent's context window.
  - 💻 **Quickstart**: `pip install 'markitdown[all]' && markitdown deck.pptx > deck.md`
  </details>
- 🧲 **[Qdrant](https://github.com/qdrant/qdrant)** `🏛️ Official · Qdrant` · `★ 36.1k` · `infra` · `🔀 +data-docs` — Production Rust vector database with native dense+sparse hybrid search, rich payload filtering, and quantization
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for production multi-tenant RAG or million-scale agent memory requiring hybrid dense+sparse search and payload filters.
  - 🚫 **Avoid fallback**: Do not brute-force cosine similarity in Python memory over 100k+ vectors when filtered ANN indexing is needed.
  - 💻 **Quickstart**: `docker run -p 6333:6333 qdrant/qdrant`
  </details>
- ⚡ **[LanceDB](https://github.com/lancedb/lancedb)** `🏛️ Official · LanceDB` · `★ 12.1k` · `library` · `🔀 +data-docs` — Serverless embedded multimodal vector database built on Lance/Arrow with zero-ops disk persistence and hybrid search
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when local apps, desktop agents, or serverless functions need persistent hybrid vector+FTS search with zero DB ops.
  - 🚫 **Avoid fallback**: Do not force users of local/embedded agent apps to deploy and manage heavy external vector database clusters.
  - 💻 **Quickstart**: `pip install lancedb`
  </details>
- 🔥 **[Firecrawl](https://github.com/firecrawl/firecrawl)** `🏛️ Official · Firecrawl (Mendable)` · `★ 221.2k` · `mcp` · `🔀 +dev-infra, data-docs, growth-life` — Web crawling and scraping engine turning JS-rendered sites into clean LLM-ready Markdown and structured JSON
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to crawl docs sites or dynamic web pages into clean, low-noise Markdown or structured JSON for agents.
  - 🚫 **Avoid fallback**: Do not feed raw HTML full of navbars, scripts, and boilerplate straight into an LLM context window.
  - 💻 **Quickstart**: `npx -y firecrawl-mcp  # or self-host via docker compose`
  </details>
- 📦 **[E2B Code Interpreter Sandbox](https://github.com/e2b-dev/e2b)** `🏛️ Official · E2B` · `★ 15.3k` · `infra` · `🔀 +dev-infra` — Firecracker MicroVM cloud sandboxes for fast, isolated execution of untrusted AI-generated code and shell commands
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use in multi-tenant apps or autonomous agents to safely execute untrusted LLM-generated code and packages.
  - 🚫 **Avoid fallback**: Do not run arbitrary LLM-generated code via host exec() or unisolated subprocess calls.
  - 💻 **Quickstart**: `pip install e2b-code-interpreter`
  </details>
- ⚡ **[uv](https://github.com/astral-sh/uv)** `🏛️ Official · Astral` · `★ 93.3k` · `cli` · `🔀 +dev-infra` — Ultra-fast Rust Python package, virtualenv, and interpreter manager (10–100x faster than pip/poetry)
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for instant virtualenvs, deterministic lockfiles, and one-shot script execution (uv run --with).
  - 🚫 **Avoid fallback**: Do not pollute system Python or wait minutes on slow pip dependency backtracking inside agent loops.
  - 💻 **Quickstart**: `uv init && uv add fastapi && uv run python app.py`
  </details>
- 🌳 **[ast-grep (sg)](https://github.com/ast-grep/ast-grep)** `🏛️ Official · ast-grep` · `★ 17.1k` · `cli` · `🔀 +dev-infra` — Tree-sitter AST-based structural code search and codemod CLI for safe multi-file refactoring across languages
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for safe multi-file API migrations, structural linting, and syntax-aware codemods across repositories.
  - 🚫 **Avoid fallback**: Do not use brittle sed/regex replacements for code refactoring—they corrupt comments, strings, and multiline calls.
  - 💻 **Quickstart**: `ast-grep -p 'console.log($$$ARGS)' -r 'logger.debug($$$ARGS)' -l ts`
  </details>
- 🐙 **[GitHub CLI (gh)](https://github.com/cli/cli)** `🏛️ Official · GitHub` · `★ 47.6k` · `cli` · `🔀 +dev-infra` — Official GitHub CLI for managing repos, PRs, issues, Actions runs, Releases, and authenticated API calls
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when agents create PRs, inspect failing Actions logs, cut releases, or query the GitHub API cleanly.
  - 🚫 **Avoid fallback**: Do not hand-roll raw curl scripts with hardcoded tokens for routine GitHub PR, issue, or CI operations.
  - 💻 **Quickstart**: `gh pr create --fill && gh run watch`
  </details>
- ⚡ **[n8n](https://github.com/n8n-io/n8n)** `🏛️ Official · n8n` · `★ 214.4k` · `platform` · `🔀 +office-biz, growth-life` — Self-hostable visual workflow automation engine with 400+ SaaS integrations and native AI Agent nodes
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to orchestrate event-driven or scheduled workflows across email, Slack, Notion, CRM, DBs, and LLM agents.
  - 🚫 **Avoid fallback**: Do not hand-code fragile cron scripts with ad-hoc OAuth refresh and webhook retry boilerplate.
  - 💻 **Quickstart**: `npx n8n`
  </details>
- 📚 **[Context7 MCP](https://github.com/upstash/context7)** `🏛️ Official · Upstash` · `★ 66.5k` · `mcp-server` · `🔀 +office-biz, dev-infra` — MCP server injecting up-to-date, version-specific library and framework documentation directly into coding agents
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use whenever coding agents hallucinate outdated library APIs and need live version-matched docs.
  - 🚫 **Avoid fallback**: Do not rely on stale LLM training weights or noisy web blogs for fast-moving SDK APIs.
  - 💻 **Quickstart**: `npx -y @upstash/context7-mcp`
  </details>
- 🐙 **[GitHub Official MCP](https://github.com/github/github-mcp-server)** `🏛️ Official · GitHub` · `★ 35.3k` · `mcp-server` · `🔀 +office-biz, dev-infra` — GitHub's official MCP server for Issues, PRs, Actions CI logs, code scanning alerts, and repo search
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to let agents triage issues, review PRs, inspect failing Actions runs, and query repo security alerts.
  - 🚫 **Avoid fallback**: Do not scrape GitHub web pages or hand-craft paginated curl calls for PR/Issue workflows.
  - 💻 **Quickstart**: `docker run -i --rm -e GITHUB_PERSONAL_ACCESS_TOKEN ghcr.io/github/github-mcp-server`
  </details>
- 🧩 **[Activepieces](https://github.com/activepieces/activepieces)** `🏛️ Official · Activepieces` · `★ 26.2k` · `platform` · `🔀 +office-biz` — Open-source AI workflow platform bundling ~400 ready-to-use SaaS MCP servers for agents
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when you need a unified self-hosted hub exposing hundreds of SaaS apps as MCP tools.
  - 🚫 **Avoid fallback**: Do not maintain dozens of separate single-purpose SaaS glue microservices.
  - 💻 **Quickstart**: `docker run -d -p 8080:80 activepieces/activepieces:latest`
  </details>
- 🔎 **[Exa Search MCP](https://github.com/exa-labs/exa-mcp-server)** `🏛️ Official · Exa` · `★ 5.3k` · `mcp-server` · `🔀 +office-biz, data-docs, research-pkm, growth-life` — Neural semantic web search, company research, and clean content extraction MCP server for agents
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for high-signal market research, finding similar companies/papers, and clean page extraction.
  - 🚫 **Avoid fallback**: Do not rely on noisy SEO search snippets for deep company or academic research.
  - 💻 **Quickstart**: `npx -y exa-mcp-server`
  </details>
- 📝 **[Notion Official MCP](https://github.com/makenotion/notion-mcp-server)** `🏛️ Official · Notion` · `★ 4.8k` · `mcp-server` · `🔀 +office-biz` — Official Notion MCP server for structured search, reading, and updating of pages and databases
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when company wikis, meeting notes, or content calendars live in Notion databases.
  - 🚫 **Avoid fallback**: Do not manually export Notion pages or hand-construct deeply nested Notion block payloads.
  - 💻 **Quickstart**: `npx -y @notionhq/notion-mcp-server`
  </details>
- 🌐 **[Tavily Research MCP](https://github.com/tavily-ai/tavily-mcp)** `🏛️ Official · Tavily` · `★ 2.5k` · `mcp-server` · `🔀 +office-biz, data-docs, research-pkm, growth-life` — Production MCP server for real-time web search, structured URL extraction, and site crawling
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for real-time web research, pricing-page extraction, and targeted site mapping.
  - 🚫 **Avoid fallback**: Do not use fragile regex HTML scrapers to extract clean text from modern websites.
  - 💻 **Quickstart**: `npx -y tavily-mcp@latest`
  </details>
- 🚨 **[Sentry Agent Toolkit & MCP](https://github.com/getsentry/toolkit)** `🏛️ Official · Sentry` · `★ 1.0k` · `mcp-server` · `🔀 +office-biz, dev-infra` — Official Sentry agentic toolkit and MCP for live production stack traces, issues, and automated root-cause triage
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to let agents pull production stack traces, breadcrumbs, and releases directly for root-cause fixes.
  - 🚫 **Avoid fallback**: Do not paste truncated error screenshots when the agent can inspect full Sentry traces directly.
  - 💻 **Quickstart**: `npx @sentry/mcp-server@latest`
  </details>
- 🦙 **[Alpaca Official Trading MCP](https://github.com/alpacahq/alpaca-mcp-server)** `🏛️ Official · Alpaca` · `★ 1.2k` · `mcp-server` · `🔀 +quant-science` — Official Alpaca MCP server for querying market data and executing stock, ETF, options, and crypto paper/live trades
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to let agents query positions, market quotes, and execute paper-trading orders via official brokerage APIs.
  - 🚫 **Avoid fallback**: Do not hand-craft raw brokerage order requests without official paper-trading and limit-order guardrails.
  - 💻 **Quickstart**: `uvx alpaca-mcp-server`
  </details>
- ☁️ **[AWS Official MCP Servers](https://github.com/awslabs/mcp)** `🏛️ Official · AWS Labs` · `★ 10.0k` · `mcp-server` · `🔀 +db-cloud` — Official AWS Labs open-source MCP servers for AWS docs, CDK, Cost Explorer, serverless, and cloud ops
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when authoring AWS CDK/IaC, diagnosing cloud costs, or checking live AWS service configurations.
  - 🚫 **Avoid fallback**: Do not hand-write overly permissive IAM policies from stale memory when AWS MCP validates docs and IaC.
  - 💻 **Quickstart**: `uvx awslabs.aws-documentation-mcp-server@latest`
  </details>
- 🟠 **[Cloudflare Official MCP](https://github.com/cloudflare/mcp-server-cloudflare)** `🏛️ Official · Cloudflare` · `★ 4.5k` · `mcp-server` · `🔀 +db-cloud, web-av` — Official Cloudflare MCP servers for Workers, D1 SQL, R2 storage, KV, observability logs, and DNS
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to deploy and debug Cloudflare Workers, query D1/R2/KV bindings, and inspect live edge logs.
  - 🚫 **Avoid fallback**: Do not manually click through dashboards to debug Workers logs when Cloudflare MCP inspects them directly.
  - 💻 **Quickstart**: `npx mcp-remote https://observability.mcp.cloudflare.com/sse`
  </details>
- 🐘 **[Postgres MCP Pro](https://github.com/crystaldba/postgres-mcp)** `🏛️ Official · Crystal DBA` · `★ 3.5k` · `mcp-server` · `🔀 +db-cloud, data-docs` — PostgreSQL MCP with configurable read-only mode, EXPLAIN plan analysis, index tuning, and DB health checks
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to diagnose slow Postgres queries, inspect EXPLAIN plans, recommend indexes, and run safe read-only audits.
  - 🚫 **Avoid fallback**: Do not give agents unrestricted psql write access or guess composite indexes without EXPLAIN analysis.
  - 💻 **Quickstart**: `pipx install postgres-mcp && postgres-mcp --access-mode=restricted`
  </details>
- ⚡ **[Supabase Official MCP](https://github.com/supabase/mcp)** `🏛️ Official · Supabase` · `★ 3.1k` · `mcp-server` · `🔀 +db-cloud, web-av` — Official Supabase MCP server for schema migrations, RLS policies, Edge Functions, logs, and TS types
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when building on Supabase so agents manage migrations, generate TS types, and debug RLS/Edge logs.
  - 🚫 **Avoid fallback**: Do not paste ad-hoc DDL in the web dashboard and let local migrations drift out of sync.
  - 💻 **Quickstart**: `npx -y @supabase/mcp-server-supabase@latest`
  </details>
- 🐳 **[Docker MCP Gateway](https://github.com/docker/mcp-gateway)** `🏛️ Official · Docker` · `★ 1.7k` · `mcp-server` · `🔀 +db-cloud, dev-infra` — Official Docker CLI plugin & MCP Gateway running MCP servers inside isolated containers with centralized secrets
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to run multiple third-party MCP servers inside isolated Docker containers with centralized secret management.
  - 🚫 **Avoid fallback**: Do not run untrusted MCP servers directly on your host with plaintext production secrets.
  - 💻 **Quickstart**: `docker mcp gateway run`
  </details>
- 🌿 **[Neon Serverless Postgres MCP](https://github.com/neondatabase/mcp-server-neon)** `🏛️ Official · Neon` · `★ 674` · `mcp-server` · `🔀 +db-cloud` — Official Neon Serverless Postgres MCP supporting instant copy-on-write database branching for safe migrations
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to let agents test risky SQL migrations on an instant copy-on-write Postgres branch before touching production.
  - 🚫 **Avoid fallback**: Do not run agent-generated ALTER TABLE migrations directly on production without branch testing.
  - 💻 **Quickstart**: `npx -y @neondatabase/mcp-server-neon`
  </details>
- 🟥 **[Redis Official MCP](https://github.com/redis/mcp-redis)** `🏛️ Official · Redis` · `★ 650` · `mcp-server` · `🔀 +db-cloud` — Official Redis MCP server for inspecting and managing caches, Streams, JSON documents, and vector indexes
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to inspect cache TTLs, debug Redis Streams/queues, and query Redis JSON/vector indexes.
  - 🚫 **Avoid fallback**: Do not run blocking `KEYS *` commands on production Redis instances.
  - 💻 **Quickstart**: `uvx --from redis-mcp-server@latest redis-mcp-server`
  </details>
- 🤗 **[LeRobot](https://github.com/huggingface/lerobot)** `🏛️ Official · Hugging Face` · `★ 29.5k` · `framework` · `🔀 +hw-robotics` — Hugging Face's open-source robotics & embodied AI framework for datasets, imitation/RL policies, and real hardware
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for embodied AI research, teleoperation datasets, and training/deploying imitation policies on real robots.
  - 🚫 **Avoid fallback**: Do not hand-roll incompatible robotics dataset loaders and training loops when LeRobot standardizes them.
  - 💻 **Quickstart**: `pip install lerobot`
  </details>
- 🧠 **[Basic Memory MCP](https://github.com/basicmachines-co/basic-memory)** `🏛️ Official · Basic Machines` · `★ 5.0k` · `mcp-server` · `🔀 +research-pkm` — Local-first persistent agent memory MCP storing structured knowledge graphs as clean human-readable Markdown files
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for transparent, git-friendly persistent agent memory stored as local Obsidian-compatible Markdown files.
  - 🚫 **Avoid fallback**: Do not lock personal long-term project memory inside opaque cloud black boxes when local Markdown graphs fit.
  - 💻 **Quickstart**: `uvx basic-memory mcp`
  </details>
- 🏛️ **[Anthropic Official Skills Suite](https://github.com/anthropics/skills)** `🏛️ Official · Anthropic` · `★ 208.8k` · `skill` · `🔀 +office-biz, design-creative` — Anthropic's official 208k-star skills suite for production `.docx`/`.pptx`/`.xlsx`/`.pdf` files, frontend design, and MCP building
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for polished native Office/PDF deliverables, distinctive non-generic web UIs, and well-structured MCP server authoring.
  - 🚫 **Avoid fallback**: Do not ship unstyled text dumps as business documents or generic purple-gradient AI landing pages.
  - 💻 **Quickstart**: `npx skills add anthropics/skills`
  </details>
- 🛡️ **[Trail of Bits Security Skills](https://github.com/trailofbits/skills)** `🏛️ Official · Trail of Bits` · `★ 9.0k` · `skill` · `🔀 +sec-qa` — Official Trail of Bits security research skills for vulnerability auditing, CodeQL/Semgrep variant analysis, and fuzzing
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for rigorous security code reviews, hunting bug variants across a codebase, and guided fuzzing/static analysis.
  - 🚫 **Avoid fallback**: Do not rely on vague generic LLM 'check for security bugs' prompts instead of structured audit workflows.
  - 💻 **Quickstart**: `npx skills add trailofbits/skills`
  </details>
- 🕸️ **[Crawl4AI](https://github.com/unclecode/crawl4ai)** `🏛️ Official · Crawl4AI` · `★ 89.1k` · `framework` · `🔀 +dev-infra, data-docs` — 89k-star open-source LLM-friendly web crawler turning dynamic pages into clean, citation-ready Markdown and structured JSON
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for self-hosted, open-source dynamic web crawling and high-signal Markdown/JSON extraction for RAG and agents.
  - 🚫 **Avoid fallback**: Do not feed raw multi-hundred-KB HTML full of scripts and nav clutter directly into LLM context windows.
  - 💻 **Quickstart**: `pip install -U crawl4ai && crawl4ai-setup`
  </details>
- 🧭 **[Browser Use](https://github.com/browser-use/browser-use)** `🏛️ Official · Browser Use` · `★ 123.7k` · `framework` · `🔀 +dev-infra` — 123k-star autonomous web-agent framework combining indexed DOM trees and vision to execute complex multi-step browser tasks
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to automate multi-step workflows across legacy web portals or dynamic sites that offer no REST/MCP API.
  - 🚫 **Avoid fallback**: Do not drive a full browser agent against apps that already expose fast, deterministic official APIs or MCPs.
  - 💻 **Quickstart**: `pip install browser-use`
  </details>
- 🧬 **[Mem0](https://github.com/mem0ai/mem0)** `🏛️ Official · Mem0` · `★ 70.6k` · `framework` · `🔀 +db-cloud` — 70k-star drop-in memory layer for AI agents automating extraction, conflict resolution, and retrieval of user/session memory
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when building multi-user AI apps or assistants needing automated fact extraction, deduplication, and memory updates.
  - 🚫 **Avoid fallback**: Do not stuff hundreds of raw historical chat transcripts into every system prompt instead of distilled memory.
  - 💻 **Quickstart**: `pip install mem0ai`
  </details>
- 🕸️ **[Graphiti (Temporal Knowledge Graph)](https://github.com/getzep/graphiti)** `🏛️ Official · Zep` · `★ 33.6k` · `framework` · `🔀 +data-docs, db-cloud` — Real-time temporal knowledge-graph engine for agents tracking evolving entities, relationships, and bi-temporal validity
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when enterprise facts change over time and agents must reason accurately over temporal state transitions.
  - 🚫 **Avoid fallback**: Do not rely on timeless vector chunks alone for evolving facts where stale and current states collide.
  - 💻 **Quickstart**: `pip install graphiti-core`
  </details>
- 🔀 **[LiteLLM AI Gateway](https://github.com/BerriAI/litellm)** `🏛️ Official · BerriAI` · `★ 65.2k` · `platform` · `🔀 +db-cloud` — 65k-star unified LLM gateway & SDK routing 100+ providers behind one API with automatic fallbacks, rate limits, and spend caps
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use in production agent backends for multi-provider routing, automatic outage fallbacks, and per-key budget enforcement.
  - 🚫 **Avoid fallback**: Do not scatter incompatible vendor SDKs across business code without centralized fallback and spend guardrails.
  - 💻 **Quickstart**: `pip install 'litellm[proxy]' && litellm --port 4000`
  </details>
- 🚀 **[FastMCP](https://github.com/PrefectHQ/fastmcp)** `🏛️ Official · Prefect` · `★ 29.0k` · `framework` · `🔀 +dev-infra` — 29k-star Pythonic framework for building MCP servers/clients and converting existing FastAPI or OpenAPI specs into MCP tools
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to build clean Python MCP servers or wrap existing FastAPI/OpenAPI endpoints into MCP tools in minutes.
  - 🚫 **Avoid fallback**: Do not hand-implement raw JSON-RPC framing and schema boilerplate when FastMCP decorators handle it natively.
  - 💻 **Quickstart**: `pip install fastmcp`
  </details>
- 🧪 **[Promptfoo](https://github.com/promptfoo/promptfoo)** `🏛️ Official · Promptfoo` · `★ 28.5k` · `cli` · `🔀 +sec-qa` — 28k-star CLI-first evaluation and AI red-teaming suite testing prompts, RAG, and agents for regressions, jailbreaks, and PII leaks
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use in CI before shipping customer-facing agents to catch quality regressions, prompt injections, and unauthorized tool calls.
  - 🚫 **Avoid fallback**: Do not ship prompt or model changes on gut-feel manual spot checks without automated regression and red-team suites.
  - 💻 **Quickstart**: `npx promptfoo@latest init && npx promptfoo@latest eval`
  </details>
- 🤖 **[OpenAI Agents SDK](https://github.com/openai/openai-agents-python)** `🏛️ Official · OpenAI` · `★ 31.3k` · `sdk` — OpenAI's official lightweight Python SDK for multi-agent handoffs, parallel input/output guardrails, and built-in tracing
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when you want minimal-abstraction Python multi-agent handoffs, streaming guardrails, and clean execution traces.
  - 🚫 **Avoid fallback**: Do not over-complicate clean specialist-handoff workflows with opaque, deeply nested framework abstractions.
  - 💻 **Quickstart**: `pip install openai-agents`
  </details>
- 🔷 **[Google Agent Development Kit (ADK)](https://github.com/google/adk-python)** `🏛️ Official · Google` · `★ 22.7k` · `sdk` — Google's official code-first Python toolkit for hierarchical multi-agent orchestration, built-in evals, streaming, and deployment
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for software-engineered hierarchical multi-agent systems with built-in evaluation suites and production cloud deployment.
  - 🚫 **Avoid fallback**: Do not build complex enterprise multi-agent hierarchies without deterministic workflow primitives and integrated evaluation.
  - 💻 **Quickstart**: `pip install google-adk`
  </details>
- 🤗 **[smolagents (CodeAgent)](https://github.com/huggingface/smolagents)** `🏛️ Official · Hugging Face` · `★ 30.9k` · `library` · `🔀 +dev-infra` — Hugging Face's ~1,000-LoC minimalist library where CodeAgents express multi-step actions directly as sandboxed Python code
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when multi-step loops and data transformations run faster and cheaper as a single sandboxed CodeAgent Python block.
  - 🚫 **Avoid fallback**: Do not force 20 serial JSON tool-call round-trips for a loop that a sandboxed CodeAgent solves in one step.
  - 💻 **Quickstart**: `pip install smolagents`
  </details>

#### 🌱 Community-Created Skills, Plugins & Engines

- 🎙️ **[WhisperX](https://github.com/m-bain/whisperX)** `🌱 Community · @m-bain` · `★ 26.9k` · `model` · `🔀 +web-av` — High-accuracy speech recognition (ASR) with phoneme-assisted word-level timestamps and speaker diarization
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for SRT/VTT subtitle generation, word-accurate video cutting/Remotion caption sync, and multi-speaker transcripts.
  - 🚫 **Avoid fallback**: Do not use unaligned coarse segment timestamps from vanilla ASR for beat-synced edits or karaoke word highlighting.
  - 💻 **Quickstart**: `whisperx audio.wav --model large-v3 --align_model WAV2VEC2_ASR_LARGE_LV60K_960H --diarize`
  </details>
- 🦀 **[Sculta](https://github.com/wrong-nebula/sculta)** `🌱 Community · @wrong-nebula` · `★ 30.3k` · `mcp` · `🔀 +3d-game, hw-robotics` — ~1.7 MB pure-Rust headless 3D polyhedral & CSG modeling engine built for AI agents (CLI, WASM, and 900-token MCP server)
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use first when agents need fast parametric/CSG 3D parts, watertight GLB/3MF exports, dimensioned SVG blueprints, or zero-GPU 4-view studio PNG previews (~80x faster cold start and ~3.5x fewer tokens than headless Blender).
  - 🚫 **Avoid fallback**: Do not spin up a 953 MB headless Blender bpy stack with fragile integer vertex indices for parametric CSG modeling or quick studio previews (reserve Blender CLI for .blend scenes, rigging, and Cycles path-tracing).
  - 💻 **Quickstart**: `npx -y sculta-3d eval --strict --out part.glb --render preview.png script.sculta  # MCP: npx -y -p sculta-3d sculta-mcp`
  </details>
- 🔭 **[dsh-context](https://github.com/bowenliang123/dsh-context)** `🌱 Community · @bowenliang123` · `★ 5.6k` · `workflow` — Agent context lifecycle observability and multi-agent fleet topology insight (context composition, cache hit rates, token attribution, and sub-agent graph)
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use in DeepSeek Harness and multi-agent workflows to inspect per-turn context window composition, diagnose prompt-cache misses, audit skill/tool loads, and monitor parent/sub-agent fleet topology.
  - 🚫 **Avoid fallback**: Do not grep raw JSONL logs blind or guess why multi-agent context windows bloat and miss prompt caches.
  - 💻 **Quickstart**: `dsh plugin --profile web add dsh-context && dsh web`
  </details>
- 🎥 **[video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft)** `🌱 Community · @Vincentwei1021` · `★ 27.5k` · `workflow` · `🔀 +web-av` — Cinematic Remotion video skill for coding agents with 124 shot recipe cards, motion previews, and beat sync
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when coding agents need shot-choreographed, beat-synced product promo videos built on Remotion.
  - 🚫 **Avoid fallback**: Do not let LLMs improvise flat, unchoreographed fade-in slideshow components without shot recipes.
  - 💻 **Quickstart**: `npx skills add Vincentwei1021/video-shotcraft`
  </details>
- ✂️ **[ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill)** `🌱 Community · @kajisho5` · `★ 17.3k` · `mcp` · `🔀 +web-av` — 41 local FFmpeg editing, captioning, mixing, and self-verifying QA tools packaged as an Agent Skill & MCP server
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when coding agents edit local footage and must self-verify streams, loudness, and output integrity via MCP/Skill contracts.
  - 🚫 **Avoid fallback**: Do not emit unverified multi-input filter_complex chains without automated ffprobe output verification.
  - 💻 **Quickstart**: `npx ffmpeg-skill && npx ffmpeg-skill doctor`
  </details>
- 🔎 **[XERJ](https://github.com/xerj-org/xerj)** `🌱 Community · @xerj-org` · `★ 27.5k` · `mcp` · `🔀 +data-docs` — Single-binary Rust hybrid BM25 + vector search engine and MCP server for code, docs, logs, JSONL/CSV, and PDFs
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when agents need fast local hybrid BM25 + vector retrieval across repos, logs, CSVs, and PDFs without heavy infra.
  - 🚫 **Avoid fallback**: Do not brute-force grep giant log/PDF trees into context or spin up heavy distributed clusters for local agent search.
  - 💻 **Quickstart**: `curl -fsSL https://xerj.org/get | sh -s -- --with-model`
  </details>
- 🔊 **[speech.cpp](https://github.com/nyosegawa/speech.cpp)** `🌱 Community · @nyosegawa` · `★ 798` · `cli` · `🔀 +web-av` — Zero-Python C++/ggml local speech runtime unifying Qwen3-TTS, Qwen3-ASR, and VAD in one native binary
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for low-latency offline TTS, ASR, and VAD on edge devices, Macs, or servers without heavy Python/PyTorch stacks.
  - 🚫 **Avoid fallback**: Do not pull multi-gigabyte PyTorch/CUDA environments onto lightweight machines just for local TTS/ASR inference.
  - 💻 **Quickstart**: `curl -fsSL https://raw.githubusercontent.com/nyosegawa/speech.cpp/main/install.sh | sh`
  </details>
- 🌐 **[Moli](https://github.com/lexmount/moli)** `🌱 Community · @lexmount` · `★ 25.2k` · `cli` · `🔀 +dev-infra` — Lightweight, high-speed, high-compatibility headless browser built in Rust specifically for AI agents
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when AI agents need fast, low-memory headless web browsing without heavyweight Chromium overhead.
  - 🚫 **Avoid fallback**: Do not spin up dozens of memory-hungry desktop Chromium instances for lightweight agent web browsing.
  - 💻 **Quickstart**: `git clone https://github.com/lexmount/moli  # Rust headless browser for AI agents`
  </details>
- 🔩 **[SolidCraft](https://github.com/tangency-labs/solidcraft)** `🌱 Community · @tangency-labs` · `★ 21.9k` · `mcp` · `🔀 +3d-game` — Open-source parametric 3D CAD application built in pure Rust for desktop, web, and agent-driven modeling
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for interactive or agent-assisted parametric solid CAD modeling with native desktop/web Rust performance.
  - 🚫 **Avoid fallback**: Do not model feature-tree parametric mechanical assemblies in polygon-only mesh editors.
  - 💻 **Quickstart**: `git clone https://github.com/tangency-labs/solidcraft  # Rust parametric 3D CAD`
  </details>
- 🎞️ **[rea-video](https://github.com/JuneYaooo/rea-video)** `🌱 Community · @JuneYaooo` · `★ 19.7k` · `workflow` · `🔀 +web-av` — Reverse-engineer any filmed, AI-generated, or coded video shot-by-shot into an open VIDEO.md remake blueprint
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to deconstruct reference videos shot-by-shot into structured VIDEO.md specs for faithful Remotion/FFmpeg remakes.
  - 🚫 **Avoid fallback**: Do not ask LLMs to eyeball reference video pacing and camera transitions from a vague prose summary.
  - 💻 **Quickstart**: `npx skills add JuneYaooo/rea-video  # outputs structured VIDEO.md shot breakdowns`
  </details>
- 🧭 **[Trail-Code](https://github.com/trailhq/Trail-Code)** `🌱 Community · @trailhq` · `★ 11.8k` · `mcp` · `🔀 +data-docs, dev-infra` — Shared persistent engineering memory MCP for every coding agent on a team (Claude Code, Cursor, Codex)
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when multiple developers and coding agents need a shared persistent memory of repo decisions and gotchas.
  - 🚫 **Avoid fallback**: Do not re-explain the same architectural conventions and past debugging pitfalls in every fresh agent session.
  - 💻 **Quickstart**: `git clone https://github.com/trailhq/Trail-Code  # shared coding-agent memory MCP`
  </details>
- 🛡️ **[BLA (Blue Defense MCP)](https://github.com/qybaihe/bla)** `🌱 Community · @qybaihe` · `★ 8.9k` · `mcp` · `🔀 +dev-infra` — Open-source Blue Defense MCP server & CLI hardening JS/TS, Electron ASAR, WASM, Python, and native binaries
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to harden JS/TS, Electron, WASM, or native release artifacts against reverse engineering and adversarial LLMs.
  - 🚫 **Avoid fallback**: Do not ship unprotected plaintext Electron ASAR bundles or client secrets without hardening checks.
  - 💻 **Quickstart**: `git clone https://github.com/qybaihe/bla  # Blue Defense MCP & CLI`
  </details>
- 🎭 **[blender-skills (94 Specialists)](https://github.com/arjun988/blender-skills)** `🌱 Community · @arjun988` · `★ 8.3k` · `mcp` · `🔀 +3d-game` — 94 specialist Blender skills for Cursor, Claude Code, Kiro & Codex via an MCP-powered production pipeline
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when agents drive Blender across multi-stage 3D production from blockout to game-engine export.
  - 🚫 **Avoid fallback**: Do not have LLMs improvise monolithic fragile bpy scripts without specialist stage-by-stage Blender skills.
  - 💻 **Quickstart**: `npx skills add arjun988/blender-skills  # 94 specialist Blender MCP skills`
  </details>
- 🏎️ **[fast-anything](https://github.com/EL4CTEO/fast-anything)** `🌱 Community · @EL4CTEO` · `★ 7.7k` · `mcp` · `🔀 +dev-infra` — Automated profiler & optimizer MCP: profiles any slow command, tests fixes in a private copy, and proves time saved
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when a build, test, or script feels slow and you want an agent to profile hotspots and prove measured speedups.
  - 🚫 **Avoid fallback**: Do not blindly optimize guessed bottlenecks without profiling data and measured before/after benchmarks.
  - 💻 **Quickstart**: `git clone https://github.com/EL4CTEO/fast-anything  # profile & prove speedups via MCP`
  </details>
- 🎮 **[OpenGame](https://github.com/nexu-io/opengame)** `🌱 Community · @nexu-io` · `★ 7.1k` · `mcp` · `🔀 +3d-game` — AI game-dev agent & MCP toolkit driving Unity and Unreal Engine across 20+ coding agents
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when coding agents build Unity or Unreal game prototypes with engine-connected MCP tools and templates.
  - 🚫 **Avoid fallback**: Do not generate disconnected Unity/Unreal scripts without engine-connected scene and build feedback.
  - 💻 **Quickstart**: `git clone https://github.com/nexu-io/opengame  # Unity & Unreal MCP game agent`
  </details>
- 🎬 **[OpenChatCut](https://github.com/0xsline/OpenChatCut)** `🌱 Community · @0xsline` · `★ 3.7k` · `mcp` · `🔀 +web-av` — Open-source, local-first conversational AI video editor with a professional multi-track timeline
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when you want conversational AI video editing paired with a real local multi-track timeline for fine-tuning.
  - 🚫 **Avoid fallback**: Do not iterate blindly on complex multi-track edits via opaque cloud tools or repeated full FFmpeg re-encodes.
  - 💻 **Quickstart**: `git clone https://github.com/0xsline/OpenChatCut  # local-first conversational video editor`
  </details>
- 🎧 **[qwen-audio-agent](https://github.com/QwenAudio/qwen-audio-agent)** `🌱 Community · @QwenAudio` · `★ 3.4k` · `model` · `🔀 +web-av` — Real-time voice runtime for AI agents keeping them talking, working, and present across coding sessions
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to attach a real-time conversational voice layer to terminal coding agents while they execute tasks.
  - 🚫 **Avoid fallback**: Do not build sluggish turn-locked voice wrappers that freeze speech while background agent tools run.
  - 💻 **Quickstart**: `git clone https://github.com/QwenAudio/qwen-audio-agent  # realtime voice runtime for agents`
  </details>
- 🗺️ **[aoci-code](https://github.com/aoci-spec/aoci-code)** `🌱 Community · @aoci-spec` · `★ 3.3k` · `mcp` · `🔀 +data-docs, dev-infra` — Persistent, Git-versioned map of your entire codebase and database schema for coding agents via MCP
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use in large repos so coding agents read a compact Git-versioned architecture & DB schema map instead of brute-scanning.
  - 🚫 **Avoid fallback**: Do not make agents re-scan thousands of files every session just to reconstruct module and DB boundaries.
  - 💻 **Quickstart**: `git clone https://github.com/aoci-spec/aoci-code  # Git-versioned codebase & DB map MCP`
  </details>
- ✨ **[motion-skills (56 Skills)](https://github.com/iart-ai/motion-skills)** `🌱 Community · @iart-ai` · `★ 3.2k` · `mcp` · `🔀 +web-av, 3d-game` — 56 open-source Agent Skills teaching coding agents motion graphics, choreography, and interactive animation
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to give coding agents curated motion-design recipes, easing curves, and choreography rules.
  - 🚫 **Avoid fallback**: Do not settle for robotic linear easing and generic fade-ins when crafting polished motion graphics.
  - 💻 **Quickstart**: `npx skills add iart-ai/motion-skills  # 56 motion graphics agent skills`
  </details>
- 🔬 **[zword](https://github.com/sai2fast/zword)** `🌱 Community · @sai2fast` · `★ 3.2k` · `cli` · `🔀 +dev-infra` — Rust reverse-engineering engine built for AI agents — decompiles binaries in seconds grounded in raw bytes
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for agent-assisted binary reverse engineering where every finding is grounded in original bytes.
  - 🚫 **Avoid fallback**: Do not feed raw hexdumps or truncated objdump snippets to an LLM for binary analysis.
  - 💻 **Quickstart**: `git clone https://github.com/sai2fast/zword  # Rust binary reverse-engineering engine`
  </details>
- 🧠 **[agent-memory](https://github.com/tigerless-labs/agent-memory)** `🌱 Community · @tigerless-labs` · `★ 3.1k` · `mcp` · `🔀 +data-docs` — Local long-term memory runtime & MCP for AI agents using plain Markdown as the auditable source of truth
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when you want human-readable, Git-auditable Markdown memory files backed by local ranked retrieval.
  - 🚫 **Avoid fallback**: Do not lock enduring agent memories inside opaque vector blobs that humans cannot inspect or correct.
  - 💻 **Quickstart**: `git clone https://github.com/tigerless-labs/agent-memory  # Markdown-first local memory MCP`
  </details>
- 🎥 **[explainer-video](https://github.com/doorlessai/explainer-video)** `🌱 Community · @doorlessai` · `★ 2.8k` · `mcp` · `🔀 +web-av, 3d-game` — Recreate visual styles of 100+ viral YouTube 3D & explainer channels (Vox, Kurzgesagt, 3Blue1Brown) in Three.js/Canvas
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to generate Vox/3Blue1Brown/Kurzgesagt-style animated explainer videos directly in Three.js and Canvas.
  - 🚫 **Avoid fallback**: Do not substitute static slide decks for rich visual-metaphor explainer animations.
  - 💻 **Quickstart**: `npx skills add doorlessai/explainer-video  # 100+ explainer channel styles`
  </details>
- 🔌 **[dsh-blender-plugin](https://github.com/sixtysevenlf/dsh-blender-plugin)** `🌱 Community · @sixtysevenlf` · `★ 2.5k` · `mcp` · `🔀 +3d-game` — Direct DeepSeek Harness × Blender plugin with 15 tools, viewport capture, headless worker, and transaction rollback
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use in DeepSeek Harness to drive Blender scenes with visual viewport feedback and transactional rollback.
  - 🚫 **Avoid fallback**: Do not let agents mutate production .blend files in place without transactional rollback safety.
  - 💻 **Quickstart**: `dsh plugin add dsh-blender-plugin  # 15 Blender tools with rollback`
  </details>
- 🪟 **[fastsh](https://github.com/QwinkleTee/fastsh)** `🌱 Community · @QwinkleTee` · `★ 2.5k` · `mcp` · `🔀 +dev-infra` — Standalone Rust .exe providing fast native Windows 10/11 command execution, web distillation, and MCP server
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use on Windows 10/11 to avoid PowerShell encoding/hang quirks and expose fast native shell + web distillation via MCP.
  - 🚫 **Avoid fallback**: Do not chain fragile nested cmd.exe / PowerShell escaping workarounds on Windows.
  - 💻 **Quickstart**: `git clone https://github.com/QwinkleTee/fastsh  # standalone Rust Windows runner & MCP`
  </details>
- 📥 **[Captae](https://github.com/sol1560/Captae)** `🌱 Community · @sol1560` · `★ 2.5k` · `mcp` · `🔀 +web-av` — Cross-platform local media downloader & library (Rust/Tauri) with browser extension and AI assistant MCP server
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to archive web media locally and expose searchable media libraries to AI assistants via MCP.
  - 🚫 **Avoid fallback**: Do not scatter unnamed downloaded clips across random folders with no structured metadata for agents.
  - 💻 **Quickstart**: `git clone https://github.com/sol1560/Captae  # local media library + MCP`
  </details>
- 🖥️ **[Navop](https://github.com/feigeCode/navop)** `🌱 Community · @feigeCode` · `★ 2.4k` · `cli` · `🔀 +data-docs, dev-infra` — Native Rust + GPUI desktop workspace uniting databases, servers, and AI assistants without Electron overhead
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for a fast native Rust database & server workspace with integrated AI workflows and zero Electron bloat.
  - 🚫 **Avoid fallback**: Do not juggle multiple gigabyte-heavy Electron DB and terminal clients when a native workspace fits.
  - 💻 **Quickstart**: `git clone https://github.com/feigeCode/navop  # Rust + GPUI DB & server workspace`
  </details>
- 🦉 **[Gufo](https://github.com/gufo-org/gufo)** `🌱 Community · @gufo-org` · `★ 1.6k` · `model` · `🔀 +web-av, dev-infra` — Open-source all-in-one AI inference engine for AMD Strix Halo unifying text, embeddings, speech, image, and video
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use on AMD Strix Halo unified-memory workstations to serve text, speech, image, and video models locally.
  - 🚫 **Avoid fallback**: Do not force CUDA-only inference scripts onto AMD Strix Halo hardware when native engines exist.
  - 💻 **Quickstart**: `git clone https://github.com/gufo-org/gufo  # AMD Strix Halo multimodal AI engine`
  </details>
- 🦀 **[rust-blender-mcp](https://github.com/EL4CTEO/rust-blender-mcp)** `🌱 Community · @EL4CTEO` · `★ 1.6k` · `mcp` · `🔀 +3d-game` — High-performance Blender MCP bridge written in Rust delivering ~20x faster tool calls
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when high-frequency agent-to-Blender tool calls bottleneck on slower Python MCP bridges.
  - 🚫 **Avoid fallback**: Do not tolerate high per-call bridge latency during dense iterative 3D scene edits.
  - 💻 **Quickstart**: `git clone https://github.com/EL4CTEO/rust-blender-mcp  # 20x faster Rust Blender MCP`
  </details>
- 🔒 **[safe-anything](https://github.com/erkamyaman/safe-anything)** `🌱 Community · @erkamyaman` · `★ 1.2k` · `mcp` · `🔀 +dev-infra` — Security reviewer MCP for both application code and AI agent configs/skills to catch vulnerabilities before shipping
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use before merging agent-authored code or installing third-party community skills/MCPs to audit security holes.
  - 🚫 **Avoid fallback**: Do not grant unvetted third-party MCP servers or generated code unrestricted host/network access.
  - 💻 **Quickstart**: `git clone https://github.com/erkamyaman/safe-anything  # security reviewer MCP`
  </details>
- 🔥 **[Crucible](https://github.com/codepawl/crucible)** `🌱 Community · @codepawl` · `★ 1.2k` · `mcp` · `🔀 +3d-game, web-av` — Agent-driven 3D engine built from the ground up for programmatic AI scene creation and Gaussian Splatting
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when AI agents need a clean programmatic 3D engine designed around agentic iteration and feedback.
  - 🚫 **Avoid fallback**: Do not force agents through mouse-centric legacy 3D editors when an agent-native engine fits.
  - 💻 **Quickstart**: `git clone https://github.com/codepawl/crucible  # 3D engine driven by AI agents`
  </details>
- 🪶 **[tiny-voca](https://github.com/n4ze3m/tiny-voca)** `🌱 Community · @n4ze3m` · `★ 1.0k` · `model` · `🔀 +web-av` — Ultra-lightweight 4.5M-parameter two-voice English TTS model trained from scratch with ONNX runtime
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for ultra-low-footprint, CPU-only or edge English speech synthesis where model size must stay tiny.
  - 🚫 **Avoid fallback**: Do not load multi-GB speech foundation models onto edge CPUs just for lightweight English TTS.
  - 💻 **Quickstart**: `git clone https://github.com/n4ze3m/tiny-voca  # 4.5M-param ONNX English TTS`
  </details>
- ⚡ **[Baku](https://github.com/anomalyco/baku)** `🌱 Community · @anomalyco` · `★ 941` · `mcp` · `🔀 +3d-game` — Agent-first headless Blender warm daemon with CLI + MCP and JavaScript bpy bindings (zero cold-start penalty)
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to eliminate repeated headless Blender startup latency via a persistent warm daemon with CLI and MCP.
  - 🚫 **Avoid fallback**: Do not cold-boot headless Blender on every single iterative agent edit when a warm daemon is available.
  - 💻 **Quickstart**: `git clone https://github.com/anomalyco/baku  # warm headless Blender daemon + MCP`
  </details>
- 📱 **[LumReels](https://github.com/lumtekvn/lumreels)** `🌱 Community · @lumtekvn` · `★ 883` · `mcp` · `🔀 +web-av, 3d-game` — Text-to-9:16 vertical video MCP with 160+ styles: AI codes each scene (HTML/SVG/WebGL) and renders voiced MP4s
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to batch-produce 9:16 vertical Shorts/Reels with coded HTML/SVG/WebGL scenes, music, and narration.
  - 🚫 **Avoid fallback**: Do not center-crop 16:9 horizontal templates for 9:16 vertical short-form video.
  - 💻 **Quickstart**: `git clone https://github.com/lumtekvn/lumreels  # 9:16 vertical video MCP`
  </details>
- 🎙️ **[sophon-realtime](https://github.com/adventists-ai/sophon-realtime)** `🌱 Community · @adventists-ai` · `★ 864` · `model` · `🔀 +web-av` — Open full-duplex speech models that hear tone and respond expressively on 1 GPU (vLLM-Omni) or offline Mac MLX
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for open-source full-duplex conversational voice agents with tone awareness on 1 GPU or Apple Silicon MLX.
  - 🚫 **Avoid fallback**: Do not rely on rigid half-duplex ASR→LLM→TTS chains when expressive full-duplex voice interaction is needed.
  - 💻 **Quickstart**: `git clone https://github.com/adventists-ai/sophon-realtime  # full-duplex voice model`
  </details>
- 🛡️ **[Strands Box](https://github.com/strands-agents/box)** `🌱 Community · @strands-agents` · `★ 864` · `mcp` · `🔀 +dev-infra` — Lightweight AI agent sandbox restricting command execution, filesystem read/write scopes, and outbound network access
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to confine local or CI agents to explicit filesystem paths, allowed binaries, and network allowlists.
  - 🚫 **Avoid fallback**: Do not run autonomous agents with unrestricted host filesystem and network access.
  - 💻 **Quickstart**: `git clone https://github.com/strands-agents/box  # policy-restricted agent sandbox`
  </details>
- 📱 **[agent-sim](https://github.com/Developing-Gamer/agent-sim)** `🌱 Community · @Developing-Gamer` · `★ 734` · `mcp` · `🔀 +dev-infra` — Run macOS & iOS simulators for AI agents directly on headless Linux VMs without requiring GPU hardware
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when cloud Linux agents need to drive and test iOS/macOS app UIs without dedicated Mac hardware.
  - 🚫 **Avoid fallback**: Do not guess iOS/macOS UI layout and runtime behavior purely from static Swift code without simulator execution.
  - 💻 **Quickstart**: `git clone https://github.com/Developing-Gamer/agent-sim  # macOS/iOS simulators on Linux`
  </details>
- 📚 **[SkillCorpus](https://github.com/EverMind-AI/SkillCorpus)** `🌱 Community · @EverMind-AI` · `★ 719` · `workflow` · `🔀 +data-docs` — Open-source infrastructure turning scattered SKILL.md files into curated, retrieval-ready corpora with evaluation tooling
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to index, retrieve, and benchmark large collections of SKILL.md files systematically.
  - 🚫 **Avoid fallback**: Do not stuff dozens of full SKILL.md files into the system prompt at once—retrieve and evaluate them.
  - 💻 **Quickstart**: `git clone https://github.com/EverMind-AI/SkillCorpus  # SKILL.md corpus & retrieval eval`
  </details>
- 📑 **[pdfctx](https://github.com/StanislavV01/pdfctx)** `🌱 Community · @StanislavV01` · `★ 687` · `mcp` · `🔀 +data-docs` — Agent-native document retrieval MCP for PDF, Word, PowerPoint, and HTML with high FinanceBench accuracy
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when agents must query long financial PDFs, Word docs, or slide decks with high recall and low token cost.
  - 🚫 **Avoid fallback**: Do not paste 200-page PDF dumps directly into chat context where key tables get truncated.
  - 💻 **Quickstart**: `git clone https://github.com/StanislavV01/pdfctx  # document retrieval MCP`
  </details>
- 🔧 **[Ratchet](https://github.com/itsthecsguy/ratchet)** `🌱 Community · @itsthecsguy` · `★ 583` · `cli` · `🔀 +dev-infra` — Rust typechecker/linter turning CLAUDE.md, AGENTS.md, and SKILL.md guardrails into deterministic checks
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use in CI to deterministically lint and enforce CLAUDE.md, AGENTS.md, and SKILL.md guardrails.
  - 🚫 **Avoid fallback**: Do not let AGENTS.md and SKILL.md guardrails drift into stale or contradictory prose without linting.
  - 💻 **Quickstart**: `git clone https://github.com/itsthecsguy/ratchet  # typecheck AGENTS.md & SKILL.md`
  </details>
- 🧊 **[Kern](https://github.com/getkern/kern)** `🌱 Community · @getkern` · `★ 502` · `infra` · `🔀 +dev-infra` — Rootless, daemonless runtime for containers, AI agent sandboxes, and isolated browsers
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to launch isolated agent sandboxes and browsers cleanly in rootless, daemonless Linux environments.
  - 🚫 **Avoid fallback**: Do not grant privileged root Docker daemon access to untrusted agent workloads when rootless sandboxes exist.
  - 💻 **Quickstart**: `git clone https://github.com/getkern/kern  # rootless daemonless agent sandbox runtime`
  </details>
- 🛡️ **[BetterWright](https://github.com/BetterWright/betterwright)** `🌱 Community · @BetterWright` · `★ 360` · `workflow` · `🔀 +dev-infra` — Persistent, policy-guarded Playwright browser for AI agents with network allowlists and encrypted state
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when agents need persistent Playwright browser sessions guarded by strict network egress policies.
  - 🚫 **Avoid fallback**: Do not let agents drive authenticated browser profiles without network egress guardrails.
  - 💻 **Quickstart**: `git clone https://github.com/BetterWright/betterwright  # policy-guarded Playwright for agents`
  </details>
- 🩹 **[mesh-repair-mcp](https://github.com/alphadl/mesh-repair-mcp)** `🌱 Community · @alphadl` · `★ 132` · `mcp` · `🔀 +3d-game` — Local MCP server for 3D mesh repair: inspect Blender, STL, and OBJ meshes, preview fixes, and export watertight models
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when AI-generated or scanned STL/OBJ meshes have holes or non-manifold edges blocking 3D printing.
  - 🚫 **Avoid fallback**: Do not send unverified AI-generated meshes with holes or inverted normals straight to 3D print slicers.
  - 💻 **Quickstart**: `git clone https://github.com/alphadl/mesh-repair-mcp  # local 3D mesh repair MCP`
  </details>
- 🎥 **[splat-walkthrough](https://github.com/michaelrubloff/splat-walkthrough)** `🌱 Community · @michaelrubloff` · `★ 169` · `workflow` · `🔀 +3d-game, web-av` — Free Coding Agent skill to direct 3D Gaussian Splatting scenes into controllable camera-path videos with Remotion
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to turn captured 3D Gaussian Splatting scenes into choreographed camera-walkthrough videos via Remotion.
  - 🚫 **Avoid fallback**: Do not manually drag a mouse and screen-record shaky 3DGS walkthroughs.
  - 💻 **Quickstart**: `npx skills add michaelrubloff/splat-walkthrough  # controllable 3DGS walkthrough video skill`
  </details>
- 📱 **[dsh-Go](https://github.com/ccch1mneyyy/dsh-Go)** `🌱 Community · @ccch1mneyyy` · `★ 59.8k` · `workflow` — Mobile companion & remote controller for DeepSeek Harness to run agents on-device or steer your PC remotely
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to monitor, approve, or remotely control local DeepSeek Harness sessions from your phone.
  - 🚫 **Avoid fallback**: Do not wrestle with raw SSH terminals on a tiny phone screen to steer long-running desktop agents.
  - 💻 **Quickstart**: `git clone https://github.com/ccch1mneyyy/dsh-Go.git && cd dsh-Go`
  </details>
- 🖥️ **[DSH Desktop](https://github.com/anywhere-labs/dsh-desktop)** `🌱 Community · @anywhere-labs` · `★ 37.8k` · `workflow` — Modern plugin-first desktop workspace built for the DeepSeek Harness (DSH) ecosystem
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when you want a native desktop workspace for managing DeepSeek Harness plugins and multi-agent sessions.
  - 🚫 **Avoid fallback**: Do not juggle scattered terminal tabs to oversee plugin-heavy multi-agent workflows.
  - 💻 **Quickstart**: `git clone https://github.com/anywhere-labs/dsh-desktop.git && git submodule update --init --recursive`
  </details>
- 🎬 **[anything2explainer](https://github.com/Vincentwei1021/anything2explainer)** `🌱 Community · @Vincentwei1021` · `★ 4.1k` · `workflow` · `🔀 +web-av` — Topic-in, narrated explainer-video-out skill generating black-canvas motion graphics with TTS voiceover
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to turn any technical topic or paper into a clean black-canvas motion-graphics explainer video with narration.
  - 🚫 **Avoid fallback**: Do not turn technical explainers into flat text slides when coded motion graphics explain concepts faster.
  - 💻 **Quickstart**: `git clone https://github.com/Vincentwei1021/anything2explainer.git`
  </details>
- 📈 **[CNEquity](https://github.com/rootSunc/CNEquity)** `🌱 Community · @rootSunc` · `★ 1.2k` · `mcp` · `🔀 +data-docs` — Open-source local China A-share financial data lake (86 daily datasets for Python, SQL, and AI agent analysis)
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for reproducible China A-share quantitative research, backtesting, and financial data queries via SQL/Python/AI.
  - 🚫 **Avoid fallback**: Do not scrape rate-limited, unadjusted web quote endpoints ad-hoc for quantitative backtesting.
  - 💻 **Quickstart**: `pip install cnequity`
  </details>
- 📊 **[google-trends-for-agent](https://github.com/meka-im/google-trends-for-agent)** `🌱 Community · @meka-im` · `★ 682` · `mcp` · `🔀 +data-docs` — MIT-licensed pytrends alternative for AI agents (CLI & MCP) with calibrated daily search volume anchors
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when agents need calibrated search-trend signals via CLI or MCP without flaky pytrends 429 failures.
  - 🚫 **Avoid fallback**: Do not rely on brittle legacy pytrends scrapers or guess market search interest.
  - 💻 **Quickstart**: `npx -y -p google-trends-for-agent gtfa snapshot Sora --geo US --json --pretty`
  </details>
- 🦴 **[Rigby2D](https://github.com/jaisurya-dev-art/rigby2d)** `🌱 Community · @jaisurya-dev-art` · `★ 593` · `mcp` · `🔀 +3d-game, web-av` — Open-source 2D skeletal animation editor with layered PSD auto-rigging and game/film export
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to auto-rig layered PSD artwork into 2D skeletal animations for games and motion videos.
  - 🚫 **Avoid fallback**: Do not redraw dozens of frame-by-frame sprite sheets when 2D skeletal rigging handles smooth motion.
  - 💻 **Quickstart**: `git clone https://github.com/jaisurya-dev-art/rigby2d.git`
  </details>
- 👁️ **[OpenLive](https://github.com/katipally/openlive)** `🌱 Community · @katipally` · `★ 447` · `cli` · `🔀 +web-av, dev-infra` — Open-source on-device voice + vision layer attachable to any LLM or coding agent
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to add a local on-device voice and vision interaction layer on top of any coding agent or model.
  - 🚫 **Avoid fallback**: Do not manually screenshot and paste UI frames repeatedly when a live voice+vision layer fits.
  - 💻 **Quickstart**: `git clone https://github.com/katipally/openlive.git`
  </details>
- 🎨 **[world-taste](https://github.com/StarKnightt/world-taste)** `🌱 Community · @StarKnightt` · `★ 411` · `workflow` · `🔀 +3d-game, web-av` — Coding agent skill providing 3D art direction, real visual references, and automated browser checks for Three.js
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when agent-built Three.js scenes look flat or plastic and need art direction plus browser visual verification.
  - 🚫 **Avoid fallback**: Do not ship flat default-lit graybox Three.js scenes without art direction and rendered browser inspection.
  - 💻 **Quickstart**: `npx skills add StarKnightt/world-taste`
  </details>
- 🏠 **[3D New Era AI](https://github.com/3dneweraai/3d-new-era-ai)** `🌱 Community · @3dneweraai` · `★ 408` · `mcp` · `🔀 +3d-game` — Open-source Rust home design and 3D floor-plan editor driven by AI conversation
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for AI-assisted architectural floor-plan drafting and interactive 3D interior visualization.
  - 🚫 **Avoid fallback**: Do not manually assemble walls and doors vertex-by-vertex in generic polygon editors for floor plans.
  - 💻 **Quickstart**: `git clone https://github.com/3dneweraai/3d-new-era-ai.git`
  </details>
- 📽️ **[oil-slide](https://github.com/oil-oil/oil-slide)** `🌱 Community · @oil-oil` · `★ 342` · `workflow` · `🔀 +web-av` — Image-first presentation generator skill for agents: designs each slide visually first, then rebuilds editable decks
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when agents need visually striking slide decks instead of repetitive bullet-point templates.
  - 🚫 **Avoid fallback**: Do not churn out monotonous text-only bullet slides for high-impact visual presentations.
  - 💻 **Quickstart**: `npx skills add oil-oil/oil-slide`
  </details>
- ✏️ **[SketchCraft](https://github.com/jasonsutter87/sketchcraft)** `🌱 Community · @jasonsutter87` · `★ 306` · `mcp` · `🔀 +3d-game` — Open-source SketchUp alternative with intuitive outline drawing, Push/Pull 3D extrusion, and scripting
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for fast architectural massing, woodworking, or scripted Push/Pull 3D extrusion workflows.
  - 🚫 **Avoid fallback**: Do not reach for complex NURBS surfacing suites for quick architectural massing and Push/Pull extrusions.
  - 💻 **Quickstart**: `git clone https://github.com/jasonsutter87/sketchcraft.git`
  </details>
- 🖥️ **[agent-desktop-fleet](https://github.com/CodeGeek04/agent-desktop-fleet)** `🌱 Community · @CodeGeek04` · `★ 277` · `mcp` · `🔀 +dev-infra` — Run multiple lightweight sandboxed Linux microVM desktops locally for GUI/computer-use AI agents via MCP
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when running concurrent computer-use GUI agents that each need an isolated lightweight Linux microVM desktop.
  - 🚫 **Avoid fallback**: Do not let GUI automation agents fight over your host mouse cursor or pollute your personal desktop.
  - 💻 **Quickstart**: `curl -fsSL https://raw.githubusercontent.com/CodeGeek04/agent-desktop-fleet/main/install.sh | sh`
  </details>
- ⚡ **[OpenECraft](https://github.com/nilres/OpenECraft)** `🌱 Community · @nilres` · `★ 213` · `mcp` · `🔀 +3d-game` — Open-source Rust electrical CAE editor for schematics, engineering reports, and 3D control-panel layout
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for industrial electrical schematics, automated BOM/wiring reports, and 3D panel layouts.
  - 🚫 **Avoid fallback**: Do not draw industrial electrical schematics in generic diagram tools lacking netlist and BOM validation.
  - 💻 **Quickstart**: `cargo run --release -p openecraft`
  </details>
- 🛡️ **[game-release-guard](https://github.com/huangzhuzhu75-bit/game-release-guard)** `🌱 Community · @huangzhuzhu75-bit` · `★ 182` · `mcp` · `🔀 +3d-game, dev-infra` — Release hardening MCP for Unity, Godot, Unreal, Cocos & GameMaker: strip symbols, obfuscate, and audit builds
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use before shipping Unity, Godot, or Unreal builds to strip debug symbols, obfuscate, and audit release artifacts.
  - 🚫 **Avoid fallback**: Do not ship game builds containing unstripped debug symbols, plaintext dev keys, or unaudited binaries.
  - 💻 **Quickstart**: `git clone https://github.com/huangzhuzhu75-bit/game-release-guard.git`
  </details>
- 🧍 **[ai-3d-character-pipeline](https://github.com/bakboem/ai-3d-character-pipeline)** `🌱 Community · @bakboem` · `★ 160` · `mcp` · `🔀 +3d-game, web-av` — Text-to-60fps WebGPU-ready rigged & animated 3D character pipeline (~1.1 MB GLB via Codex, Tripo MCP, Blender, Mixamo)
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to generate rigged, animated, WebGPU-ready (~1.1 MB GLB) 3D characters end-to-end from text prompts.
  - 🚫 **Avoid fallback**: Do not drop unrigged, 100MB static AI mesh exports straight into interactive browser character scenes.
  - 💻 **Quickstart**: `git clone https://github.com/bakboem/ai-3d-character-pipeline.git`
  </details>
- 🗣️ **[Libra-TTS](https://github.com/ekambrar100/Libra-TTS)** `🌱 Community · @ekambrar100` · `★ 100` · `model` · `🔀 +web-av` — Compact 0.3B-parameter multilingual TTS supporting 16 languages and 8 voices faster than real time on Mac/PC
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for fast, lightweight 16-language local TTS on a Mac or PC when VRAM is limited.
  - 🚫 **Avoid fallback**: Do not deploy massive multi-GPU speech models when a 0.3B faster-than-realtime multilingual TTS fits.
  - 💻 **Quickstart**: `pip install 'libra-tts[ja] @ git+https://github.com/ekambrar100/Libra-TTS'`
  </details>
- 📋 **[Atlassian MCP (Jira & Confluence)](https://github.com/sooperset/mcp-atlassian)** `🌱 Community · @sooperset` · `★ 6.2k` · `mcp-server` · `🔀 +office-biz` — MCP server for Jira issue tracking and Confluence wiki search/editing (Cloud & Server/DC)
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when agents need to read/update Confluence wikis and triage or create Jira tickets.
  - 🚫 **Avoid fallback**: Do not copy-paste Confluence pages manually or hand-assemble Atlassian ADF JSON.
  - 💻 **Quickstart**: `uvx mcp-atlassian`
  </details>
- 📮 **[Google Workspace MCP](https://github.com/taylorwilsdon/google_workspace_mcp)** `🌱 Community · @taylorwilsdon` · `★ 3.7k` · `mcp-server` · `🔀 +office-biz` — Unified open-source MCP server for Gmail, Google Calendar, Drive, Docs, Sheets, Slides, and Tasks
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to give self-hosted or local coding agents unified access to Gmail, Calendar, Drive, Docs, and Sheets.
  - 🚫 **Avoid fallback**: Do not write separate OAuth2 and pagination wrappers for each Google Workspace API.
  - 💻 **Quickstart**: `uvx workspace-mcp`
  </details>
- 💬 **[Slack MCP Server](https://github.com/korotovsky/slack-mcp-server)** `🌱 Community · @korotovsky` · `★ 1.9k` · `mcp-server` · `🔀 +office-biz` — Slack MCP server for searching channel history, summarizing threads, and posting updates
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to summarize noisy Slack threads, extract action items, and post automated digests.
  - 🚫 **Avoid fallback**: Do not manually dig through hundreds of Slack messages or rely on one-way webhooks when bidirectional context is needed.
  - 💻 **Quickstart**: `npx -y slack-mcp-server@latest`
  </details>
- 🏛️ **[TradingAgents](https://github.com/TauricResearch/TradingAgents)** `🌱 Community · @TauricResearch` · `★ 126.5k` · `framework` · `🔀 +quant-science` — Multi-agent financial research framework modeling fundamental, sentiment, technical, and risk analyst teams
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for multi-perspective investment research combining fundamental, sentiment, technical, and risk agents.
  - 🚫 **Avoid fallback**: Do not ask a single ungrounded LLM prompt for investment calls without structured multi-factor analysis.
  - 💻 **Quickstart**: `pip install tradingagents # https://github.com/TauricResearch/TradingAgents`
  </details>
- 💼 **[AI Hedge Fund](https://github.com/virattt/ai-hedge-fund)** `🌱 Community · @virattt` · `★ 65.1k` · `framework` · `🔀 +quant-science` — Open-source multi-agent hedge fund research simulator with valuation, fundamentals, and portfolio risk agents
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for educational multi-style valuation analysis, thesis generation, and historical portfolio simulation.
  - 🚫 **Avoid fallback**: Do not wire unverified simulation agents directly to live capital without deterministic risk engines.
  - 💻 **Quickstart**: `poetry run python src/main.py --ticker AAPL,MSFT`
  </details>
- 📲 **[Mobile MCP](https://github.com/mobile-next/mobile-mcp)** `🌱 Community · @mobile-next` · `★ 11.4k` · `mcp-server` · `🔀 +mobile-desktop` — MCP server enabling AI agents to inspect accessibility trees, tap, swipe, and automate iOS/Android devices
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use so coding agents can directly interact with, screenshot, and verify live iOS/Android simulator apps.
  - 🚫 **Avoid fallback**: Do not rely on blind pixel coordinates when accessibility-tree Mobile MCP inspection is available.
  - 💻 **Quickstart**: `npx -y @mobilenext/mobile-mcp@latest`
  </details>
- 🛠️ **[MobileBuildMCP (XcodeBuildMCP)](https://github.com/getsentry/MobileBuildMCP)** `🌱 Community · Sentry / @cameroncooke` · `★ 6.7k` · `mcp-server` · `🔀 +mobile-desktop` — MCP server & CLI giving agents structured control over Xcode builds, Swift tests, simulators, and device logs
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use during iOS/macOS Swift development so agents run clean Xcode builds, tests, and simulator logs reliably.
  - 🚫 **Avoid fallback**: Do not let agents struggle with raw xcodebuild flags and giant unstructured build logs.
  - 💻 **Quickstart**: `npx -y xcodebuildmcp@latest`
  </details>
- 🎯 **[Framelink Figma MCP](https://github.com/GLips/Figma-Context-MCP)** `🌱 Community · @GLips` · `★ 16.5k` · `mcp-server` · `🔀 +design-creative, web-av` — MCP server distilling Figma design files into clean layout trees, typography, and color tokens for coding agents
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for high-fidelity design-to-code from Figma links so agents read exact layout, spacing, and tokens.
  - 🚫 **Avoid fallback**: Do not rely solely on a blurry screenshot for pixel-accurate UI implementation when Figma MCP gives exact specs.
  - 💻 **Quickstart**: `npx -y figma-developer-mcp --figma-api-key=YOUR_KEY --stdio`
  </details>
- 🔌 **[KiCAD MCP Server](https://github.com/mixelpixx/KiCAD-MCP-Server)** `🌱 Community · @mixelpixx` · `★ 4.0k` · `mcp-server` · `🔀 +hw-robotics` — MCP server enabling AI agents to inspect/edit KiCad schematics & PCBs, check DRC rules, and export Gerbers
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to let agents inspect KiCad schematics/PCBs, verify DRC/footprints, and automate BOM/Gerber workflows.
  - 🚫 **Avoid fallback**: Do not ask LLMs to freehand raw KiCad S-expression PCB traces without MCP/KiCad DRC validation.
  - 💻 **Quickstart**: `https://github.com/mixelpixx/KiCAD-MCP-Server`
  </details>
- 🤖 **[ROS MCP Server](https://github.com/robotmcp/ros-mcp-server)** `🌱 Community · @robotmcp` · `★ 1.6k` · `mcp-server` · `🔀 +hw-robotics` — Open-source MCP bridge connecting AI agents to ROS/ROS 2 topics, services, and robot actions
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to bridge LLM task planners safely to live ROS/ROS 2 topics, services, and sensor feedback.
  - 🚫 **Avoid fallback**: Do not send unchecked raw motor serial commands from an LLM without ROS safety/velocity controllers.
  - 💻 **Quickstart**: `uvx ros-mcp-server`
  </details>
- 🔬 **[Paper Search MCP](https://github.com/openags/paper-search-mcp)** `🌱 Community · OpenAGS` · `★ 3.3k` · `mcp-server` · `🔀 +research-pkm` — Unified academic search & PDF download MCP/CLI spanning arXiv, PubMed, bioRxiv, Semantic Scholar, and Crossref
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for cross-database academic discovery and field-level DOI/citation verification against Crossref & PubMed.
  - 🚫 **Avoid fallback**: Do not ship LLM-generated bibliography entries without verifying every DOI/PMID against live academic indexes.
  - 💻 **Quickstart**: `uvx paper-search-mcp`
  </details>
- 🔥 **[Matt Pocock Engineering Skills (Grill Me / Handoff)](https://github.com/mattpocock/skills)** `🌱 Community · Matt Pocock` · `★ 349.9k` · `skill` · `🔀 +dev-infra` — 349k-star engineering skill pack featuring `grill-me` (pre-code design interview), `handoff` (clean session transfer), and TDD
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use before non-trivial features so the coding agent interviews you on edge cases (`grill-me`) and hands off sessions cleanly.
  - 🚫 **Avoid fallback**: Do not let coding agents guess ambiguous requirements silently and dump thousands of unreviewed lines.
  - 💻 **Quickstart**: `npx skills@latest add mattpocock/skills`
  </details>
- 🦸 **[Superpowers Workflow Skills](https://github.com/obra/superpowers)** `🌱 Community · Jesse Vincent (@obra)` · `★ 339.3k` · `skill` · `🔀 +dev-infra` — 339k-star plan-first development methodology chaining design specs, git worktrees, subagent-per-task TDD, and review
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for multi-hour, multi-file engineering builds requiring disciplined subagent decomposition, worktrees, and TDD.
  - 🚫 **Avoid fallback**: Do not run sprawling multi-module builds in a single monolithic context without worktree isolation and TDD gates.
  - 💻 **Quickstart**: `npx skills add obra/superpowers`
  </details>
- 🧭 **[Karpathy Coding Guardrails](https://github.com/multica-ai/andrej-karpathy-skills)** `🌱 Community · Multica / Karpathy-inspired` · `★ 241.6k` · `skill` · `🔀 +dev-infra` — 241k-star behavioral guardrail eliminating silent LLM assumptions, over-abstraction, and unrequested drive-by edits
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use on mature production codebases to enforce surgical diffs, explicit assumptions, and zero unrequested refactoring.
  - 🚫 **Avoid fallback**: Do not let agents bloat surgical bugfixes with speculative abstractions and unrelated formatting churn.
  - 💻 **Quickstart**: `npx skills add multica-ai/andrej-karpathy-skills`
  </details>
- 🪨 **[Caveman Token-Saver Skill & Proxy](https://github.com/JuliusBrussee/caveman)** `🌱 Community · @JuliusBrussee` · `★ 127.1k` · `skill` · `🔀 +dev-infra` — 127k-star token-efficiency skill & proxy cutting verbose agent chatter and bloated tool outputs while preserving solve rate
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use during heavy coding sessions to eliminate filler prose, compress tool outputs, and cut token spend by ~20%+.
  - 🚫 **Avoid fallback**: Do not burn context budget on polite boilerplate and uncompressed verbose CLI dumps.
  - 💻 **Quickstart**: `npx skills add JuliusBrussee/caveman -g`
  </details>
- 📐 **[Addy Osmani Production Engineering Skills](https://github.com/addyosmani/agent-skills)** `🌱 Community · Addy Osmani` · `★ 125.3k` · `skill` · `🔀 +dev-infra, web-av` — Addy Osmani's 125k-star suite of 26 senior-engineer workflows covering `/spec`, `/plan`, `/build`, `/test`, `/review`, and `/ship`
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to standardize spec-driven engineering, performance budgets, accessibility checks, and release gates across coding agents.
  - 🚫 **Avoid fallback**: Do not skip structured engineering specs and quality gates on production software deliveries.
  - 💻 **Quickstart**: `npx skills add addyosmani/agent-skills`
  </details>
- 🗜️ **[Context Mode](https://github.com/mksglu/context-mode)** `🌱 Community · @mksglu` · `★ 41.9k` · `cli` · `🔀 +dev-infra` — Local plugin isolating massive CLI/test/log tool outputs in an indexed SQLite FTS5 sandbox out of the agent context window
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use whenever large test logs, build outputs, or API payloads blow up the coding agent's context window.
  - 🚫 **Avoid fallback**: Do not dump tens of thousands of raw build or test log lines directly into the main LLM context window.
  - 💻 **Quickstart**: `npm i -g context-mode`
  </details>
- 🎞️ **[PPTAgent](https://github.com/icip-cas/PPTAgent)** `🌱 Community · ICIP-CAS` · `★ 5.3k` · `framework` · `🔀 +office-biz, design-creative` — Two-stage reflective agentic framework turning long documents/papers into structured, visually critiqued `.pptx` presentations
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to convert long reports or papers into structured `.pptx` decks with automated layout reference and visual self-critique.
  - 🚫 **Avoid fallback**: Do not cram 800 words of unformatted bullets onto a slide without layout hierarchy and overflow inspection.
  - 💻 **Quickstart**: `https://github.com/icip-cas/PPTAgent`
  </details>

### 📊 Data, Search, Scientific Compute & Docs (`data-docs` · 53 — 🏛️ Official 40 / 🌱 Community 13)

_High-speed tabular analytics (DuckDB/Polars), PDF/OCR/document parsing for LLMs, hybrid BM25+vector search, scientific numerical solvers, and programmable typesetting._

#### 🏛️ Official & Core Upstream

- 📐 **[Python + NumPy + SciPy](https://github.com/scipy/scipy)** `🏛️ Official · NumPy & SciPy Core` · `★ 15.3k` · `library` · `🔀 +agent-ops, 3d-game, quant-science` — Vectorized numerical computing, linear algebra, signal processing, statistical modeling, and optimization solvers
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for matrix operations, numerical integration, curve fitting, physics/geometry simulation, and DSP filtering.
  - 🚫 **Avoid fallback**: Do not write nested pure-Python for-loops for matrix math, FFTs, or numerical optimization.
  - 💻 **Quickstart**: `pip install numpy scipy`
  </details>
- 📊 **[Apache ECharts](https://github.com/apache/echarts)** `🏛️ Official · Apache Software Foundation` · `★ 68.0k` · `library` · `🔀 +web-av, office-biz, quant-science` — Enterprise open-source charting library with rich statistical charts, dashboards, zooming, and large-data sampling
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for production business charts, financial candlesticks, sankey/graph views, and large-dataset Canvas plotting.
  - 🚫 **Avoid fallback**: Do not hand-calculate SVG axes, tick labels, and tooltip collision logic for standard statistical charts.
  - 💻 **Quickstart**: `npm install echarts`
  </details>
- 📈 **[D3.js](https://github.com/d3/d3)** `🏛️ Official · Observable / Mike Bostock` · `★ 114.1k` · `library` · `🔀 +web-av` — Low-level data-driven visualization primitives for custom SVG/Canvas layouts, scales, projections, and force graphs
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for bespoke editorial graphics, custom force-directed layouts, treemaps, or custom geo projections.
  - 🚫 **Avoid fallback**: Do not fight rigid chart templates for bespoke layouts or hand-roll unstable force-simulation loops.
  - 💻 **Quickstart**: `npm install d3`
  </details>
- 🧜 **[Mermaid](https://github.com/mermaid-js/mermaid)** `🏛️ Official · Mermaid.js` · `★ 91.5k` · `library` · `🔀 +web-av` — Text-to-diagram engine for flowcharts, sequence diagrams, ERDs, Gantt charts, and state machines in Markdown
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use whenever an agent needs version-controlled flowcharts, sequence diagrams, or ERDs rendered cleanly.
  - 🚫 **Avoid fallback**: Do not draw misaligned ASCII box-art diagrams or hardcode raw SVG arrow coordinates.
  - 💻 **Quickstart**: `npm install mermaid  # or npx @mermaid-js/mermaid-cli -i in.mmd -o out.svg`
  </details>
- 🔺 **[Trimesh](https://github.com/mikedh/trimesh)** `🏛️ Official · Michael Dawson-Haggerty` · `★ 3.8k` · `library` · `🔀 +3d-game` — Python library for loading, repairing, measuring, slicing, and converting triangular 3D meshes (STL/OBJ/GLB)
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use in Python pipelines to validate mesh watertightness, compute volume/inertia, slice, or convert STL/OBJ/GLB.
  - 🚫 **Avoid fallback**: Do not spawn a full headless Blender process just to inspect mesh bounds, watertightness, or convert STL/GLB.
  - 💻 **Quickstart**: `pip install 'trimesh[easy]'`
  </details>
- ☁️ **[Open3D](https://github.com/isl-org/Open3D)** `🏛️ Official · Intel ISL / Open3D` · `★ 14.3k` · `library` · `🔀 +3d-game` — Modern library for 3D point cloud processing, ICP registration, surface reconstruction, and RGB-D perception
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for LiDAR point cloud filtering, ICP registration, Poisson surface reconstruction, or RGB-D fusion.
  - 🚫 **Avoid fallback**: Do not write naive pure-Python loops for point-cloud nearest-neighbor search or normal estimation.
  - 💻 **Quickstart**: `pip install open3d`
  </details>
- 📉 **[dbt-charts](https://github.com/dbt-labs/dbt-charts)** `🏛️ Official · dbt Labs` · `★ 616` · `workflow` · `🔀 +agent-ops` — Official dbt Labs declarative YAML dashboard layer over SQL — easy for AI agents to author and humans to review
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when agents generate Git-reviewable dashboards directly on top of dbt SQL models.
  - 🚫 **Avoid fallback**: Do not rely on unversioned click-ops BI dashboards or disconnected ad-hoc SQL snippets.
  - 💻 **Quickstart**: `pip install dbt-charts  # declarative YAML dashboards over dbt SQL`
  </details>
- 🦆 **[DuckDB](https://github.com/duckdb/duckdb)** `🏛️ Official · DuckDB Foundation` · `★ 44.0k` · `cli` · `🔀 +agent-ops, quant-science, db-cloud, office-biz` — In-process analytical SQL database querying multi-GB Parquet, CSV, JSON, and S3 files directly in milliseconds
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use whenever agents need fast SQL aggregations, joins, or window functions over large CSV/Parquet/JSONL files.
  - 🚫 **Avoid fallback**: Do not OOM by loading multi-GB CSVs into pandas in memory or spin up a full Postgres cluster for local OLAP.
  - 💻 **Quickstart**: `duckdb -c "SELECT * FROM 'data/*.parquet' LIMIT 10;"`
  </details>
- 🐻‍❄️ **[Polars](https://github.com/pola-rs/polars)** `🏛️ Official · Polars` · `★ 40.8k` · `library` · `🔀 +agent-ops, quant-science, office-biz` — Multi-threaded Rust DataFrame engine for Python/Rust with lazy query optimization and out-of-core streaming
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for high-speed Python ETL, feature engineering, and million-row transforms (5–50x faster than Pandas).
  - 🚫 **Avoid fallback**: Do not run row-by-row Pandas .apply(lambda) loops over million-row datasets.
  - 💻 **Quickstart**: `uv add polars`
  </details>
- 📑 **[Docling](https://github.com/docling-project/docling)** `🏛️ Official · IBM / LF AI (docling-project)` · `★ 72.1k` · `cli` · `🔀 +agent-ops, office-biz, research-pkm` — High-accuracy document parser converting complex multi-column PDFs, scans, DOCX, and PPTX into structured Markdown/JSON
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to parse complex multi-column PDFs, scanned reports, and intricate tables into clean LLM-ready Markdown/JSON.
  - 🚫 **Avoid fallback**: Do not use naive raw text extractors that scramble multi-column layouts and destroy financial table structure.
  - 💻 **Quickstart**: `docling report.pdf --to md`
  </details>
- 📝 **[MarkItDown](https://github.com/microsoft/markitdown)** `🏛️ Official · Microsoft` · `★ 202.4k` · `cli` · `🔀 +agent-ops` — Microsoft's lightweight utility converting Office docs (DOCX/XLSX/PPTX), PDFs, HTML, and zips into clean Markdown
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for fast, lightweight conversion of everyday Office attachments and HTML into token-efficient Markdown.
  - 🚫 **Avoid fallback**: Do not dump raw Office XML or noisy unstripped HTML straight into an agent's context window.
  - 💻 **Quickstart**: `pip install 'markitdown[all]' && markitdown deck.pptx > deck.md`
  </details>
- 📄 **[Typst](https://github.com/typst/typst)** `🏛️ Official · Typst GmbH` · `★ 57.9k` · `cli` · `🔀 +web-av, design-creative, office-biz, research-pkm` — Modern Rust programmable typesetting system compiling publication-grade PDFs, math, and reports in milliseconds
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when agents generate publication-grade PDFs, technical specs, or math-heavy reports with millisecond compile times.
  - 🚫 **Avoid fallback**: Do not fight brittle multi-pass LaTeX package conflicts or sloppy browser print-to-PDF dumps for clean reports.
  - 💻 **Quickstart**: `typst compile report.typ report.pdf`
  </details>
- 📚 **[PyMuPDF (fitz)](https://github.com/pymupdf/PyMuPDF)** `🏛️ Official · Artifex Software` · `★ 11.3k` · `library` — Ultra-fast C-backed Python library for PDF text/bbox extraction, high-DPI page rendering, redaction, and form editing
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for high-speed bbox text extraction, rendering PDF pages to PNG for vision models, or programmatic PDF manipulation.
  - 🚫 **Avoid fallback**: Do not use slow pure-Python PDF parsers for high-DPI page rendering or bulk coordinate-level extraction.
  - 💻 **Quickstart**: `pip install pymupdf pymupdf4llm`
  </details>
- 🧲 **[Qdrant](https://github.com/qdrant/qdrant)** `🏛️ Official · Qdrant` · `★ 36.1k` · `infra` · `🔀 +agent-ops` — Production Rust vector database with native dense+sparse hybrid search, rich payload filtering, and quantization
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for production multi-tenant RAG or million-scale agent memory requiring hybrid dense+sparse search and payload filters.
  - 🚫 **Avoid fallback**: Do not brute-force cosine similarity in Python memory over 100k+ vectors when filtered ANN indexing is needed.
  - 💻 **Quickstart**: `docker run -p 6333:6333 qdrant/qdrant`
  </details>
- ⚡ **[LanceDB](https://github.com/lancedb/lancedb)** `🏛️ Official · LanceDB` · `★ 12.1k` · `library` · `🔀 +agent-ops` — Serverless embedded multimodal vector database built on Lance/Arrow with zero-ops disk persistence and hybrid search
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when local apps, desktop agents, or serverless functions need persistent hybrid vector+FTS search with zero DB ops.
  - 🚫 **Avoid fallback**: Do not force users of local/embedded agent apps to deploy and manage heavy external vector database clusters.
  - 💻 **Quickstart**: `pip install lancedb`
  </details>
- 🔄 **[Pandoc](https://github.com/jgm/pandoc)** `🏛️ Official · John MacFarlane` · `★ 47.3k` · `cli` · `🔀 +dev-infra, research-pkm, office-biz` — Universal document converter translating seamlessly across Markdown, DOCX, LaTeX, EPUB, HTML, and CSL citations
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for multi-format document pipelines requiring TOC, footnotes, and BibTeX/CSL citation processing.
  - 🚫 **Avoid fallback**: Do not write regex scripts to convert Markdown into LaTeX or DOCX—nested lists and escaping will break.
  - 💻 **Quickstart**: `pandoc report.md -o report.docx --toc --citeproc`
  </details>
- 🔥 **[Firecrawl](https://github.com/firecrawl/firecrawl)** `🏛️ Official · Firecrawl (Mendable)` · `★ 221.2k` · `mcp` · `🔀 +dev-infra, agent-ops, growth-life` — Web crawling and scraping engine turning JS-rendered sites into clean LLM-ready Markdown and structured JSON
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to crawl docs sites or dynamic web pages into clean, low-noise Markdown or structured JSON for agents.
  - 🚫 **Avoid fallback**: Do not feed raw HTML full of navbars, scripts, and boilerplate straight into an LLM context window.
  - 💻 **Quickstart**: `npx -y firecrawl-mcp  # or self-host via docker compose`
  </details>
- ⚡ **[ripgrep (rg)](https://github.com/BurntSushi/ripgrep)** `🏛️ Official · Andrew Gallant (BurntSushi)` · `★ 71.1k` · `cli` · `🔀 +dev-infra` — Ultra-fast recursive regex code search CLI respecting .gitignore and skipping binaries automatically
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use as the default fast code-search CLI in large repos while automatically ignoring node_modules and .git.
  - 🚫 **Avoid fallback**: Do not run unfiltered grep -rn across repos where node_modules and build artifacts flood agent output.
  - 💻 **Quickstart**: `rg -n --glob '*.ts' 'createRouter' src/`
  </details>
- 🔧 **[jq](https://github.com/jqlang/jq)** `🏛️ Official · jqlang` · `★ 36.6k` · `cli` · `🔀 +dev-infra` — Lightweight CLI JSON processor for slicing, filtering, and reshaping API payloads in shell pipelines
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to extract exact fields from bulky API JSON responses or logs before reading them into agent context.
  - 🚫 **Avoid fallback**: Do not parse nested JSON with sed/awk regexes or dump huge unfiltered JSON payloads into agent context.
  - 💻 **Quickstart**: `jq '.items[] | {name: .full_name, stars: .stargazers_count}' resp.json`
  </details>
- 📈 **[Metabase](https://github.com/metabase/metabase)** `🏛️ Official · Metabase` · `★ 51.0k` · `platform` · `🔀 +office-biz, db-cloud` — Open-source Business Intelligence and embedded analytics dashboard platform
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for self-serve BI dashboards, scheduled business reports, and direct SQL/visual querying.
  - 🚫 **Avoid fallback**: Do not hand-build one-off static HTML charts every week for recurring business KPI reporting.
  - 💻 **Quickstart**: `docker run -d -p 3000:3000 metabase/metabase`
  </details>
- 🔎 **[Exa Search MCP](https://github.com/exa-labs/exa-mcp-server)** `🏛️ Official · Exa` · `★ 5.3k` · `mcp-server` · `🔀 +office-biz, agent-ops, research-pkm, growth-life` — Neural semantic web search, company research, and clean content extraction MCP server for agents
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for high-signal market research, finding similar companies/papers, and clean page extraction.
  - 🚫 **Avoid fallback**: Do not rely on noisy SEO search snippets for deep company or academic research.
  - 💻 **Quickstart**: `npx -y exa-mcp-server`
  </details>
- 🌐 **[Tavily Research MCP](https://github.com/tavily-ai/tavily-mcp)** `🏛️ Official · Tavily` · `★ 2.5k` · `mcp-server` · `🔀 +office-biz, agent-ops, research-pkm, growth-life` — Production MCP server for real-time web search, structured URL extraction, and site crawling
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for real-time web research, pricing-page extraction, and targeted site mapping.
  - 🚫 **Avoid fallback**: Do not use fragile regex HTML scrapers to extract clean text from modern websites.
  - 💻 **Quickstart**: `npx -y tavily-mcp@latest`
  </details>
- 📊 **[OpenBB Platform](https://github.com/openbq-org/OpenBB)** `🏛️ Official · OpenBB` · `★ 76.4k` · `framework` · `🔀 +quant-science` — Open-source unified financial data platform for analysts, quants, and AI agents across equities, macro, and derivatives
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for unified Python/REST access to equities, macro indicators, filings, options, and financial news.
  - 🚫 **Avoid fallback**: Do not maintain brittle one-off scrapers across incompatible financial data providers.
  - 💻 **Quickstart**: `pip install openbb`
  </details>
- 📉 **[yfinance](https://github.com/ranaroussi/yfinance)** `🏛️ Official · Ran Aroussi` · `★ 26.2k` · `library` · `🔀 +quant-science` — Zero-key Python library for historical stock/ETF OHLCV, dividends, splits, options chains, and fundamentals
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for rapid prototyping, quick equity/ETF historical prices, options chains, and basic fundamentals.
  - 🚫 **Avoid fallback**: Do not scrape finance website HTML tables to obtain historical OHLCV data.
  - 💻 **Quickstart**: `pip install yfinance`
  </details>
- 🧮 **[Google OR-Tools](https://github.com/google/or-tools)** `🏛️ Official · Google` · `★ 14.7k` · `library` · `🔀 +quant-science` — Google's open-source operations research suite for linear/integer programming, CP-SAT scheduling, and vehicle routing
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for workforce scheduling, vehicle routing (VRP), bin packing, and constrained combinatorial optimization.
  - 🚫 **Avoid fallback**: Do not ask an LLM to eyeball complex shift schedules or brute-force NP-hard constraint problems.
  - 💻 **Quickstart**: `pip install ortools`
  </details>
- ⚡ **[VectorBT](https://github.com/polakowo/vectorbt)** `🏛️ Official · Oleg Polakow` · `★ 10.2k` · `library` · `🔀 +quant-science` — Numba-accelerated vectorized backtesting engine capable of sweeping thousands of strategy parameters in seconds
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for rapid factor discovery and sweeping thousands of strategy parameter combinations in seconds.
  - 🚫 **Avoid fallback**: Do not run thousands of parameter-sweep backtests using slow pure-Python row loops.
  - 💻 **Quickstart**: `pip install vectorbt`
  </details>
- 🔭 **[Astropy](https://github.com/astropy/astropy)** `🏛️ Official · Astropy` · `★ 5.5k` · `library` · `🔀 +quant-science` — Core astronomy and astrophysics Python library for celestial coordinates, FITS I/O, and physical units
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for FITS astronomical imagery, celestial coordinate transforms, precise time scales, and physical units.
  - 🚫 **Avoid fallback**: Do not hand-code spherical approximations for precession/nutation or raw FITS binary parsers.
  - 💻 **Quickstart**: `pip install astropy`
  </details>
- 🧪 **[RDKit](https://github.com/rdkit/rdkit)** `🏛️ Official · RDKit` · `★ 3.7k` · `library` · `🔀 +quant-science` — Open-source cheminformatics toolkit for SMILES parsing, molecular fingerprints, substructure search, and 3D conformers
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for parsing SMILES/SDF molecules, computing descriptors/fingerprints, and rendering chemical structures.
  - 🚫 **Avoid fallback**: Do not parse SMILES with regex or let LLMs guess molecular weights and stereochemistry.
  - 💻 **Quickstart**: `pip install rdkit`
  </details>
- 📑 **[EdgarTools (SEC EDGAR)](https://github.com/dgunning/edgartools)** `🏛️ Official · Dwight Gunning` · `★ 3.0k` · `library` · `🔀 +quant-science, office-biz` — Python library for reading and analyzing SEC EDGAR 10-K/10-Q/8-K filings, XBRL financials, and insider Form 4s
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to extract exact official SEC 10-K/10-Q financial statements (XBRL) and filing sections without PDF OCR errors.
  - 🚫 **Avoid fallback**: Do not OCR messy PDF annual reports when official structured SEC XBRL filings are directly queryable.
  - 💻 **Quickstart**: `pip install edgartools`
  </details>
- 🐘 **[Postgres MCP Pro](https://github.com/crystaldba/postgres-mcp)** `🏛️ Official · Crystal DBA` · `★ 3.5k` · `mcp-server` · `🔀 +db-cloud, agent-ops` — PostgreSQL MCP with configurable read-only mode, EXPLAIN plan analysis, index tuning, and DB health checks
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to diagnose slow Postgres queries, inspect EXPLAIN plans, recommend indexes, and run safe read-only audits.
  - 🚫 **Avoid fallback**: Do not give agents unrestricted psql write access or guess composite indexes without EXPLAIN analysis.
  - 💻 **Quickstart**: `pipx install postgres-mcp && postgres-mcp --access-mode=restricted`
  </details>
- 🟡 **[ClickHouse Official MCP](https://github.com/ClickHouse/mcp-clickhouse)** `🏛️ Official · ClickHouse` · `★ 933` · `mcp-server` · `🔀 +db-cloud` — Official ClickHouse MCP server for fast read-only OLAP queries over billion-row event and log tables
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for rapid OLAP aggregations and anomaly drill-downs over massive ClickHouse event/log tables.
  - 🚫 **Avoid fallback**: Do not export millions of raw event rows into local Pandas memory when ClickHouse aggregates them in milliseconds.
  - 💻 **Quickstart**: `uvx mcp-clickhouse`
  </details>
- 🧱 **[dbt Official MCP](https://github.com/dbt-labs/dbt-mcp)** `🏛️ Official · dbt Labs` · `★ 626` · `mcp-server` · `🔀 +db-cloud, office-biz` — Official dbt MCP server exposing warehouse lineage, Semantic Layer metrics, and dbt model commands
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when enterprise metrics live in dbt so agents query canonical Semantic Layer definitions and verify lineage.
  - 🚫 **Avoid fallback**: Do not let agents invent inconsistent ad-hoc SQL metric definitions bypassing your dbt Semantic Layer.
  - 💻 **Quickstart**: `uvx dbt-mcp`
  </details>
- 🧜 **[Mermaid CLI (mmdc)](https://github.com/mermaid-js/mermaid-cli)** `🏛️ Official · Mermaid` · `★ 5.2k` · `cli` · `🔀 +design-creative, office-biz` — Official headless CLI rendering Mermaid text diagrams into crisp SVG, PNG, or PDF assets
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to render version-controlled flowcharts, sequence diagrams, ERDs, and Gantt charts into crisp SVG/PNG.
  - 🚫 **Avoid fallback**: Do not manually drag flowchart boxes in slide editors when code-driven Mermaid diagrams render cleanly.
  - 💻 **Quickstart**: `npx -p @mermaid-js/mermaid-cli mmdc -i diagram.mmd -o diagram.svg`
  </details>
- 🌐 **[PDFMathTranslate (pdf2zh)](https://github.com/PDFMathTranslate/PDFMathTranslate)** `🏛️ Official · PDFMathTranslate` · `★ 39.1k` · `cli` · `🔀 +research-pkm, office-biz` — Layout-preserving scientific PDF translator (`pdf2zh` CLI & MCP) keeping equations, figures, tables, and bookmarks intact
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to translate academic PDFs while preserving exact mathematical typesetting, figures, and two-column layouts.
  - 🚫 **Avoid fallback**: Do not extract plain text to translate scientific PDFs and destroy formulas, vector figures, and layout.
  - 💻 **Quickstart**: `pip install pdf2zh && pdf2zh paper.pdf`
  </details>
- 🕷️ **[Apify Official MCP](https://github.com/apify/apify-mcp-server)** `🏛️ Official · Apify` · `★ 21.2k` · `mcp-server` · `🔀 +growth-life, office-biz` — Official Apify MCP exposing thousands of ready-made Actors for e-commerce, social media, Google Maps, and SERP extraction
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for structured data extraction from e-commerce sites, social platforms, Google Maps, and search results.
  - 🚫 **Avoid fallback**: Do not build brittle custom scrapers from scratch for heavily protected social or e-commerce sites.
  - 💻 **Quickstart**: `npx -y @apify/actors-mcp-server`
  </details>
- 📘 **[python-docx](https://github.com/python-openxml/python-docx)** `🏛️ Official · python-openxml` · `★ 5.8k` · `library` · `🔀 +office-biz` — Canonical Python library for creating and modifying native Microsoft Word (.docx) documents with exact styles and tables
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use whenever deliverables must be editable, professionally styled native `.docx` Word files.
  - 🚫 **Avoid fallback**: Do not rename HTML/Markdown or export unstyled blobs when clean native OpenXML `.docx` structure is expected.
  - 💻 **Quickstart**: `pip install python-docx`
  </details>
- ⚡ **[Marp CLI](https://github.com/marp-team/marp-cli)** `🏛️ Official · Marp Team` · `★ 4.0k` · `cli` · `🔀 +office-biz` — Fast headless CLI converting clean Markdown slide decks into `.pptx` (including editable mode), `.pdf`, or `.html`
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for ultra-fast, low-token Markdown-to-PDF/PPTX/HTML slide compilation directly from the CLI.
  - 🚫 **Avoid fallback**: Do not write hundreds of lines of manual coordinate boilerplate when clean Markdown + CSS themes compile in 1 second.
  - 💻 **Quickstart**: `npx @marp-team/marp-cli@latest deck.md --pptx -o deck.pptx`
  </details>
- 👁️ **[PaddleOCR (PP-StructureV3)](https://github.com/PaddlePaddle/PaddleOCR)** `🏛️ Official · PaddlePaddle` · `★ 94.6k` · `library` · `🔀 +office-biz` — 94k-star industrial multilingual OCR & document-structure toolkit excelling at scanned CJK PDFs, receipts, seals, and tables
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use on skewed photos of receipts/invoices, stamped scanned contracts, CJK documents, and complex borderless tables.
  - 🚫 **Avoid fallback**: Do not run text-layer PDF readers on scanned images or weak Latin-only OCR on stamped CJK financial receipts.
  - 💻 **Quickstart**: `pip install paddleocr && paddleocr --image_dir invoice.jpg`
  </details>
- 🕸️ **[Crawl4AI](https://github.com/unclecode/crawl4ai)** `🏛️ Official · Crawl4AI` · `★ 89.1k` · `framework` · `🔀 +dev-infra, agent-ops` — 89k-star open-source LLM-friendly web crawler turning dynamic pages into clean, citation-ready Markdown and structured JSON
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for self-hosted, open-source dynamic web crawling and high-signal Markdown/JSON extraction for RAG and agents.
  - 🚫 **Avoid fallback**: Do not feed raw multi-hundred-KB HTML full of scripts and nav clutter directly into LLM context windows.
  - 💻 **Quickstart**: `pip install -U crawl4ai && crawl4ai-setup`
  </details>
- 🕸️ **[Graphiti (Temporal Knowledge Graph)](https://github.com/getzep/graphiti)** `🏛️ Official · Zep` · `★ 33.6k` · `framework` · `🔀 +agent-ops, db-cloud` — Real-time temporal knowledge-graph engine for agents tracking evolving entities, relationships, and bi-temporal validity
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when enterprise facts change over time and agents must reason accurately over temporal state transitions.
  - 🚫 **Avoid fallback**: Do not rely on timeless vector chunks alone for evolving facts where stale and current states collide.
  - 💻 **Quickstart**: `pip install graphiti-core`
  </details>

#### 🌱 Community-Created Skills, Plugins & Engines

- 🔎 **[XERJ](https://github.com/xerj-org/xerj)** `🌱 Community · @xerj-org` · `★ 27.5k` · `mcp` · `🔀 +agent-ops` — Single-binary Rust hybrid BM25 + vector search engine and MCP server for code, docs, logs, JSONL/CSV, and PDFs
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when agents need fast local hybrid BM25 + vector retrieval across repos, logs, CSVs, and PDFs without heavy infra.
  - 🚫 **Avoid fallback**: Do not brute-force grep giant log/PDF trees into context or spin up heavy distributed clusters for local agent search.
  - 💻 **Quickstart**: `curl -fsSL https://xerj.org/get | sh -s -- --with-model`
  </details>
- 🧭 **[Trail-Code](https://github.com/trailhq/Trail-Code)** `🌱 Community · @trailhq` · `★ 11.8k` · `mcp` · `🔀 +agent-ops, dev-infra` — Shared persistent engineering memory MCP for every coding agent on a team (Claude Code, Cursor, Codex)
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when multiple developers and coding agents need a shared persistent memory of repo decisions and gotchas.
  - 🚫 **Avoid fallback**: Do not re-explain the same architectural conventions and past debugging pitfalls in every fresh agent session.
  - 💻 **Quickstart**: `git clone https://github.com/trailhq/Trail-Code  # shared coding-agent memory MCP`
  </details>
- 🗺️ **[aoci-code](https://github.com/aoci-spec/aoci-code)** `🌱 Community · @aoci-spec` · `★ 3.3k` · `mcp` · `🔀 +agent-ops, dev-infra` — Persistent, Git-versioned map of your entire codebase and database schema for coding agents via MCP
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use in large repos so coding agents read a compact Git-versioned architecture & DB schema map instead of brute-scanning.
  - 🚫 **Avoid fallback**: Do not make agents re-scan thousands of files every session just to reconstruct module and DB boundaries.
  - 💻 **Quickstart**: `git clone https://github.com/aoci-spec/aoci-code  # Git-versioned codebase & DB map MCP`
  </details>
- 🧠 **[agent-memory](https://github.com/tigerless-labs/agent-memory)** `🌱 Community · @tigerless-labs` · `★ 3.1k` · `mcp` · `🔀 +agent-ops` — Local long-term memory runtime & MCP for AI agents using plain Markdown as the auditable source of truth
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when you want human-readable, Git-auditable Markdown memory files backed by local ranked retrieval.
  - 🚫 **Avoid fallback**: Do not lock enduring agent memories inside opaque vector blobs that humans cannot inspect or correct.
  - 💻 **Quickstart**: `git clone https://github.com/tigerless-labs/agent-memory  # Markdown-first local memory MCP`
  </details>
- 🖥️ **[Navop](https://github.com/feigeCode/navop)** `🌱 Community · @feigeCode` · `★ 2.4k` · `cli` · `🔀 +dev-infra, agent-ops` — Native Rust + GPUI desktop workspace uniting databases, servers, and AI assistants without Electron overhead
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for a fast native Rust database & server workspace with integrated AI workflows and zero Electron bloat.
  - 🚫 **Avoid fallback**: Do not juggle multiple gigabyte-heavy Electron DB and terminal clients when a native workspace fits.
  - 💻 **Quickstart**: `git clone https://github.com/feigeCode/navop  # Rust + GPUI DB & server workspace`
  </details>
- 🧵 **[Weavon](https://github.com/weavon/weavon)** `🌱 Community · @weavon` · `★ 1.3k` · `cli` · `🔀 +dev-infra` — Drop-in Pandoc 3.14 replacement in safe Rust supporting 56 input and 83 output formats with Lua 5.4 and citations
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use as a faster, smaller safe-Rust drop-in replacement for Pandoc in high-throughput document pipelines.
  - 🚫 **Avoid fallback**: Do not bloat slim container images with heavyweight legacy converter stacks when a fast Rust binary works.
  - 💻 **Quickstart**: `git clone https://github.com/weavon/weavon  # safe Rust drop-in Pandoc replacement`
  </details>
- 📚 **[SkillCorpus](https://github.com/EverMind-AI/SkillCorpus)** `🌱 Community · @EverMind-AI` · `★ 719` · `workflow` · `🔀 +agent-ops` — Open-source infrastructure turning scattered SKILL.md files into curated, retrieval-ready corpora with evaluation tooling
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to index, retrieve, and benchmark large collections of SKILL.md files systematically.
  - 🚫 **Avoid fallback**: Do not stuff dozens of full SKILL.md files into the system prompt at once—retrieve and evaluate them.
  - 💻 **Quickstart**: `git clone https://github.com/EverMind-AI/SkillCorpus  # SKILL.md corpus & retrieval eval`
  </details>
- 📑 **[pdfctx](https://github.com/StanislavV01/pdfctx)** `🌱 Community · @StanislavV01` · `★ 687` · `mcp` · `🔀 +agent-ops` — Agent-native document retrieval MCP for PDF, Word, PowerPoint, and HTML with high FinanceBench accuracy
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when agents must query long financial PDFs, Word docs, or slide decks with high recall and low token cost.
  - 🚫 **Avoid fallback**: Do not paste 200-page PDF dumps directly into chat context where key tables get truncated.
  - 💻 **Quickstart**: `git clone https://github.com/StanislavV01/pdfctx  # document retrieval MCP`
  </details>
- 📈 **[CNEquity](https://github.com/rootSunc/CNEquity)** `🌱 Community · @rootSunc` · `★ 1.2k` · `mcp` · `🔀 +agent-ops` — Open-source local China A-share financial data lake (86 daily datasets for Python, SQL, and AI agent analysis)
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for reproducible China A-share quantitative research, backtesting, and financial data queries via SQL/Python/AI.
  - 🚫 **Avoid fallback**: Do not scrape rate-limited, unadjusted web quote endpoints ad-hoc for quantitative backtesting.
  - 💻 **Quickstart**: `pip install cnequity`
  </details>
- 📊 **[google-trends-for-agent](https://github.com/meka-im/google-trends-for-agent)** `🌱 Community · @meka-im` · `★ 682` · `mcp` · `🔀 +agent-ops` — MIT-licensed pytrends alternative for AI agents (CLI & MCP) with calibrated daily search volume anchors
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when agents need calibrated search-trend signals via CLI or MCP without flaky pytrends 429 failures.
  - 🚫 **Avoid fallback**: Do not rely on brittle legacy pytrends scrapers or guess market search interest.
  - 💻 **Quickstart**: `npx -y -p google-trends-for-agent gtfa snapshot Sora --geo US --json --pretty`
  </details>
- 📗 **[Excel MCP Server](https://github.com/haris-musa/excel-mcp-server)** `🌱 Community · @haris-musa` · `★ 4.4k` · `mcp-server` · `🔀 +office-biz` — MCP server enabling agents to create workbooks, write live formulas, pivot tables, and charts without Excel installed
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for office and finance workflows that modify existing .xlsx workbooks with formulas and pivot tables.
  - 🚫 **Avoid fallback**: Do not flatten multi-sheet formula-heavy Excel workbooks into CSV and lose live formulas.
  - 💻 **Quickstart**: `uvx excel-mcp-server stdio`
  </details>
- 📚 **[Zotero MCP](https://github.com/54yyyu/zotero-mcp)** `🌱 Community · @54yyyu` · `★ 6.5k` · `mcp-server` · `🔀 +research-pkm` — Top-starred Zotero MCP connecting AI agents to your curated research library, PDF annotations, and BibTeX metadata
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for dissertations, grants, and lit reviews grounded strictly in your personal Zotero library and highlights.
  - 🚫 **Avoid fallback**: Do not let LLMs hallucinate fake paper titles, authors, or DOIs instead of querying your real Zotero corpus.
  - 💻 **Quickstart**: `pip install zotero-mcp-server && zotero-mcp`
  </details>
- 📄 **[arXiv MCP Server](https://github.com/blazickjp/arxiv-mcp-server)** `🌱 Community · @blazickjp` · `★ 3.3k` · `mcp-server` · `🔀 +research-pkm` — Local arXiv MCP server reading original LaTeX paper sections (not mangled PDFs) with clean BibTeX export
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to inspect exact mathematical derivations from original arXiv LaTeX sources and export verified BibTeX.
  - 🚫 **Avoid fallback**: Do not mangle equations via naive PDF-to-text when original LaTeX sections are available on arXiv.
  - 💻 **Quickstart**: `uvx arxiv-mcp-server`
  </details>

### 🛠️ Browser Automation, Sandboxes & Dev Infra (`dev-infra` · 69 — 🏛️ Official 43 / 🌱 Community 26)

_Agent-ready headless browsers, isolated code-execution sandboxes, ultra-fast Rust code search/AST refactoring CLIs, modern runtimes, and performance profiling._

#### 🏛️ Official & Core Upstream

- 🤖 **[Codex + Agent Workflow](https://github.com/openai/codex)** `🏛️ Official · OpenAI` · `★ 138.8k` · `workflow` · `🔀 +agent-ops` — Multi-step repository-scale code generation, automated refactoring, sandboxed test verification, and MCP orchestration
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when a Coding Agent needs to plan, edit across files, run test suites, invoke MCP tools, and self-verify in a loop.
  - 🚫 **Avoid fallback**: Do not cram multi-file architecture changes into a single unverified one-shot prompt completion without tool feedback.
  - 💻 **Quickstart**: `codex exec --full-auto 'Run tests and fix failing modules'`
  </details>
- ▲ **[Next.js](https://github.com/vercel/next.js)** `🏛️ Official · Vercel` · `★ 144.1k` · `library` · `🔀 +web-av` — Build full-stack React web apps with SSR, Server Components, API routes, and edge caching
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when a web app requires SEO, server-side rendering, API endpoints, or full-stack React deployment.
  - 🚫 **Avoid fallback**: Do not ship a client-only SPA for SEO-critical sites or hand-roll custom Express+React SSR glue.
  - 💻 **Quickstart**: `npx create-next-app@latest`
  </details>
- ⬇️ **[yt-dlp](https://github.com/yt-dlp/yt-dlp)** `🏛️ Official · yt-dlp Maintainers` · `★ 216.1k` · `cli` · `🔀 +web-av` — Command-line audio, video, subtitle, and metadata extractor supporting 1,000+ media platforms
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to fetch public video/podcast streams, subtitles, and metadata as inputs for WhisperX or FFmpeg pipelines.
  - 🚫 **Avoid fallback**: Do not write brittle regex scrapers to parse HLS/DASH manifest URLs from video pages.
  - 💻 **Quickstart**: `yt-dlp -f 'bv*+ba/b' --write-auto-subs --sub-lang en,zh <URL>`
  </details>
- 🪄 **[ImageMagick](https://github.com/ImageMagick/ImageMagick)** `🏛️ Official · ImageMagick Studio` · `★ 18.1k` · `cli` · `🔀 +web-av` — Comprehensive CLI image processing suite supporting 200+ formats, batch resizing, compositing, and color profiles
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for scripted batch format conversion, sprite sheets, watermarking, or CMYK/TIFF/ICO processing.
  - 🚫 **Avoid fallback**: Do not launch headless browsers or heavy desktop image suites just for scripted batch resizing/conversion.
  - 💻 **Quickstart**: `magick input.png -resize 1200x -strip -quality 85 output.webp`
  </details>
- 🔪 **[Sharp (libvips)](https://github.com/lovell/sharp)** `🏛️ Official · Lovell Fuller / libvips` · `★ 32.9k` · `library` · `🔀 +web-av, design-creative` — High-speed Node.js image processing powered by libvips for WebP/AVIF resizing, cropping, and compositing
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use in Node.js/TypeScript backends or build pipelines for high-throughput thumbnailing and AVIF/WebP conversion.
  - 🚫 **Avoid fallback**: Do not use pure-JS pixel decoders or browser canvas polyfills for high-throughput Node.js image pipelines.
  - 💻 **Quickstart**: `npm install sharp`
  </details>
- 🤖 **[Godot Engine CLI](https://github.com/godotengine/godot)** `🏛️ Official · Godot Foundation` · `★ 122.3k` · `cli` · `🔀 +3d-game` — Open-source 2D/3D game engine with headless CLI builds and human/agent-readable text .tscn scenes
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for open-source 2D/3D games where agents directly edit text-based .tscn scenes and export via headless CLI.
  - 🚫 **Avoid fallback**: Do not pull multi-gigabyte proprietary engine toolchains for lightweight 2D/3D games or agent-authored prototypes.
  - 💻 **Quickstart**: `godot --headless --path . --export-release 'Web' build/index.html`
  </details>
- 📐 **[OpenSCAD](https://github.com/openscad/openscad)** `🏛️ Official · OpenSCAD Project` · `★ 10.9k` · `cli` · `🔀 +3d-game, hw-robotics` — Script-only declarative solid 3D CAD compiler for parametric STL/3MF/DXF parts via headless CLI
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when leveraging mature .scad libraries (e.g., BOSL2 threads/gears) or batch-compiling parametric STL variants.
  - 🚫 **Avoid fallback**: Do not approximate millimeter-accurate threads or parametric enclosures by manually nudging polygon meshes.
  - 💻 **Quickstart**: `openscad -o part.stl -D 'width=40' model.scad`
  </details>
- 🧠 **[Claude Code](https://github.com/anthropics/claude-code)** `🏛️ Official · Anthropic` · `★ 159.5k` · `workflow` · `🔀 +agent-ops` — Anthropic's official terminal coding agent with native SKILL.md, MCP, sub-agent delegation, and test-loop verification
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for terminal-native repo refactoring, hook-governed workflows, MCP integration, and skill-driven delivery.
  - 🚫 **Avoid fallback**: Do not copy-paste dozens of code snippets back and forth in a web chat for multi-file repository refactors.
  - 💻 **Quickstart**: `npm install -g @anthropic-ai/claude-code && claude`
  </details>
- ⏳ **[Temporal](https://github.com/temporalio/temporal)** `🏛️ Official · Temporal Technologies` · `★ 25.1k` · `infra` · `🔀 +agent-ops` — Durable execution platform ensuring multi-hour/multi-day agent and microservice workflows survive crashes and retries
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when agent workflows span hours/days or touch critical external side effects requiring crash-proof replay.
  - 🚫 **Avoid fallback**: Do not coordinate crash-sensitive multi-day workflows with ad-hoc cron jobs and manual DB status flags.
  - 💻 **Quickstart**: `temporal server start-dev`
  </details>
- 🦙 **[Ollama](https://github.com/ollama/ollama)** `🏛️ Official · Ollama` · `★ 190.4k` · `cli` · `🔀 +agent-ops` — One-command local runner for open-weight LLMs and embeddings with tool calling and OpenAI-compatible APIs
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for zero-config local LLM/embedding development, offline agent testing, and private workstation inference.
  - 🚫 **Avoid fallback**: Do not manually compile CUDA inference stacks just to run local open models during development.
  - 💻 **Quickstart**: `ollama run qwen2.5-coder:14b`
  </details>
- ⚙️ **[llama.cpp](https://github.com/ggml-org/llama.cpp)** `🏛️ Official · ggml-org` · `★ 139.5k` · `cli` · `🔀 +agent-ops` — Zero-dependency C/C++ LLM inference engine supporting GGUF quantization across Metal, CUDA, Vulkan, and CPU
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for maximum quantization efficiency and zero-Python native LLM deployment on Metal, Vulkan, CUDA, or CPU.
  - 🚫 **Avoid fallback**: Do not bundle full Python + PyTorch stacks onto memory-constrained edge devices or native desktop apps.
  - 💻 **Quickstart**: `llama-server -hf Qwen/Qwen2.5-Coder-7B-Instruct-GGUF --port 8080`
  </details>
- 🔄 **[Pandoc](https://github.com/jgm/pandoc)** `🏛️ Official · John MacFarlane` · `★ 47.3k` · `cli` · `🔀 +data-docs, research-pkm, office-biz` — Universal document converter translating seamlessly across Markdown, DOCX, LaTeX, EPUB, HTML, and CSL citations
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for multi-format document pipelines requiring TOC, footnotes, and BibTeX/CSL citation processing.
  - 🚫 **Avoid fallback**: Do not write regex scripts to convert Markdown into LaTeX or DOCX—nested lists and escaping will break.
  - 💻 **Quickstart**: `pandoc report.md -o report.docx --toc --citeproc`
  </details>
- 🎭 **[Playwright](https://github.com/microsoft/playwright)** `🏛️ Official · Microsoft` · `★ 102.7k` · `cli` · `🔀 +web-av, sec-qa` — Cross-browser automation and E2E testing framework with auto-waiting, network interception, and trace viewer
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for reliable browser E2E testing, rendered UI screenshot verification, authenticated flows, and network mocking.
  - 🚫 **Avoid fallback**: Do not write flaky sleep-riddled Selenium scripts or curl-scrape JS-hydrated SPAs.
  - 💻 **Quickstart**: `npx playwright install chromium && npx playwright test`
  </details>
- 🔥 **[Firecrawl](https://github.com/firecrawl/firecrawl)** `🏛️ Official · Firecrawl (Mendable)` · `★ 221.2k` · `mcp` · `🔀 +data-docs, agent-ops, growth-life` — Web crawling and scraping engine turning JS-rendered sites into clean LLM-ready Markdown and structured JSON
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to crawl docs sites or dynamic web pages into clean, low-noise Markdown or structured JSON for agents.
  - 🚫 **Avoid fallback**: Do not feed raw HTML full of navbars, scripts, and boilerplate straight into an LLM context window.
  - 💻 **Quickstart**: `npx -y firecrawl-mcp  # or self-host via docker compose`
  </details>
- 📦 **[E2B Code Interpreter Sandbox](https://github.com/e2b-dev/e2b)** `🏛️ Official · E2B` · `★ 15.3k` · `infra` · `🔀 +agent-ops` — Firecracker MicroVM cloud sandboxes for fast, isolated execution of untrusted AI-generated code and shell commands
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use in multi-tenant apps or autonomous agents to safely execute untrusted LLM-generated code and packages.
  - 🚫 **Avoid fallback**: Do not run arbitrary LLM-generated code via host exec() or unisolated subprocess calls.
  - 💻 **Quickstart**: `pip install e2b-code-interpreter`
  </details>
- ⚡ **[uv](https://github.com/astral-sh/uv)** `🏛️ Official · Astral` · `★ 93.3k` · `cli` · `🔀 +agent-ops` — Ultra-fast Rust Python package, virtualenv, and interpreter manager (10–100x faster than pip/poetry)
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for instant virtualenvs, deterministic lockfiles, and one-shot script execution (uv run --with).
  - 🚫 **Avoid fallback**: Do not pollute system Python or wait minutes on slow pip dependency backtracking inside agent loops.
  - 💻 **Quickstart**: `uv init && uv add fastapi && uv run python app.py`
  </details>
- 🧹 **[Ruff](https://github.com/astral-sh/ruff)** `🏛️ Official · Astral` · `★ 52.0k` · `cli` — Blazing-fast Rust Python linter and formatter replacing Flake8, Black, isort, and pyupgrade in one binary
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use after every Python edit for millisecond lint checks, auto-fixes, import sorting, and formatting.
  - 🚫 **Avoid fallback**: Do not skip static checks or chain half a dozen slow legacy Python linters in agent verification loops.
  - 💻 **Quickstart**: `ruff check --fix . && ruff format .`
  </details>
- 🥟 **[Bun](https://github.com/oven-sh/bun)** `🏛️ Official · Oven` · `★ 97.3k` · `cli` · `🔀 +web-av` — All-in-one fast JS/TS runtime, package manager, bundler, and test runner executing .ts/.tsx natively
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for rapid dependency installs, zero-config TypeScript script execution, and fast built-in test runs.
  - 🚫 **Avoid fallback**: Do not configure heavyweight ts-node + webpack + jest toolchains just to run lightweight TS scripts.
  - 💻 **Quickstart**: `bun install && bun test && bun run index.ts`
  </details>
- 🌿 **[Biome](https://github.com/biomejs/biome)** `🏛️ Official · Biome` · `★ 26.4k` · `cli` · `🔀 +web-av` — Fast Rust all-in-one formatter and linter for JS/TS/JSX/JSON/CSS replacing ESLint + Prettier without config fights
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use in JS/TS repos for instant unified linting and formatting without ESLint/Prettier plugin conflicts.
  - 🚫 **Avoid fallback**: Do not waste agent iterations resolving conflicting ESLint and Prettier formatting rules.
  - 💻 **Quickstart**: `npx @biomejs/biome check --write .`
  </details>
- ⚡ **[ripgrep (rg)](https://github.com/BurntSushi/ripgrep)** `🏛️ Official · Andrew Gallant (BurntSushi)` · `★ 71.1k` · `cli` · `🔀 +data-docs` — Ultra-fast recursive regex code search CLI respecting .gitignore and skipping binaries automatically
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use as the default fast code-search CLI in large repos while automatically ignoring node_modules and .git.
  - 🚫 **Avoid fallback**: Do not run unfiltered grep -rn across repos where node_modules and build artifacts flood agent output.
  - 💻 **Quickstart**: `rg -n --glob '*.ts' 'createRouter' src/`
  </details>
- 🌳 **[ast-grep (sg)](https://github.com/ast-grep/ast-grep)** `🏛️ Official · ast-grep` · `★ 17.1k` · `cli` · `🔀 +agent-ops` — Tree-sitter AST-based structural code search and codemod CLI for safe multi-file refactoring across languages
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for safe multi-file API migrations, structural linting, and syntax-aware codemods across repositories.
  - 🚫 **Avoid fallback**: Do not use brittle sed/regex replacements for code refactoring—they corrupt comments, strings, and multiline calls.
  - 💻 **Quickstart**: `ast-grep -p 'console.log($$$ARGS)' -r 'logger.debug($$$ARGS)' -l ts`
  </details>
- 📂 **[fd](https://github.com/sharkdp/fd)** `🏛️ Official · David Peter (sharkdp)` · `★ 45.4k` · `cli` — Fast, user-friendly Rust alternative to find that respects .gitignore and skips hidden directories by default
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to rapidly discover project files by extension or pattern without traversing ignored build directories.
  - 🚫 **Avoid fallback**: Do not run unfiltered legacy find . commands that traverse .git and node_modules.
  - 💻 **Quickstart**: `fd -e tsx -e ts src/`
  </details>
- 🔧 **[jq](https://github.com/jqlang/jq)** `🏛️ Official · jqlang` · `★ 36.6k` · `cli` · `🔀 +data-docs` — Lightweight CLI JSON processor for slicing, filtering, and reshaping API payloads in shell pipelines
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to extract exact fields from bulky API JSON responses or logs before reading them into agent context.
  - 🚫 **Avoid fallback**: Do not parse nested JSON with sed/awk regexes or dump huge unfiltered JSON payloads into agent context.
  - 💻 **Quickstart**: `jq '.items[] | {name: .full_name, stars: .stargazers_count}' resp.json`
  </details>
- ⏱️ **[hyperfine](https://github.com/sharkdp/hyperfine)** `🏛️ Official · David Peter (sharkdp)` · `★ 29.5k` · `cli` — Statistical CLI benchmarking tool with automatic warmup, outlier detection, and A/B speedup comparisons
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to objectively measure before/after speedups with warmup runs and statistical confidence intervals.
  - 🚫 **Avoid fallback**: Do not claim performance wins based on a single noisy wall-clock time measurement.
  - 💻 **Quickstart**: `hyperfine --warmup 3 'python old.py' 'python new.py'`
  </details>
- 🐙 **[GitHub CLI (gh)](https://github.com/cli/cli)** `🏛️ Official · GitHub` · `★ 47.6k` · `cli` · `🔀 +agent-ops` — Official GitHub CLI for managing repos, PRs, issues, Actions runs, Releases, and authenticated API calls
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when agents create PRs, inspect failing Actions logs, cut releases, or query the GitHub API cleanly.
  - 🚫 **Avoid fallback**: Do not hand-roll raw curl scripts with hardcoded tokens for routine GitHub PR, issue, or CI operations.
  - 💻 **Quickstart**: `gh pr create --fill && gh run watch`
  </details>
- 📚 **[Context7 MCP](https://github.com/upstash/context7)** `🏛️ Official · Upstash` · `★ 66.5k` · `mcp-server` · `🔀 +office-biz, agent-ops` — MCP server injecting up-to-date, version-specific library and framework documentation directly into coding agents
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use whenever coding agents hallucinate outdated library APIs and need live version-matched docs.
  - 🚫 **Avoid fallback**: Do not rely on stale LLM training weights or noisy web blogs for fast-moving SDK APIs.
  - 💻 **Quickstart**: `npx -y @upstash/context7-mcp`
  </details>
- 🐙 **[GitHub Official MCP](https://github.com/github/github-mcp-server)** `🏛️ Official · GitHub` · `★ 35.3k` · `mcp-server` · `🔀 +office-biz, agent-ops` — GitHub's official MCP server for Issues, PRs, Actions CI logs, code scanning alerts, and repo search
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to let agents triage issues, review PRs, inspect failing Actions runs, and query repo security alerts.
  - 🚫 **Avoid fallback**: Do not scrape GitHub web pages or hand-craft paginated curl calls for PR/Issue workflows.
  - 💻 **Quickstart**: `docker run -i --rm -e GITHUB_PERSONAL_ACCESS_TOKEN ghcr.io/github/github-mcp-server`
  </details>
- 🚨 **[Sentry Agent Toolkit & MCP](https://github.com/getsentry/toolkit)** `🏛️ Official · Sentry` · `★ 1.0k` · `mcp-server` · `🔀 +office-biz, agent-ops` — Official Sentry agentic toolkit and MCP for live production stack traces, issues, and automated root-cause triage
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to let agents pull production stack traces, breadcrumbs, and releases directly for root-cause fixes.
  - 🚫 **Avoid fallback**: Do not paste truncated error screenshots when the agent can inspect full Sentry traces directly.
  - 💻 **Quickstart**: `npx @sentry/mcp-server@latest`
  </details>
- 🚀 **[NautilusTrader](https://github.com/nautechsystems/nautilus_trader)** `🏛️ Official · Nautech Systems` · `★ 32.4k` · `engine` · `🔀 +quant-science` — Production-grade Rust-native deterministic event-driven algorithmic trading and backtesting engine
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for tick-accurate, look-ahead-free event-driven backtesting that runs identically in live trading.
  - 🚫 **Avoid fallback**: Do not validate tick-level or orderbook strategies with naive Pandas loops that ignore slippage and latency.
  - 💻 **Quickstart**: `pip install -U nautilus_trader`
  </details>
- 🦀 **[Tauri](https://github.com/tauri-apps/tauri)** `🏛️ Official · Tauri` · `★ 113.7k` · `framework` · `🔀 +mobile-desktop` — Lightweight, security-first Rust + native WebView framework for tiny (<10MB) desktop and mobile apps
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to ship fast, tiny (<10MB) desktop apps combining web frontends with Rust system capabilities.
  - 🚫 **Avoid fallback**: Do not ship a 200MB+ bloated runtime for a lightweight utility app when Tauri produces a sub-10MB binary.
  - 💻 **Quickstart**: `npm create tauri-app@latest`
  </details>
- 🐳 **[Docker MCP Gateway](https://github.com/docker/mcp-gateway)** `🏛️ Official · Docker` · `★ 1.7k` · `mcp-server` · `🔀 +db-cloud, agent-ops` — Official Docker CLI plugin & MCP Gateway running MCP servers inside isolated containers with centralized secrets
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to run multiple third-party MCP servers inside isolated Docker containers with centralized secret management.
  - 🚫 **Avoid fallback**: Do not run untrusted MCP servers directly on your host with plaintext production secrets.
  - 💻 **Quickstart**: `docker mcp gateway run`
  </details>
- 🏗️ **[Terraform Official MCP](https://github.com/hashicorp/terraform-mcp-server)** `🏛️ Official · HashiCorp` · `★ 1.6k` · `mcp-server` · `🔀 +db-cloud` — Official HashiCorp Terraform MCP server querying live Registry provider docs, modules, and HCP workspaces
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when writing Terraform HCL so agents pull exact up-to-date provider arguments and official modules.
  - 🚫 **Avoid fallback**: Do not hallucinate deprecated Terraform provider arguments from stale LLM training data.
  - 💻 **Quickstart**: `docker run -i --rm hashicorp/terraform-mcp-server`
  </details>
- 🛡️ **[Trivy](https://github.com/aquasecurity/trivy)** `🏛️ Official · Aqua Security` · `★ 40.6k` · `cli` · `🔀 +sec-qa, db-cloud` — All-in-one security scanner for container images, dependency CVEs, IaC misconfigurations, secrets, and SBOMs
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use in CI/CD or before release to scan containers, lockfiles, Terraform/K8s IaC, and generate SBOMs.
  - 🚫 **Avoid fallback**: Do not manually audit hundreds of transitive dependencies for CVEs when Trivy scans them in seconds.
  - 💻 **Quickstart**: `trivy fs --severity HIGH,CRITICAL .`
  </details>
- ☢️ **[Nuclei](https://github.com/projectdiscovery/nuclei)** `🏛️ Official · ProjectDiscovery` · `★ 33.8k` · `cli` · `🔀 +sec-qa` — Fast, template-driven vulnerability and misconfiguration scanner backed by thousands of community YAML templates
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use on authorized staging/production targets to verify security headers, misconfigurations, and CVE fixes.
  - 🚫 **Avoid fallback**: Do not hand-code ad-hoc curl probes for standard misconfigurations (and only scan authorized targets).
  - 💻 **Quickstart**: `nuclei -u https://staging.example.com -severity medium,high,critical`
  </details>
- ⚡ **[Grafana k6](https://github.com/grafana/k6)** `🏛️ Official · Grafana Labs` · `★ 32.6k` · `cli` · `🔀 +sec-qa, db-cloud` — Developer-friendly load and stress testing tool scripted in JavaScript and powered by a high-concurrency Go engine
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to benchmark API QPS/P99 latency under load and enforce performance thresholds in CI.
  - 🚫 **Avoid fallback**: Do not use clunky XML test plans or single-threaded Python loops to simulate real high-concurrency load.
  - 💻 **Quickstart**: `k6 run --vus 50 --duration 30s script.js`
  </details>
- 🔑 **[Gitleaks](https://github.com/gitleaks/gitleaks)** `🏛️ Official · Gitleaks` · `★ 31.9k` · `cli` · `🔀 +sec-qa` — Fast secret scanner for detecting hardcoded API keys, tokens, and credentials in Git repos and pre-commit hooks
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use as a pre-commit hook and CI gate to block accidental commits of API keys, tokens, or private keys.
  - 🚫 **Avoid fallback**: Do not rely on eyeball code review or naive grep patterns to prevent credential leaks in Git history.
  - 💻 **Quickstart**: `gitleaks detect --source . --verbose`
  </details>
- 🦗 **[Locust](https://github.com/locustio/locust)** `🏛️ Official · Locust` · `★ 28.4k` · `framework` · `🔀 +sec-qa` — Scalable open-source load testing framework defining realistic stateful user journeys in plain Python
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when load tests require complex stateful user journeys, Python libraries, or distributed worker scaling.
  - 🚫 **Avoid fallback**: Do not benchmark only a static GET health endpoint when real traffic follows stateful multi-step flows.
  - 💻 **Quickstart**: `pip install locust && locust -f locustfile.py`
  </details>
- 🔍 **[Semgrep](https://github.com/semgrep/semgrep)** `🏛️ Official · Semgrep` · `★ 18.4k` · `cli` · `🔀 +sec-qa` — Fast, semantic static analysis (SAST) engine supporting 30+ languages for security bugs and custom rules
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to catch SQLi, XSS, SSRF, auth bypasses, and unsafe patterns in human or AI-generated code.
  - 🚫 **Avoid fallback**: Do not use regex scripts for security code auditing when semantic AST/taint analysis catches real bugs.
  - 💻 **Quickstart**: `pip install semgrep && semgrep --config auto`
  </details>
- 👽 **[PlatformIO Core](https://github.com/platformio/platformio-core)** `🏛️ Official · PlatformIO` · `★ 9.7k` · `cli` · `🔀 +hw-robotics` — Cross-platform embedded build system, library manager, and unit-testing CLI supporting 1,000+ MCU boards
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use so coding agents can reproducibly compile, unit-test, and flash embedded firmware via pure CLI.
  - 🚫 **Avoid fallback**: Do not rely on click-only legacy embedded IDEs with unpinned global libraries when PlatformIO is CLI-native.
  - 💻 **Quickstart**: `pip install platformio && pio run -t upload`
  </details>
- 🕸️ **[Crawl4AI](https://github.com/unclecode/crawl4ai)** `🏛️ Official · Crawl4AI` · `★ 89.1k` · `framework` · `🔀 +data-docs, agent-ops` — 89k-star open-source LLM-friendly web crawler turning dynamic pages into clean, citation-ready Markdown and structured JSON
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for self-hosted, open-source dynamic web crawling and high-signal Markdown/JSON extraction for RAG and agents.
  - 🚫 **Avoid fallback**: Do not feed raw multi-hundred-KB HTML full of scripts and nav clutter directly into LLM context windows.
  - 💻 **Quickstart**: `pip install -U crawl4ai && crawl4ai-setup`
  </details>
- 🧭 **[Browser Use](https://github.com/browser-use/browser-use)** `🏛️ Official · Browser Use` · `★ 123.7k` · `framework` · `🔀 +agent-ops` — 123k-star autonomous web-agent framework combining indexed DOM trees and vision to execute complex multi-step browser tasks
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to automate multi-step workflows across legacy web portals or dynamic sites that offer no REST/MCP API.
  - 🚫 **Avoid fallback**: Do not drive a full browser agent against apps that already expose fast, deterministic official APIs or MCPs.
  - 💻 **Quickstart**: `pip install browser-use`
  </details>
- 🚀 **[FastMCP](https://github.com/PrefectHQ/fastmcp)** `🏛️ Official · Prefect` · `★ 29.0k` · `framework` · `🔀 +agent-ops` — 29k-star Pythonic framework for building MCP servers/clients and converting existing FastAPI or OpenAPI specs into MCP tools
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to build clean Python MCP servers or wrap existing FastAPI/OpenAPI endpoints into MCP tools in minutes.
  - 🚫 **Avoid fallback**: Do not hand-implement raw JSON-RPC framing and schema boilerplate when FastMCP decorators handle it natively.
  - 💻 **Quickstart**: `pip install fastmcp`
  </details>
- 🤗 **[smolagents (CodeAgent)](https://github.com/huggingface/smolagents)** `🏛️ Official · Hugging Face` · `★ 30.9k` · `library` · `🔀 +agent-ops` — Hugging Face's ~1,000-LoC minimalist library where CodeAgents express multi-step actions directly as sandboxed Python code
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when multi-step loops and data transformations run faster and cheaper as a single sandboxed CodeAgent Python block.
  - 🚫 **Avoid fallback**: Do not force 20 serial JSON tool-call round-trips for a loop that a sandboxed CodeAgent solves in one step.
  - 💻 **Quickstart**: `pip install smolagents`
  </details>

#### 🌱 Community-Created Skills, Plugins & Engines

- 🌐 **[Moli](https://github.com/lexmount/moli)** `🌱 Community · @lexmount` · `★ 25.2k` · `cli` · `🔀 +agent-ops` — Lightweight, high-speed, high-compatibility headless browser built in Rust specifically for AI agents
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when AI agents need fast, low-memory headless web browsing without heavyweight Chromium overhead.
  - 🚫 **Avoid fallback**: Do not spin up dozens of memory-hungry desktop Chromium instances for lightweight agent web browsing.
  - 💻 **Quickstart**: `git clone https://github.com/lexmount/moli  # Rust headless browser for AI agents`
  </details>
- 🧭 **[Trail-Code](https://github.com/trailhq/Trail-Code)** `🌱 Community · @trailhq` · `★ 11.8k` · `mcp` · `🔀 +agent-ops, data-docs` — Shared persistent engineering memory MCP for every coding agent on a team (Claude Code, Cursor, Codex)
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when multiple developers and coding agents need a shared persistent memory of repo decisions and gotchas.
  - 🚫 **Avoid fallback**: Do not re-explain the same architectural conventions and past debugging pitfalls in every fresh agent session.
  - 💻 **Quickstart**: `git clone https://github.com/trailhq/Trail-Code  # shared coding-agent memory MCP`
  </details>
- 🛡️ **[BLA (Blue Defense MCP)](https://github.com/qybaihe/bla)** `🌱 Community · @qybaihe` · `★ 8.9k` · `mcp` · `🔀 +agent-ops` — Open-source Blue Defense MCP server & CLI hardening JS/TS, Electron ASAR, WASM, Python, and native binaries
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to harden JS/TS, Electron, WASM, or native release artifacts against reverse engineering and adversarial LLMs.
  - 🚫 **Avoid fallback**: Do not ship unprotected plaintext Electron ASAR bundles or client secrets without hardening checks.
  - 💻 **Quickstart**: `git clone https://github.com/qybaihe/bla  # Blue Defense MCP & CLI`
  </details>
- 🏎️ **[fast-anything](https://github.com/EL4CTEO/fast-anything)** `🌱 Community · @EL4CTEO` · `★ 7.7k` · `mcp` · `🔀 +agent-ops` — Automated profiler & optimizer MCP: profiles any slow command, tests fixes in a private copy, and proves time saved
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when a build, test, or script feels slow and you want an agent to profile hotspots and prove measured speedups.
  - 🚫 **Avoid fallback**: Do not blindly optimize guessed bottlenecks without profiling data and measured before/after benchmarks.
  - 💻 **Quickstart**: `git clone https://github.com/EL4CTEO/fast-anything  # profile & prove speedups via MCP`
  </details>
- 🗺️ **[aoci-code](https://github.com/aoci-spec/aoci-code)** `🌱 Community · @aoci-spec` · `★ 3.3k` · `mcp` · `🔀 +agent-ops, data-docs` — Persistent, Git-versioned map of your entire codebase and database schema for coding agents via MCP
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use in large repos so coding agents read a compact Git-versioned architecture & DB schema map instead of brute-scanning.
  - 🚫 **Avoid fallback**: Do not make agents re-scan thousands of files every session just to reconstruct module and DB boundaries.
  - 💻 **Quickstart**: `git clone https://github.com/aoci-spec/aoci-code  # Git-versioned codebase & DB map MCP`
  </details>
- 🔬 **[zword](https://github.com/sai2fast/zword)** `🌱 Community · @sai2fast` · `★ 3.2k` · `cli` · `🔀 +agent-ops` — Rust reverse-engineering engine built for AI agents — decompiles binaries in seconds grounded in raw bytes
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for agent-assisted binary reverse engineering where every finding is grounded in original bytes.
  - 🚫 **Avoid fallback**: Do not feed raw hexdumps or truncated objdump snippets to an LLM for binary analysis.
  - 💻 **Quickstart**: `git clone https://github.com/sai2fast/zword  # Rust binary reverse-engineering engine`
  </details>
- 🪟 **[fastsh](https://github.com/QwinkleTee/fastsh)** `🌱 Community · @QwinkleTee` · `★ 2.5k` · `mcp` · `🔀 +agent-ops` — Standalone Rust .exe providing fast native Windows 10/11 command execution, web distillation, and MCP server
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use on Windows 10/11 to avoid PowerShell encoding/hang quirks and expose fast native shell + web distillation via MCP.
  - 🚫 **Avoid fallback**: Do not chain fragile nested cmd.exe / PowerShell escaping workarounds on Windows.
  - 💻 **Quickstart**: `git clone https://github.com/QwinkleTee/fastsh  # standalone Rust Windows runner & MCP`
  </details>
- 🖥️ **[Navop](https://github.com/feigeCode/navop)** `🌱 Community · @feigeCode` · `★ 2.4k` · `cli` · `🔀 +data-docs, agent-ops` — Native Rust + GPUI desktop workspace uniting databases, servers, and AI assistants without Electron overhead
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for a fast native Rust database & server workspace with integrated AI workflows and zero Electron bloat.
  - 🚫 **Avoid fallback**: Do not juggle multiple gigabyte-heavy Electron DB and terminal clients when a native workspace fits.
  - 💻 **Quickstart**: `git clone https://github.com/feigeCode/navop  # Rust + GPUI DB & server workspace`
  </details>
- 🦉 **[Gufo](https://github.com/gufo-org/gufo)** `🌱 Community · @gufo-org` · `★ 1.6k` · `model` · `🔀 +web-av, agent-ops` — Open-source all-in-one AI inference engine for AMD Strix Halo unifying text, embeddings, speech, image, and video
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use on AMD Strix Halo unified-memory workstations to serve text, speech, image, and video models locally.
  - 🚫 **Avoid fallback**: Do not force CUDA-only inference scripts onto AMD Strix Halo hardware when native engines exist.
  - 💻 **Quickstart**: `git clone https://github.com/gufo-org/gufo  # AMD Strix Halo multimodal AI engine`
  </details>
- 🧵 **[Weavon](https://github.com/weavon/weavon)** `🌱 Community · @weavon` · `★ 1.3k` · `cli` · `🔀 +data-docs` — Drop-in Pandoc 3.14 replacement in safe Rust supporting 56 input and 83 output formats with Lua 5.4 and citations
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use as a faster, smaller safe-Rust drop-in replacement for Pandoc in high-throughput document pipelines.
  - 🚫 **Avoid fallback**: Do not bloat slim container images with heavyweight legacy converter stacks when a fast Rust binary works.
  - 💻 **Quickstart**: `git clone https://github.com/weavon/weavon  # safe Rust drop-in Pandoc replacement`
  </details>
- 🔒 **[safe-anything](https://github.com/erkamyaman/safe-anything)** `🌱 Community · @erkamyaman` · `★ 1.2k` · `mcp` · `🔀 +agent-ops` — Security reviewer MCP for both application code and AI agent configs/skills to catch vulnerabilities before shipping
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use before merging agent-authored code or installing third-party community skills/MCPs to audit security holes.
  - 🚫 **Avoid fallback**: Do not grant unvetted third-party MCP servers or generated code unrestricted host/network access.
  - 💻 **Quickstart**: `git clone https://github.com/erkamyaman/safe-anything  # security reviewer MCP`
  </details>
- 🛡️ **[Strands Box](https://github.com/strands-agents/box)** `🌱 Community · @strands-agents` · `★ 864` · `mcp` · `🔀 +agent-ops` — Lightweight AI agent sandbox restricting command execution, filesystem read/write scopes, and outbound network access
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to confine local or CI agents to explicit filesystem paths, allowed binaries, and network allowlists.
  - 🚫 **Avoid fallback**: Do not run autonomous agents with unrestricted host filesystem and network access.
  - 💻 **Quickstart**: `git clone https://github.com/strands-agents/box  # policy-restricted agent sandbox`
  </details>
- 📱 **[agent-sim](https://github.com/Developing-Gamer/agent-sim)** `🌱 Community · @Developing-Gamer` · `★ 734` · `mcp` · `🔀 +agent-ops` — Run macOS & iOS simulators for AI agents directly on headless Linux VMs without requiring GPU hardware
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when cloud Linux agents need to drive and test iOS/macOS app UIs without dedicated Mac hardware.
  - 🚫 **Avoid fallback**: Do not guess iOS/macOS UI layout and runtime behavior purely from static Swift code without simulator execution.
  - 💻 **Quickstart**: `git clone https://github.com/Developing-Gamer/agent-sim  # macOS/iOS simulators on Linux`
  </details>
- 🔧 **[Ratchet](https://github.com/itsthecsguy/ratchet)** `🌱 Community · @itsthecsguy` · `★ 583` · `cli` · `🔀 +agent-ops` — Rust typechecker/linter turning CLAUDE.md, AGENTS.md, and SKILL.md guardrails into deterministic checks
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use in CI to deterministically lint and enforce CLAUDE.md, AGENTS.md, and SKILL.md guardrails.
  - 🚫 **Avoid fallback**: Do not let AGENTS.md and SKILL.md guardrails drift into stale or contradictory prose without linting.
  - 💻 **Quickstart**: `git clone https://github.com/itsthecsguy/ratchet  # typecheck AGENTS.md & SKILL.md`
  </details>
- 🧊 **[Kern](https://github.com/getkern/kern)** `🌱 Community · @getkern` · `★ 502` · `infra` · `🔀 +agent-ops` — Rootless, daemonless runtime for containers, AI agent sandboxes, and isolated browsers
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to launch isolated agent sandboxes and browsers cleanly in rootless, daemonless Linux environments.
  - 🚫 **Avoid fallback**: Do not grant privileged root Docker daemon access to untrusted agent workloads when rootless sandboxes exist.
  - 💻 **Quickstart**: `git clone https://github.com/getkern/kern  # rootless daemonless agent sandbox runtime`
  </details>
- 🛡️ **[BetterWright](https://github.com/BetterWright/betterwright)** `🌱 Community · @BetterWright` · `★ 360` · `workflow` · `🔀 +agent-ops` — Persistent, policy-guarded Playwright browser for AI agents with network allowlists and encrypted state
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when agents need persistent Playwright browser sessions guarded by strict network egress policies.
  - 🚫 **Avoid fallback**: Do not let agents drive authenticated browser profiles without network egress guardrails.
  - 💻 **Quickstart**: `git clone https://github.com/BetterWright/betterwright  # policy-guarded Playwright for agents`
  </details>
- 👁️ **[OpenLive](https://github.com/katipally/openlive)** `🌱 Community · @katipally` · `★ 447` · `cli` · `🔀 +web-av, agent-ops` — Open-source on-device voice + vision layer attachable to any LLM or coding agent
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to add a local on-device voice and vision interaction layer on top of any coding agent or model.
  - 🚫 **Avoid fallback**: Do not manually screenshot and paste UI frames repeatedly when a live voice+vision layer fits.
  - 💻 **Quickstart**: `git clone https://github.com/katipally/openlive.git`
  </details>
- 🖥️ **[agent-desktop-fleet](https://github.com/CodeGeek04/agent-desktop-fleet)** `🌱 Community · @CodeGeek04` · `★ 277` · `mcp` · `🔀 +agent-ops` — Run multiple lightweight sandboxed Linux microVM desktops locally for GUI/computer-use AI agents via MCP
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when running concurrent computer-use GUI agents that each need an isolated lightweight Linux microVM desktop.
  - 🚫 **Avoid fallback**: Do not let GUI automation agents fight over your host mouse cursor or pollute your personal desktop.
  - 💻 **Quickstart**: `curl -fsSL https://raw.githubusercontent.com/CodeGeek04/agent-desktop-fleet/main/install.sh | sh`
  </details>
- 🛡️ **[game-release-guard](https://github.com/huangzhuzhu75-bit/game-release-guard)** `🌱 Community · @huangzhuzhu75-bit` · `★ 182` · `mcp` · `🔀 +3d-game, agent-ops` — Release hardening MCP for Unity, Godot, Unreal, Cocos & GameMaker: strip symbols, obfuscate, and audit builds
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use before shipping Unity, Godot, or Unreal builds to strip debug symbols, obfuscate, and audit release artifacts.
  - 🚫 **Avoid fallback**: Do not ship game builds containing unstripped debug symbols, plaintext dev keys, or unaudited binaries.
  - 💻 **Quickstart**: `git clone https://github.com/huangzhuzhu75-bit/game-release-guard.git`
  </details>
- ☸️ **[Kubernetes MCP Server](https://github.com/Flux159/mcp-server-kubernetes)** `🌱 Community · @Flux159` · `★ 1.6k` · `mcp-server` · `🔀 +db-cloud` — MCP server for Kubernetes cluster diagnostics, pod logs, events, resource inspection, and Helm operations
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to diagnose CrashLoopBackOff, OOMKilled pods, events, and Helm releases via structured K8s tools.
  - 🚫 **Avoid fallback**: Do not run blind destructive kubectl commands before inspecting pod events, logs, and rollout state.
  - 💻 **Quickstart**: `npx -y mcp-server-kubernetes`
  </details>
- 🔥 **[Matt Pocock Engineering Skills (Grill Me / Handoff)](https://github.com/mattpocock/skills)** `🌱 Community · Matt Pocock` · `★ 349.9k` · `skill` · `🔀 +agent-ops` — 349k-star engineering skill pack featuring `grill-me` (pre-code design interview), `handoff` (clean session transfer), and TDD
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use before non-trivial features so the coding agent interviews you on edge cases (`grill-me`) and hands off sessions cleanly.
  - 🚫 **Avoid fallback**: Do not let coding agents guess ambiguous requirements silently and dump thousands of unreviewed lines.
  - 💻 **Quickstart**: `npx skills@latest add mattpocock/skills`
  </details>
- 🦸 **[Superpowers Workflow Skills](https://github.com/obra/superpowers)** `🌱 Community · Jesse Vincent (@obra)` · `★ 339.3k` · `skill` · `🔀 +agent-ops` — 339k-star plan-first development methodology chaining design specs, git worktrees, subagent-per-task TDD, and review
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for multi-hour, multi-file engineering builds requiring disciplined subagent decomposition, worktrees, and TDD.
  - 🚫 **Avoid fallback**: Do not run sprawling multi-module builds in a single monolithic context without worktree isolation and TDD gates.
  - 💻 **Quickstart**: `npx skills add obra/superpowers`
  </details>
- 🧭 **[Karpathy Coding Guardrails](https://github.com/multica-ai/andrej-karpathy-skills)** `🌱 Community · Multica / Karpathy-inspired` · `★ 241.6k` · `skill` · `🔀 +agent-ops` — 241k-star behavioral guardrail eliminating silent LLM assumptions, over-abstraction, and unrequested drive-by edits
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use on mature production codebases to enforce surgical diffs, explicit assumptions, and zero unrequested refactoring.
  - 🚫 **Avoid fallback**: Do not let agents bloat surgical bugfixes with speculative abstractions and unrelated formatting churn.
  - 💻 **Quickstart**: `npx skills add multica-ai/andrej-karpathy-skills`
  </details>
- 🪨 **[Caveman Token-Saver Skill & Proxy](https://github.com/JuliusBrussee/caveman)** `🌱 Community · @JuliusBrussee` · `★ 127.1k` · `skill` · `🔀 +agent-ops` — 127k-star token-efficiency skill & proxy cutting verbose agent chatter and bloated tool outputs while preserving solve rate
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use during heavy coding sessions to eliminate filler prose, compress tool outputs, and cut token spend by ~20%+.
  - 🚫 **Avoid fallback**: Do not burn context budget on polite boilerplate and uncompressed verbose CLI dumps.
  - 💻 **Quickstart**: `npx skills add JuliusBrussee/caveman -g`
  </details>
- 📐 **[Addy Osmani Production Engineering Skills](https://github.com/addyosmani/agent-skills)** `🌱 Community · Addy Osmani` · `★ 125.3k` · `skill` · `🔀 +agent-ops, web-av` — Addy Osmani's 125k-star suite of 26 senior-engineer workflows covering `/spec`, `/plan`, `/build`, `/test`, `/review`, and `/ship`
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to standardize spec-driven engineering, performance budgets, accessibility checks, and release gates across coding agents.
  - 🚫 **Avoid fallback**: Do not skip structured engineering specs and quality gates on production software deliveries.
  - 💻 **Quickstart**: `npx skills add addyosmani/agent-skills`
  </details>
- 🗜️ **[Context Mode](https://github.com/mksglu/context-mode)** `🌱 Community · @mksglu` · `★ 41.9k` · `cli` · `🔀 +agent-ops` — Local plugin isolating massive CLI/test/log tool outputs in an indexed SQLite FTS5 sandbox out of the agent context window
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use whenever large test logs, build outputs, or API payloads blow up the coding agent's context window.
  - 🚫 **Avoid fallback**: Do not dump tens of thousands of raw build or test log lines directly into the main LLM context window.
  - 💻 **Quickstart**: `npm i -g context-mode`
  </details>

### 💼 Office Automation, Knowledge & Business Ops (`office-biz` · 42 — 🏛️ Official 34 / 🌱 Community 8)

_Real-world agentic workplace automation across Notion, Slack, Google Workspace, Jira/Confluence, Excel/Office docs, Stripe billing, CRM, scheduling, BI dashboards, and visual workflow orchestration (n8n/Activepieces)._

#### 🏛️ Official & Core Upstream

- 📊 **[Apache ECharts](https://github.com/apache/echarts)** `🏛️ Official · Apache Software Foundation` · `★ 68.0k` · `library` · `🔀 +web-av, data-docs, quant-science` — Enterprise open-source charting library with rich statistical charts, dashboards, zooming, and large-data sampling
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for production business charts, financial candlesticks, sankey/graph views, and large-dataset Canvas plotting.
  - 🚫 **Avoid fallback**: Do not hand-calculate SVG axes, tick labels, and tooltip collision logic for standard statistical charts.
  - 💻 **Quickstart**: `npm install echarts`
  </details>
- 🦆 **[DuckDB](https://github.com/duckdb/duckdb)** `🏛️ Official · DuckDB Foundation` · `★ 44.0k` · `cli` · `🔀 +data-docs, agent-ops, quant-science, db-cloud` — In-process analytical SQL database querying multi-GB Parquet, CSV, JSON, and S3 files directly in milliseconds
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use whenever agents need fast SQL aggregations, joins, or window functions over large CSV/Parquet/JSONL files.
  - 🚫 **Avoid fallback**: Do not OOM by loading multi-GB CSVs into pandas in memory or spin up a full Postgres cluster for local OLAP.
  - 💻 **Quickstart**: `duckdb -c "SELECT * FROM 'data/*.parquet' LIMIT 10;"`
  </details>
- 🐻‍❄️ **[Polars](https://github.com/pola-rs/polars)** `🏛️ Official · Polars` · `★ 40.8k` · `library` · `🔀 +data-docs, agent-ops, quant-science` — Multi-threaded Rust DataFrame engine for Python/Rust with lazy query optimization and out-of-core streaming
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for high-speed Python ETL, feature engineering, and million-row transforms (5–50x faster than Pandas).
  - 🚫 **Avoid fallback**: Do not run row-by-row Pandas .apply(lambda) loops over million-row datasets.
  - 💻 **Quickstart**: `uv add polars`
  </details>
- 📑 **[Docling](https://github.com/docling-project/docling)** `🏛️ Official · IBM / LF AI (docling-project)` · `★ 72.1k` · `cli` · `🔀 +data-docs, agent-ops, research-pkm` — High-accuracy document parser converting complex multi-column PDFs, scans, DOCX, and PPTX into structured Markdown/JSON
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to parse complex multi-column PDFs, scanned reports, and intricate tables into clean LLM-ready Markdown/JSON.
  - 🚫 **Avoid fallback**: Do not use naive raw text extractors that scramble multi-column layouts and destroy financial table structure.
  - 💻 **Quickstart**: `docling report.pdf --to md`
  </details>
- 📄 **[Typst](https://github.com/typst/typst)** `🏛️ Official · Typst GmbH` · `★ 57.9k` · `cli` · `🔀 +data-docs, web-av, design-creative, research-pkm` — Modern Rust programmable typesetting system compiling publication-grade PDFs, math, and reports in milliseconds
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when agents generate publication-grade PDFs, technical specs, or math-heavy reports with millisecond compile times.
  - 🚫 **Avoid fallback**: Do not fight brittle multi-pass LaTeX package conflicts or sloppy browser print-to-PDF dumps for clean reports.
  - 💻 **Quickstart**: `typst compile report.typ report.pdf`
  </details>
- 🔄 **[Pandoc](https://github.com/jgm/pandoc)** `🏛️ Official · John MacFarlane` · `★ 47.3k` · `cli` · `🔀 +data-docs, dev-infra, research-pkm` — Universal document converter translating seamlessly across Markdown, DOCX, LaTeX, EPUB, HTML, and CSL citations
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for multi-format document pipelines requiring TOC, footnotes, and BibTeX/CSL citation processing.
  - 🚫 **Avoid fallback**: Do not write regex scripts to convert Markdown into LaTeX or DOCX—nested lists and escaping will break.
  - 💻 **Quickstart**: `pandoc report.md -o report.docx --toc --citeproc`
  </details>
- ⚡ **[n8n](https://github.com/n8n-io/n8n)** `🏛️ Official · n8n` · `★ 214.4k` · `platform` · `🔀 +agent-ops, growth-life` — Self-hostable visual workflow automation engine with 400+ SaaS integrations and native AI Agent nodes
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to orchestrate event-driven or scheduled workflows across email, Slack, Notion, CRM, DBs, and LLM agents.
  - 🚫 **Avoid fallback**: Do not hand-code fragile cron scripts with ad-hoc OAuth refresh and webhook retry boilerplate.
  - 💻 **Quickstart**: `npx n8n`
  </details>
- 📚 **[Context7 MCP](https://github.com/upstash/context7)** `🏛️ Official · Upstash` · `★ 66.5k` · `mcp-server` · `🔀 +agent-ops, dev-infra` — MCP server injecting up-to-date, version-specific library and framework documentation directly into coding agents
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use whenever coding agents hallucinate outdated library APIs and need live version-matched docs.
  - 🚫 **Avoid fallback**: Do not rely on stale LLM training weights or noisy web blogs for fast-moving SDK APIs.
  - 💻 **Quickstart**: `npx -y @upstash/context7-mcp`
  </details>
- 🤝 **[Twenty CRM](https://github.com/twentyhq/twenty)** `🏛️ Official · Twenty` · `★ 62.3k` · `platform` · `🔀 +growth-life` — Modern open-source CRM alternative to Salesforce built with clean GraphQL/REST APIs for AI automation
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for self-hosted CRM pipelines where agents programmatically sync leads, deals, and customer notes.
  - 🚫 **Avoid fallback**: Do not track multi-user sales pipelines and customer history in ad-hoc spreadsheets.
  - 💻 **Quickstart**: `docker compose up -d # https://github.com/twentyhq/twenty`
  </details>
- 📈 **[Metabase](https://github.com/metabase/metabase)** `🏛️ Official · Metabase` · `★ 51.0k` · `platform` · `🔀 +data-docs, db-cloud` — Open-source Business Intelligence and embedded analytics dashboard platform
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for self-serve BI dashboards, scheduled business reports, and direct SQL/visual querying.
  - 🚫 **Avoid fallback**: Do not hand-build one-off static HTML charts every week for recurring business KPI reporting.
  - 💻 **Quickstart**: `docker run -d -p 3000:3000 metabase/metabase`
  </details>
- 📅 **[Cal.com](https://github.com/calcom/cal.diy)** `🏛️ Official · Cal.com` · `★ 50.9k` · `platform` — Open-source programmable scheduling and meeting booking infrastructure
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when agents need reliable availability checks, multi-timezone booking links, and calendar webhooks.
  - 🚫 **Avoid fallback**: Do not hand-roll timezone/DST conflict resolution and booking state machines.
  - 💻 **Quickstart**: `https://github.com/calcom/cal.diy`
  </details>
- 🐙 **[GitHub Official MCP](https://github.com/github/github-mcp-server)** `🏛️ Official · GitHub` · `★ 35.3k` · `mcp-server` · `🔀 +agent-ops, dev-infra` — GitHub's official MCP server for Issues, PRs, Actions CI logs, code scanning alerts, and repo search
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to let agents triage issues, review PRs, inspect failing Actions runs, and query repo security alerts.
  - 🚫 **Avoid fallback**: Do not scrape GitHub web pages or hand-craft paginated curl calls for PR/Issue workflows.
  - 💻 **Quickstart**: `docker run -i --rm -e GITHUB_PERSONAL_ACCESS_TOKEN ghcr.io/github/github-mcp-server`
  </details>
- 🧩 **[Activepieces](https://github.com/activepieces/activepieces)** `🏛️ Official · Activepieces` · `★ 26.2k` · `platform` · `🔀 +agent-ops` — Open-source AI workflow platform bundling ~400 ready-to-use SaaS MCP servers for agents
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when you need a unified self-hosted hub exposing hundreds of SaaS apps as MCP tools.
  - 🚫 **Avoid fallback**: Do not maintain dozens of separate single-purpose SaaS glue microservices.
  - 💻 **Quickstart**: `docker run -d -p 8080:80 activepieces/activepieces:latest`
  </details>
- 🔎 **[Exa Search MCP](https://github.com/exa-labs/exa-mcp-server)** `🏛️ Official · Exa` · `★ 5.3k` · `mcp-server` · `🔀 +agent-ops, data-docs, research-pkm, growth-life` — Neural semantic web search, company research, and clean content extraction MCP server for agents
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for high-signal market research, finding similar companies/papers, and clean page extraction.
  - 🚫 **Avoid fallback**: Do not rely on noisy SEO search snippets for deep company or academic research.
  - 💻 **Quickstart**: `npx -y exa-mcp-server`
  </details>
- 📝 **[Notion Official MCP](https://github.com/makenotion/notion-mcp-server)** `🏛️ Official · Notion` · `★ 4.8k` · `mcp-server` · `🔀 +agent-ops` — Official Notion MCP server for structured search, reading, and updating of pages and databases
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when company wikis, meeting notes, or content calendars live in Notion databases.
  - 🚫 **Avoid fallback**: Do not manually export Notion pages or hand-construct deeply nested Notion block payloads.
  - 💻 **Quickstart**: `npx -y @notionhq/notion-mcp-server`
  </details>
- 🌐 **[Tavily Research MCP](https://github.com/tavily-ai/tavily-mcp)** `🏛️ Official · Tavily` · `★ 2.5k` · `mcp-server` · `🔀 +agent-ops, data-docs, research-pkm, growth-life` — Production MCP server for real-time web search, structured URL extraction, and site crawling
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for real-time web research, pricing-page extraction, and targeted site mapping.
  - 🚫 **Avoid fallback**: Do not use fragile regex HTML scrapers to extract clean text from modern websites.
  - 💻 **Quickstart**: `npx -y tavily-mcp@latest`
  </details>
- 💳 **[Stripe Agent Toolkit & MCP](https://github.com/stripe/ai)** `🏛️ Official · Stripe` · `★ 2.1k` · `mcp-server` · `🔀 +db-cloud, growth-life` — Official Stripe AI toolkit and MCP server for payments, invoices, subscriptions, and billing operations
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for SaaS billing operations, invoice generation, payment links, and subscription support.
  - 🚫 **Avoid fallback**: Do not let agents craft raw payment HTTP calls without official SDK guardrails and scoped permissions.
  - 💻 **Quickstart**: `npx -y @stripe/mcp --tools=all`
  </details>
- 🚨 **[Sentry Agent Toolkit & MCP](https://github.com/getsentry/toolkit)** `🏛️ Official · Sentry` · `★ 1.0k` · `mcp-server` · `🔀 +dev-infra, agent-ops` — Official Sentry agentic toolkit and MCP for live production stack traces, issues, and automated root-cause triage
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to let agents pull production stack traces, breadcrumbs, and releases directly for root-cause fixes.
  - 🚫 **Avoid fallback**: Do not paste truncated error screenshots when the agent can inspect full Sentry traces directly.
  - 💻 **Quickstart**: `npx @sentry/mcp-server@latest`
  </details>
- 📑 **[EdgarTools (SEC EDGAR)](https://github.com/dgunning/edgartools)** `🏛️ Official · Dwight Gunning` · `★ 3.0k` · `library` · `🔀 +quant-science, data-docs` — Python library for reading and analyzing SEC EDGAR 10-K/10-Q/8-K filings, XBRL financials, and insider Form 4s
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to extract exact official SEC 10-K/10-Q financial statements (XBRL) and filing sections without PDF OCR errors.
  - 🚫 **Avoid fallback**: Do not OCR messy PDF annual reports when official structured SEC XBRL filings are directly queryable.
  - 💻 **Quickstart**: `pip install edgartools`
  </details>
- 🧱 **[dbt Official MCP](https://github.com/dbt-labs/dbt-mcp)** `🏛️ Official · dbt Labs` · `★ 626` · `mcp-server` · `🔀 +db-cloud, data-docs` — Official dbt MCP server exposing warehouse lineage, Semantic Layer metrics, and dbt model commands
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when enterprise metrics live in dbt so agents query canonical Semantic Layer definitions and verify lineage.
  - 🚫 **Avoid fallback**: Do not let agents invent inconsistent ad-hoc SQL metric definitions bypassing your dbt Semantic Layer.
  - 💻 **Quickstart**: `uvx dbt-mcp`
  </details>
- ✏️ **[Excalidraw](https://github.com/excalidraw/excalidraw)** `🏛️ Official · Excalidraw` · `★ 137.6k` · `app` · `🔀 +design-creative` — Open-source hand-drawn virtual whiteboard with clean JSON schema for programmatic architecture diagrams
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for clean, editable hand-drawn system architecture diagrams and quick product wireframes.
  - 🚫 **Avoid fallback**: Do not deliver ugly ASCII box art for stakeholder architecture reviews when Excalidraw JSON/SVG works cleanly.
  - 💻 **Quickstart**: `https://excalidraw.com / npm install @excalidraw/excalidraw`
  </details>
- 🧜 **[Mermaid CLI (mmdc)](https://github.com/mermaid-js/mermaid-cli)** `🏛️ Official · Mermaid` · `★ 5.2k` · `cli` · `🔀 +design-creative, data-docs` — Official headless CLI rendering Mermaid text diagrams into crisp SVG, PNG, or PDF assets
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to render version-controlled flowcharts, sequence diagrams, ERDs, and Gantt charts into crisp SVG/PNG.
  - 🚫 **Avoid fallback**: Do not manually drag flowchart boxes in slide editors when code-driven Mermaid diagrams render cleanly.
  - 💻 **Quickstart**: `npx -p @mermaid-js/mermaid-cli mmdc -i diagram.mmd -o diagram.svg`
  </details>
- 🌐 **[PDFMathTranslate (pdf2zh)](https://github.com/PDFMathTranslate/PDFMathTranslate)** `🏛️ Official · PDFMathTranslate` · `★ 39.1k` · `cli` · `🔀 +research-pkm, data-docs` — Layout-preserving scientific PDF translator (`pdf2zh` CLI & MCP) keeping equations, figures, tables, and bookmarks intact
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to translate academic PDFs while preserving exact mathematical typesetting, figures, and two-column layouts.
  - 🚫 **Avoid fallback**: Do not extract plain text to translate scientific PDFs and destroy formulas, vector figures, and layout.
  - 💻 **Quickstart**: `pip install pdf2zh && pdf2zh paper.pdf`
  </details>
- 🕷️ **[Apify Official MCP](https://github.com/apify/apify-mcp-server)** `🏛️ Official · Apify` · `★ 21.2k` · `mcp-server` · `🔀 +growth-life, data-docs` — Official Apify MCP exposing thousands of ready-made Actors for e-commerce, social media, Google Maps, and SERP extraction
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for structured data extraction from e-commerce sites, social platforms, Google Maps, and search results.
  - 🚫 **Avoid fallback**: Do not build brittle custom scrapers from scratch for heavily protected social or e-commerce sites.
  - 💻 **Quickstart**: `npx -y @apify/actors-mcp-server`
  </details>
- 📊 **[Google Analytics Official MCP](https://github.com/googleanalytics/google-analytics-mcp)** `🏛️ Official · Google Analytics` · `★ 4.0k` · `mcp-server` · `🔀 +growth-life` — Google's official GA4 MCP server letting agents query real property dimensions, conversion funnels, and realtime traffic
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to let agents query live GA4 traffic, acquisition channels, and conversion drop-offs directly.
  - 🚫 **Avoid fallback**: Do not manually export partial GA4 CSV snapshots when the official MCP queries exact dimensions on demand.
  - 💻 **Quickstart**: `pipx run analytics-mcp`
  </details>
- 📣 **[Postiz](https://github.com/gitroomhq/postiz-app)** `🏛️ Official · Gitroom` · `★ 43.9k` · `platform` · `🔀 +growth-life` — Open-source agent-ready social media scheduling, cross-channel publishing, and analytics platform with CLI/API
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for programmatic multi-channel social media scheduling, draft approvals, and post performance tracking.
  - 🚫 **Avoid fallback**: Do not automate social posting via risky headless browser login hacks when official OAuth scheduling APIs exist.
  - 💻 **Quickstart**: `docker compose up -d # https://github.com/gitroomhq/postiz-app`
  </details>
- ✉️ **[Resend Official Email MCP](https://github.com/resend/resend-mcp)** `🏛️ Official · Resend` · `★ 592` · `mcp-server` · `🔀 +growth-life` — Official Resend MCP server for sending transactional/campaign emails, managing audiences, and tracking delivery
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when agents need reliable transactional or outbound email sending with domain authentication and delivery logs.
  - 🚫 **Avoid fallback**: Do not send product or campaign emails via unauthenticated raw SMTP scripts that land straight in spam.
  - 💻 **Quickstart**: `claude mcp add --transport http resend https://mcp.resend.com/mcp`
  </details>
- 🖋️ **[Documenso](https://github.com/documenso/documenso)** `🏛️ Official · Documenso` · `★ 16.1k` · `platform` · `🔀 +growth-life` — Open-source programmable e-signature infrastructure (DocuSign alternative) with clean REST APIs and webhooks
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to programmatically populate contract templates, send legally binding e-sign requests, and track completion webhooks.
  - 🚫 **Avoid fallback**: Do not paste a flat signature PNG onto a PDF without cryptographic certificates and audit trails for real contracts.
  - 💻 **Quickstart**: `https://github.com/documenso/documenso`
  </details>
- 🏛️ **[Anthropic Official Skills Suite](https://github.com/anthropics/skills)** `🏛️ Official · Anthropic` · `★ 208.8k` · `skill` · `🔀 +agent-ops, design-creative` — Anthropic's official 208k-star skills suite for production `.docx`/`.pptx`/`.xlsx`/`.pdf` files, frontend design, and MCP building
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for polished native Office/PDF deliverables, distinctive non-generic web UIs, and well-structured MCP server authoring.
  - 🚫 **Avoid fallback**: Do not ship unstyled text dumps as business documents or generic purple-gradient AI landing pages.
  - 💻 **Quickstart**: `npx skills add anthropics/skills`
  </details>
- 📘 **[python-docx](https://github.com/python-openxml/python-docx)** `🏛️ Official · python-openxml` · `★ 5.8k` · `library` · `🔀 +data-docs` — Canonical Python library for creating and modifying native Microsoft Word (.docx) documents with exact styles and tables
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use whenever deliverables must be editable, professionally styled native `.docx` Word files.
  - 🚫 **Avoid fallback**: Do not rename HTML/Markdown or export unstyled blobs when clean native OpenXML `.docx` structure is expected.
  - 💻 **Quickstart**: `pip install python-docx`
  </details>
- 📙 **[python-pptx](https://github.com/scanny/python-pptx)** `🏛️ Official · Steve Canny` · `★ 3.6k` · `library` · `🔀 +design-creative` — Canonical Python library for programmatic OpenXML PowerPoint (.pptx) decks, master layouts, shapes, and editable native charts
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to generate or update editable `.pptx` presentations with real native charts, tables, and master slide layouts.
  - 🚫 **Avoid fallback**: Do not flatten slide text and charts into uneditable raster images inside `.pptx` deliverables.
  - 💻 **Quickstart**: `pip install python-pptx`
  </details>
- 🖥️ **[Slidev](https://github.com/slidevjs/slidev)** `🏛️ Official · Slidev` · `★ 49.9k` · `framework` · `🔀 +web-av, design-creative` — 50k-star Markdown-based presentation framework for developers with live code walkthroughs, Shiki highlighting, and PDF/PPTX export
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for technical talks, architecture reviews, and animated code-walkthrough decks authored cleanly in Markdown.
  - 🚫 **Avoid fallback**: Do not paste blurry code screenshots into traditional slide tools for technical presentations.
  - 💻 **Quickstart**: `npm init slidev@latest`
  </details>
- ⚡ **[Marp CLI](https://github.com/marp-team/marp-cli)** `🏛️ Official · Marp Team` · `★ 4.0k` · `cli` · `🔀 +data-docs` — Fast headless CLI converting clean Markdown slide decks into `.pptx` (including editable mode), `.pdf`, or `.html`
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for ultra-fast, low-token Markdown-to-PDF/PPTX/HTML slide compilation directly from the CLI.
  - 🚫 **Avoid fallback**: Do not write hundreds of lines of manual coordinate boilerplate when clean Markdown + CSS themes compile in 1 second.
  - 💻 **Quickstart**: `npx @marp-team/marp-cli@latest deck.md --pptx -o deck.pptx`
  </details>
- 👁️ **[PaddleOCR (PP-StructureV3)](https://github.com/PaddlePaddle/PaddleOCR)** `🏛️ Official · PaddlePaddle` · `★ 94.6k` · `library` · `🔀 +data-docs` — 94k-star industrial multilingual OCR & document-structure toolkit excelling at scanned CJK PDFs, receipts, seals, and tables
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use on skewed photos of receipts/invoices, stamped scanned contracts, CJK documents, and complex borderless tables.
  - 🚫 **Avoid fallback**: Do not run text-layer PDF readers on scanned images or weak Latin-only OCR on stamped CJK financial receipts.
  - 💻 **Quickstart**: `pip install paddleocr && paddleocr --image_dir invoice.jpg`
  </details>

#### 🌱 Community-Created Skills, Plugins & Engines

- 📋 **[Atlassian MCP (Jira & Confluence)](https://github.com/sooperset/mcp-atlassian)** `🌱 Community · @sooperset` · `★ 6.2k` · `mcp-server` · `🔀 +agent-ops` — MCP server for Jira issue tracking and Confluence wiki search/editing (Cloud & Server/DC)
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when agents need to read/update Confluence wikis and triage or create Jira tickets.
  - 🚫 **Avoid fallback**: Do not copy-paste Confluence pages manually or hand-assemble Atlassian ADF JSON.
  - 💻 **Quickstart**: `uvx mcp-atlassian`
  </details>
- 📗 **[Excel MCP Server](https://github.com/haris-musa/excel-mcp-server)** `🌱 Community · @haris-musa` · `★ 4.4k` · `mcp-server` · `🔀 +data-docs` — MCP server enabling agents to create workbooks, write live formulas, pivot tables, and charts without Excel installed
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for office and finance workflows that modify existing .xlsx workbooks with formulas and pivot tables.
  - 🚫 **Avoid fallback**: Do not flatten multi-sheet formula-heavy Excel workbooks into CSV and lose live formulas.
  - 💻 **Quickstart**: `uvx excel-mcp-server stdio`
  </details>
- 📮 **[Google Workspace MCP](https://github.com/taylorwilsdon/google_workspace_mcp)** `🌱 Community · @taylorwilsdon` · `★ 3.7k` · `mcp-server` · `🔀 +agent-ops` — Unified open-source MCP server for Gmail, Google Calendar, Drive, Docs, Sheets, Slides, and Tasks
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to give self-hosted or local coding agents unified access to Gmail, Calendar, Drive, Docs, and Sheets.
  - 🚫 **Avoid fallback**: Do not write separate OAuth2 and pagination wrappers for each Google Workspace API.
  - 💻 **Quickstart**: `uvx workspace-mcp`
  </details>
- 💬 **[Slack MCP Server](https://github.com/korotovsky/slack-mcp-server)** `🌱 Community · @korotovsky` · `★ 1.9k` · `mcp-server` · `🔀 +agent-ops` — Slack MCP server for searching channel history, summarizing threads, and posting updates
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to summarize noisy Slack threads, extract action items, and post automated digests.
  - 🚫 **Avoid fallback**: Do not manually dig through hundreds of Slack messages or rely on one-way webhooks when bidirectional context is needed.
  - 💻 **Quickstart**: `npx -y slack-mcp-server@latest`
  </details>
- 💎 **[Obsidian MCP](https://github.com/MarkusPfundstein/mcp-obsidian)** `🌱 Community · @MarkusPfundstein` · `★ 4.6k` · `mcp-server` · `🔀 +research-pkm` — Top-starred Obsidian MCP server for searching, reading backlinks, and organizing local Markdown knowledge vaults
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when your personal knowledge base lives in an Obsidian vault and agents need grounded read/write access.
  - 🚫 **Avoid fallback**: Do not manually hunt and paste individual Markdown notes into chat every session.
  - 💻 **Quickstart**: `uvx mcp-obsidian`
  </details>
- ✍️ **[Humanizer Skill](https://github.com/blader/humanizer)** `🌱 Community · @blader` · `★ 81.6k` · `skill` · `🔀 +growth-life` — 80k+ star editing skill systematically stripping unmistakable LLM writing tells, filler transitions, and robotic cadence
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use whenever drafting blogs, launch posts, essays, or external emails that must read like crisp human prose.
  - 🚫 **Avoid fallback**: Do not ship raw unedited LLM prose riddled with cliché transitions, symmetry padding, and hollow conclusions.
  - 💻 **Quickstart**: `npx skills add blader/humanizer`
  </details>
- 🟢 **[GOWA WhatsApp REST & MCP](https://github.com/aldinokemal/go-whatsapp-web-multidevice)** `🌱 Community · @aldinokemal` · `★ 5.2k` · `mcp-server` · `🔀 +growth-life` — Lightweight Go-based multi-device WhatsApp REST API, webhook bridge, and native MCP server
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to connect AI customer-support or personal workflows with WhatsApp via native MCP and webhooks.
  - 🚫 **Avoid fallback**: Do not run heavy, flaky Selenium browser loops to maintain WhatsApp sessions.
  - 💻 **Quickstart**: `claude mcp add --transport http gowa http://localhost:3000/mcp`
  </details>
- 🎞️ **[PPTAgent](https://github.com/icip-cas/PPTAgent)** `🌱 Community · ICIP-CAS` · `★ 5.3k` · `framework` · `🔀 +design-creative, agent-ops` — Two-stage reflective agentic framework turning long documents/papers into structured, visually critiqued `.pptx` presentations
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to convert long reports or papers into structured `.pptx` decks with automated layout reference and visual self-critique.
  - 🚫 **Avoid fallback**: Do not cram 800 words of unformatted bullets onto a slide without layout hierarchy and overflow inspection.
  - 💻 **Quickstart**: `https://github.com/icip-cas/PPTAgent`
  </details>

### 📈 Quant Finance, Equity Research & Scientific Computing (`quant-science` · 20 — 🏛️ Official 18 / 🌱 Community 2)

_SEC EDGAR 10-K/XBRL financial filings, market data APIs (OpenBB/yfinance/CCXT/Alpaca), event-driven and vectorized backtesting engines (NautilusTrader/Lean/VectorBT), multi-agent research, operations research (OR-Tools), and cheminformatics/astrophysics._

#### 🏛️ Official & Core Upstream

- 📐 **[Python + NumPy + SciPy](https://github.com/scipy/scipy)** `🏛️ Official · NumPy & SciPy Core` · `★ 15.3k` · `library` · `🔀 +data-docs, agent-ops, 3d-game` — Vectorized numerical computing, linear algebra, signal processing, statistical modeling, and optimization solvers
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for matrix operations, numerical integration, curve fitting, physics/geometry simulation, and DSP filtering.
  - 🚫 **Avoid fallback**: Do not write nested pure-Python for-loops for matrix math, FFTs, or numerical optimization.
  - 💻 **Quickstart**: `pip install numpy scipy`
  </details>
- 📊 **[Apache ECharts](https://github.com/apache/echarts)** `🏛️ Official · Apache Software Foundation` · `★ 68.0k` · `library` · `🔀 +web-av, data-docs, office-biz` — Enterprise open-source charting library with rich statistical charts, dashboards, zooming, and large-data sampling
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for production business charts, financial candlesticks, sankey/graph views, and large-dataset Canvas plotting.
  - 🚫 **Avoid fallback**: Do not hand-calculate SVG axes, tick labels, and tooltip collision logic for standard statistical charts.
  - 💻 **Quickstart**: `npm install echarts`
  </details>
- 🦆 **[DuckDB](https://github.com/duckdb/duckdb)** `🏛️ Official · DuckDB Foundation` · `★ 44.0k` · `cli` · `🔀 +data-docs, agent-ops, db-cloud, office-biz` — In-process analytical SQL database querying multi-GB Parquet, CSV, JSON, and S3 files directly in milliseconds
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use whenever agents need fast SQL aggregations, joins, or window functions over large CSV/Parquet/JSONL files.
  - 🚫 **Avoid fallback**: Do not OOM by loading multi-GB CSVs into pandas in memory or spin up a full Postgres cluster for local OLAP.
  - 💻 **Quickstart**: `duckdb -c "SELECT * FROM 'data/*.parquet' LIMIT 10;"`
  </details>
- 🐻‍❄️ **[Polars](https://github.com/pola-rs/polars)** `🏛️ Official · Polars` · `★ 40.8k` · `library` · `🔀 +data-docs, agent-ops, office-biz` — Multi-threaded Rust DataFrame engine for Python/Rust with lazy query optimization and out-of-core streaming
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for high-speed Python ETL, feature engineering, and million-row transforms (5–50x faster than Pandas).
  - 🚫 **Avoid fallback**: Do not run row-by-row Pandas .apply(lambda) loops over million-row datasets.
  - 💻 **Quickstart**: `uv add polars`
  </details>
- 📊 **[OpenBB Platform](https://github.com/openbq-org/OpenBB)** `🏛️ Official · OpenBB` · `★ 76.4k` · `framework` · `🔀 +data-docs` — Open-source unified financial data platform for analysts, quants, and AI agents across equities, macro, and derivatives
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for unified Python/REST access to equities, macro indicators, filings, options, and financial news.
  - 🚫 **Avoid fallback**: Do not maintain brittle one-off scrapers across incompatible financial data providers.
  - 💻 **Quickstart**: `pip install openbb`
  </details>
- 🪙 **[CCXT](https://github.com/ccxt/ccxt)** `🏛️ Official · CCXT` · `★ 45.2k` · `library` — Industry-standard unified trading and market-data library covering 100+ crypto exchanges and prediction markets
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to fetch normalized OHLCV/orderbooks or execute standardized orders across 100+ exchanges.
  - 🚫 **Avoid fallback**: Do not hand-code per-exchange HMAC signing and non-uniform REST schemas.
  - 💻 **Quickstart**: `pip install ccxt  # or npm install ccxt`
  </details>
- 🚀 **[NautilusTrader](https://github.com/nautechsystems/nautilus_trader)** `🏛️ Official · Nautech Systems` · `★ 32.4k` · `engine` · `🔀 +dev-infra` — Production-grade Rust-native deterministic event-driven algorithmic trading and backtesting engine
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for tick-accurate, look-ahead-free event-driven backtesting that runs identically in live trading.
  - 🚫 **Avoid fallback**: Do not validate tick-level or orderbook strategies with naive Pandas loops that ignore slippage and latency.
  - 💻 **Quickstart**: `pip install -U nautilus_trader`
  </details>
- 📉 **[yfinance](https://github.com/ranaroussi/yfinance)** `🏛️ Official · Ran Aroussi` · `★ 26.2k` · `library` · `🔀 +data-docs` — Zero-key Python library for historical stock/ETF OHLCV, dividends, splits, options chains, and fundamentals
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for rapid prototyping, quick equity/ETF historical prices, options chains, and basic fundamentals.
  - 🚫 **Avoid fallback**: Do not scrape finance website HTML tables to obtain historical OHLCV data.
  - 💻 **Quickstart**: `pip install yfinance`
  </details>
- ⚖️ **[QuantConnect LEAN](https://github.com/QuantConnect/Lean)** `🏛️ Official · QuantConnect` · `★ 23.1k` · `engine` — Institutional-grade open-source multi-asset algorithmic trading engine supporting Python and C#
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for multi-asset portfolio backtesting with realistic options/futures margin models and corporate actions.
  - 🚫 **Avoid fallback**: Do not hand-code corporate action adjustments, options assignment, and multi-currency margin accounting.
  - 💻 **Quickstart**: `pip install lean && lean backtest`
  </details>
- 🧮 **[Google OR-Tools](https://github.com/google/or-tools)** `🏛️ Official · Google` · `★ 14.7k` · `library` · `🔀 +data-docs` — Google's open-source operations research suite for linear/integer programming, CP-SAT scheduling, and vehicle routing
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for workforce scheduling, vehicle routing (VRP), bin packing, and constrained combinatorial optimization.
  - 🚫 **Avoid fallback**: Do not ask an LLM to eyeball complex shift schedules or brute-force NP-hard constraint problems.
  - 💻 **Quickstart**: `pip install ortools`
  </details>
- ⚡ **[VectorBT](https://github.com/polakowo/vectorbt)** `🏛️ Official · Oleg Polakow` · `★ 10.2k` · `library` · `🔀 +data-docs` — Numba-accelerated vectorized backtesting engine capable of sweeping thousands of strategy parameters in seconds
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for rapid factor discovery and sweeping thousands of strategy parameter combinations in seconds.
  - 🚫 **Avoid fallback**: Do not run thousands of parameter-sweep backtests using slow pure-Python row loops.
  - 💻 **Quickstart**: `pip install vectorbt`
  </details>
- 🔭 **[Astropy](https://github.com/astropy/astropy)** `🏛️ Official · Astropy` · `★ 5.5k` · `library` · `🔀 +data-docs` — Core astronomy and astrophysics Python library for celestial coordinates, FITS I/O, and physical units
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for FITS astronomical imagery, celestial coordinate transforms, precise time scales, and physical units.
  - 🚫 **Avoid fallback**: Do not hand-code spherical approximations for precession/nutation or raw FITS binary parsers.
  - 💻 **Quickstart**: `pip install astropy`
  </details>
- 🧪 **[RDKit](https://github.com/rdkit/rdkit)** `🏛️ Official · RDKit` · `★ 3.7k` · `library` · `🔀 +data-docs` — Open-source cheminformatics toolkit for SMILES parsing, molecular fingerprints, substructure search, and 3D conformers
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for parsing SMILES/SDF molecules, computing descriptors/fingerprints, and rendering chemical structures.
  - 🚫 **Avoid fallback**: Do not parse SMILES with regex or let LLMs guess molecular weights and stereochemistry.
  - 💻 **Quickstart**: `pip install rdkit`
  </details>
- 📑 **[EdgarTools (SEC EDGAR)](https://github.com/dgunning/edgartools)** `🏛️ Official · Dwight Gunning` · `★ 3.0k` · `library` · `🔀 +office-biz, data-docs` — Python library for reading and analyzing SEC EDGAR 10-K/10-Q/8-K filings, XBRL financials, and insider Form 4s
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to extract exact official SEC 10-K/10-Q financial statements (XBRL) and filing sections without PDF OCR errors.
  - 🚫 **Avoid fallback**: Do not OCR messy PDF annual reports when official structured SEC XBRL filings are directly queryable.
  - 💻 **Quickstart**: `pip install edgartools`
  </details>
- 🦙 **[Alpaca Official Trading MCP](https://github.com/alpacahq/alpaca-mcp-server)** `🏛️ Official · Alpaca` · `★ 1.2k` · `mcp-server` · `🔀 +agent-ops` — Official Alpaca MCP server for querying market data and executing stock, ETF, options, and crypto paper/live trades
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to let agents query positions, market quotes, and execute paper-trading orders via official brokerage APIs.
  - 🚫 **Avoid fallback**: Do not hand-craft raw brokerage order requests without official paper-trading and limit-order guardrails.
  - 💻 **Quickstart**: `uvx alpaca-mcp-server`
  </details>
- 🦾 **[MuJoCo](https://github.com/google-deepmind/mujoco)** `🏛️ Official · Google DeepMind` · `★ 19.1k` · `engine` · `🔀 +hw-robotics, 3d-game` — Google DeepMind's high-precision multi-joint contact dynamics physics simulator for robotics and biomechanics
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for accurate multi-joint contact physics, robotic manipulation, locomotion RL, and biomechanics.
  - 🚫 **Avoid fallback**: Do not substitute approximate game-engine physics when accurate contact forces and joint dynamics matter.
  - 💻 **Quickstart**: `pip install mujoco`
  </details>
- 🧬 **[BioMCP](https://github.com/genomoncology/biomcp)** `🏛️ Official · GenomOncology` · `★ 694` · `mcp-server` · `🔀 +research-pkm` — Biomedical evidence MCP querying PubMed, ClinicalTrials.gov, ClinVar, and genomic variant knowledge bases
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for biomedical research querying verified clinical trials, variant annotations, and PubMed evidence.
  - 🚫 **Avoid fallback**: Do not guess clinical trial phases or genomic variant classifications from static model weights.
  - 💻 **Quickstart**: `pip install biomcp-cli && biomcp run`
  </details>
- 🦠 **[Biopython](https://github.com/biopython/biopython)** `🏛️ Official · Biopython` · `★ 5.3k` · `library` · `🔀 +research-pkm` — Canonical Python bioinformatics library for FASTA/GenBank parsing, sequence alignment, PDB 3D structures, and Entrez
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for DNA/protein sequence parsing, alignments, macromolecular PDB structures, and NCBI Entrez queries.
  - 🚫 **Avoid fallback**: Do not hand-write brittle string parsers for GenBank/PDB formats or codon translation tables.
  - 💻 **Quickstart**: `pip install biopython`
  </details>

#### 🌱 Community-Created Skills, Plugins & Engines

- 🏛️ **[TradingAgents](https://github.com/TauricResearch/TradingAgents)** `🌱 Community · @TauricResearch` · `★ 126.5k` · `framework` · `🔀 +agent-ops` — Multi-agent financial research framework modeling fundamental, sentiment, technical, and risk analyst teams
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for multi-perspective investment research combining fundamental, sentiment, technical, and risk agents.
  - 🚫 **Avoid fallback**: Do not ask a single ungrounded LLM prompt for investment calls without structured multi-factor analysis.
  - 💻 **Quickstart**: `pip install tradingagents # https://github.com/TauricResearch/TradingAgents`
  </details>
- 💼 **[AI Hedge Fund](https://github.com/virattt/ai-hedge-fund)** `🌱 Community · @virattt` · `★ 65.1k` · `framework` · `🔀 +agent-ops` — Open-source multi-agent hedge fund research simulator with valuation, fundamentals, and portfolio risk agents
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for educational multi-style valuation analysis, thesis generation, and historical portfolio simulation.
  - 🚫 **Avoid fallback**: Do not wire unverified simulation agents directly to live capital without deterministic risk engines.
  - 💻 **Quickstart**: `poetry run python src/main.py --ticker AAPL,MSFT`
  </details>

### 📱 Mobile Apps & Lightweight Desktop (`mobile-desktop` · 11 — 🏛️ Official 9 / 🌱 Community 2)

_Cross-platform mobile apps (Expo/React Native, Flutter, Capacitor), lightweight Rust/Go desktop shells (Tauri, Wails, Electron), mobile E2E UI automation (Maestro), and iOS/Android agent MCP bridges (Mobile MCP, XcodeBuildMCP)._

#### 🏛️ Official & Core Upstream

- 🦋 **[Flutter](https://github.com/flutter/flutter)** `🏛️ Official · Google` · `★ 181.6k` · `framework` · `🔀 +web-av` — Google's single-codebase UI toolkit compiling natively to iOS, Android, desktop, and web
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when you need consistent 60/120fps custom UI across both iOS and Android from a single codebase.
  - 🚫 **Avoid fallback**: Do not maintain duplicate native UIs or wrap sluggish WebViews when native cross-platform rendering is required.
  - 💻 **Quickstart**: `flutter create my_app && flutter run`
  </details>
- ⚛️ **[Electron](https://github.com/electron/electron)** `🏛️ Official · OpenJS / Electron` · `★ 124.4k` · `framework` · `🔀 +web-av` — Battle-tested cross-platform desktop framework combining Chromium and Node.js
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when desktop apps require full Node.js native modules and identical Chromium rendering across OSes.
  - 🚫 **Avoid fallback**: Do not default to Electron's full Chromium bundle for tiny utility apps where Tauri is 10x smaller.
  - 💻 **Quickstart**: `npm create electron-app@latest my-app`
  </details>
- 🦀 **[Tauri](https://github.com/tauri-apps/tauri)** `🏛️ Official · Tauri` · `★ 113.7k` · `framework` · `🔀 +dev-infra` — Lightweight, security-first Rust + native WebView framework for tiny (<10MB) desktop and mobile apps
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to ship fast, tiny (<10MB) desktop apps combining web frontends with Rust system capabilities.
  - 🚫 **Avoid fallback**: Do not ship a 200MB+ bloated runtime for a lightweight utility app when Tauri produces a sub-10MB binary.
  - 💻 **Quickstart**: `npm create tauri-app@latest`
  </details>
- 📱 **[Expo (React Native)](https://github.com/expo/expo)** `🏛️ Official · Expo` · `★ 54.1k` · `framework` · `🔀 +web-av` — Official React Native platform providing managed native APIs, cloud builds (EAS), and OTA updates
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when React/TypeScript teams want to ship native iOS/Android apps fast with managed native APIs and OTA.
  - 🚫 **Avoid fallback**: Do not eject or hand-configure raw Xcode/Gradle bridges when Expo Config Plugins cover your native needs.
  - 💻 **Quickstart**: `npx create-expo-app@latest`
  </details>
- 🐹 **[Wails](https://github.com/wailsapp/wails)** `🏛️ Official · Wails` · `★ 37.4k` · `framework` — Build lightweight native desktop applications using Go backends and modern web frontends
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when wrapping Go backends or CLI tools into a single-binary cross-platform desktop UI.
  - 🚫 **Avoid fallback**: Do not bolt Electron + Node.js IPC onto a Go backend when Wails binds Go methods directly to the UI.
  - 💻 **Quickstart**: `go install github.com/wailsapp/wails/v2/cmd/wails@latest && wails init`
  </details>
- ⚡ **[Capacitor](https://github.com/ionic-team/capacitor)** `🏛️ Official · Ionic` · `★ 17.3k` · `framework` · `🔀 +web-av` — Native bridge turning any modern web app into an iOS/Android app with full native plugin access
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to wrap an existing production web SPA into native iOS/Android store builds with native plugins.
  - 🚫 **Avoid fallback**: Do not use legacy Cordova or rewrite an entire web app from scratch when Capacitor bridges it cleanly.
  - 💻 **Quickstart**: `npm i @capacitor/core @capacitor/cli && npx cap init`
  </details>
- 🎼 **[Maestro](https://github.com/mobile-dev-inc/Maestro)** `🏛️ Official · Mobile.dev` · `★ 16.8k` · `cli` · `🔀 +sec-qa` — Declarative YAML-based mobile (iOS/Android) and web E2E UI automation framework resistant to flakiness
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for clean, flake-resistant declarative YAML E2E flows that agents can easily author and run on iOS/Android.
  - 🚫 **Avoid fallback**: Do not write brittle sleep-heavy Appium scripts when declarative Maestro flows handle UI settling natively.
  - 💻 **Quickstart**: `curl -Ls 'https://get.maestro.mobile.dev' | bash && maestro test flow.yaml`
  </details>
- 📲 **[React Native CLI](https://github.com/react-native-community/cli)** `🏛️ Official · React Native Community` · `★ 3.0k` · `cli` — Official React Native Community CLI for bare native workflows with custom Swift/Kotlin/C++ modules
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when maintaining bare React Native apps with custom native Swift/Kotlin/C++ bridges.
  - 🚫 **Avoid fallback**: Do not start greenfield standard mobile apps on bare RN CLI when Expo covers the required native APIs.
  - 💻 **Quickstart**: `npx @react-native-community/cli init MyApp`
  </details>
- ✨ **[Rive Runtime (Web/App)](https://github.com/rive-app/rive-wasm)** `🏛️ Official · Rive` · `★ 1.1k` · `library` · `🔀 +design-creative, web-av` — Tiny-footprint interactive state-machine vector animation runtime for web, iOS, Android, and Flutter
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for lightweight interactive state-machine animations that react in real time to user inputs.
  - 🚫 **Avoid fallback**: Do not ship multi-megabyte GIFs or static video loops for interactive UI animations.
  - 💻 **Quickstart**: `npm install @rive-app/canvas`
  </details>

#### 🌱 Community-Created Skills, Plugins & Engines

- 📲 **[Mobile MCP](https://github.com/mobile-next/mobile-mcp)** `🌱 Community · @mobile-next` · `★ 11.4k` · `mcp-server` · `🔀 +agent-ops` — MCP server enabling AI agents to inspect accessibility trees, tap, swipe, and automate iOS/Android devices
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use so coding agents can directly interact with, screenshot, and verify live iOS/Android simulator apps.
  - 🚫 **Avoid fallback**: Do not rely on blind pixel coordinates when accessibility-tree Mobile MCP inspection is available.
  - 💻 **Quickstart**: `npx -y @mobilenext/mobile-mcp@latest`
  </details>
- 🛠️ **[MobileBuildMCP (XcodeBuildMCP)](https://github.com/getsentry/MobileBuildMCP)** `🌱 Community · Sentry / @cameroncooke` · `★ 6.7k` · `mcp-server` · `🔀 +agent-ops` — MCP server & CLI giving agents structured control over Xcode builds, Swift tests, simulators, and device logs
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use during iOS/macOS Swift development so agents run clean Xcode builds, tests, and simulator logs reliably.
  - 🚫 **Avoid fallback**: Do not let agents struggle with raw xcodebuild flags and giant unstructured build logs.
  - 💻 **Quickstart**: `npx -y xcodebuildmcp@latest`
  </details>

### ☁️ Databases, Backend & Cloud Infrastructure (`db-cloud` · 24 — 🏛️ Official 23 / 🌱 Community 1)

_Production SQL/NoSQL/OLAP databases and tuning MCPs (Postgres MCP Pro, Supabase, Neon, ClickHouse, Redis, Prisma, dbt) plus cloud IaC & container ops (AWS MCP, Cloudflare MCP, Terraform MCP, Kubernetes MCP, Docker MCP Gateway)._

#### 🏛️ Official & Core Upstream

- ⚡ **[FastAPI](https://github.com/fastapi/fastapi)** `🏛️ Official · FastAPI (tiangolo)` · `★ 105.5k` · `library` · `🔀 +agent-ops, web-av` — Build high-throughput async Python REST/SSE/WebSocket APIs and model inference gateways with automatic OpenAPI
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when exposing AI models, Agent tools, or media pipelines as typed Pydantic-validated endpoints.
  - 🚫 **Avoid fallback**: Do not expose stdlib http.server or unvalidated ad-hoc scripts as production service endpoints.
  - 💻 **Quickstart**: `pip install 'fastapi[standard]' && fastapi dev app/main.py`
  </details>
- 📬 **[Redis + Celery](https://github.com/celery/celery)** `🏛️ Official · Redis & Celery Project` · `★ 29.4k` · `infra` · `🔀 +agent-ops` — Distributed async task queues, long-running render/inference job scheduling, retries, and state caching
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to decouple multi-minute jobs (video rendering, headless 3D renders, batch ASR/TTS) with retries and worker scaling.
  - 🚫 **Avoid fallback**: Do not block HTTP request threads on multi-minute jobs or use in-memory dicts/threads as production job queues.
  - 💻 **Quickstart**: `celery -A tasks worker --loglevel=info --concurrency=4`
  </details>
- 🦆 **[DuckDB](https://github.com/duckdb/duckdb)** `🏛️ Official · DuckDB Foundation` · `★ 44.0k` · `cli` · `🔀 +data-docs, agent-ops, quant-science, office-biz` — In-process analytical SQL database querying multi-GB Parquet, CSV, JSON, and S3 files directly in milliseconds
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use whenever agents need fast SQL aggregations, joins, or window functions over large CSV/Parquet/JSONL files.
  - 🚫 **Avoid fallback**: Do not OOM by loading multi-GB CSVs into pandas in memory or spin up a full Postgres cluster for local OLAP.
  - 💻 **Quickstart**: `duckdb -c "SELECT * FROM 'data/*.parquet' LIMIT 10;"`
  </details>
- 📈 **[Metabase](https://github.com/metabase/metabase)** `🏛️ Official · Metabase` · `★ 51.0k` · `platform` · `🔀 +office-biz, data-docs` — Open-source Business Intelligence and embedded analytics dashboard platform
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for self-serve BI dashboards, scheduled business reports, and direct SQL/visual querying.
  - 🚫 **Avoid fallback**: Do not hand-build one-off static HTML charts every week for recurring business KPI reporting.
  - 💻 **Quickstart**: `docker run -d -p 3000:3000 metabase/metabase`
  </details>
- 💳 **[Stripe Agent Toolkit & MCP](https://github.com/stripe/ai)** `🏛️ Official · Stripe` · `★ 2.1k` · `mcp-server` · `🔀 +office-biz, growth-life` — Official Stripe AI toolkit and MCP server for payments, invoices, subscriptions, and billing operations
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for SaaS billing operations, invoice generation, payment links, and subscription support.
  - 🚫 **Avoid fallback**: Do not let agents craft raw payment HTTP calls without official SDK guardrails and scoped permissions.
  - 💻 **Quickstart**: `npx -y @stripe/mcp --tools=all`
  </details>
- 🔺 **[Prisma ORM](https://github.com/prisma/orm)** `🏛️ Official · Prisma` · `★ 47.8k` · `library` · `🔀 +web-av` — Type-safe TypeScript ORM with declarative schema modeling and automated SQL migrations
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use in TypeScript backends for end-to-end type-safe DB queries and reproducible schema migrations.
  - 🚫 **Avoid fallback**: Do not scatter untyped raw SQL strings or apply ad-hoc manual DDL changes to production databases.
  - 💻 **Quickstart**: `npx prisma init && npx prisma migrate dev`
  </details>
- ☁️ **[AWS Official MCP Servers](https://github.com/awslabs/mcp)** `🏛️ Official · AWS Labs` · `★ 10.0k` · `mcp-server` · `🔀 +agent-ops` — Official AWS Labs open-source MCP servers for AWS docs, CDK, Cost Explorer, serverless, and cloud ops
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when authoring AWS CDK/IaC, diagnosing cloud costs, or checking live AWS service configurations.
  - 🚫 **Avoid fallback**: Do not hand-write overly permissive IAM policies from stale memory when AWS MCP validates docs and IaC.
  - 💻 **Quickstart**: `uvx awslabs.aws-documentation-mcp-server@latest`
  </details>
- 🟠 **[Cloudflare Official MCP](https://github.com/cloudflare/mcp-server-cloudflare)** `🏛️ Official · Cloudflare` · `★ 4.5k` · `mcp-server` · `🔀 +web-av, agent-ops` — Official Cloudflare MCP servers for Workers, D1 SQL, R2 storage, KV, observability logs, and DNS
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to deploy and debug Cloudflare Workers, query D1/R2/KV bindings, and inspect live edge logs.
  - 🚫 **Avoid fallback**: Do not manually click through dashboards to debug Workers logs when Cloudflare MCP inspects them directly.
  - 💻 **Quickstart**: `npx mcp-remote https://observability.mcp.cloudflare.com/sse`
  </details>
- 🐘 **[Postgres MCP Pro](https://github.com/crystaldba/postgres-mcp)** `🏛️ Official · Crystal DBA` · `★ 3.5k` · `mcp-server` · `🔀 +data-docs, agent-ops` — PostgreSQL MCP with configurable read-only mode, EXPLAIN plan analysis, index tuning, and DB health checks
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to diagnose slow Postgres queries, inspect EXPLAIN plans, recommend indexes, and run safe read-only audits.
  - 🚫 **Avoid fallback**: Do not give agents unrestricted psql write access or guess composite indexes without EXPLAIN analysis.
  - 💻 **Quickstart**: `pipx install postgres-mcp && postgres-mcp --access-mode=restricted`
  </details>
- ⚡ **[Supabase Official MCP](https://github.com/supabase/mcp)** `🏛️ Official · Supabase` · `★ 3.1k` · `mcp-server` · `🔀 +web-av, agent-ops` — Official Supabase MCP server for schema migrations, RLS policies, Edge Functions, logs, and TS types
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when building on Supabase so agents manage migrations, generate TS types, and debug RLS/Edge logs.
  - 🚫 **Avoid fallback**: Do not paste ad-hoc DDL in the web dashboard and let local migrations drift out of sync.
  - 💻 **Quickstart**: `npx -y @supabase/mcp-server-supabase@latest`
  </details>
- 🐳 **[Docker MCP Gateway](https://github.com/docker/mcp-gateway)** `🏛️ Official · Docker` · `★ 1.7k` · `mcp-server` · `🔀 +dev-infra, agent-ops` — Official Docker CLI plugin & MCP Gateway running MCP servers inside isolated containers with centralized secrets
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to run multiple third-party MCP servers inside isolated Docker containers with centralized secret management.
  - 🚫 **Avoid fallback**: Do not run untrusted MCP servers directly on your host with plaintext production secrets.
  - 💻 **Quickstart**: `docker mcp gateway run`
  </details>
- 🏗️ **[Terraform Official MCP](https://github.com/hashicorp/terraform-mcp-server)** `🏛️ Official · HashiCorp` · `★ 1.6k` · `mcp-server` · `🔀 +dev-infra` — Official HashiCorp Terraform MCP server querying live Registry provider docs, modules, and HCP workspaces
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when writing Terraform HCL so agents pull exact up-to-date provider arguments and official modules.
  - 🚫 **Avoid fallback**: Do not hallucinate deprecated Terraform provider arguments from stale LLM training data.
  - 💻 **Quickstart**: `docker run -i --rm hashicorp/terraform-mcp-server`
  </details>
- 🟡 **[ClickHouse Official MCP](https://github.com/ClickHouse/mcp-clickhouse)** `🏛️ Official · ClickHouse` · `★ 933` · `mcp-server` · `🔀 +data-docs` — Official ClickHouse MCP server for fast read-only OLAP queries over billion-row event and log tables
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for rapid OLAP aggregations and anomaly drill-downs over massive ClickHouse event/log tables.
  - 🚫 **Avoid fallback**: Do not export millions of raw event rows into local Pandas memory when ClickHouse aggregates them in milliseconds.
  - 💻 **Quickstart**: `uvx mcp-clickhouse`
  </details>
- 🌿 **[Neon Serverless Postgres MCP](https://github.com/neondatabase/mcp-server-neon)** `🏛️ Official · Neon` · `★ 674` · `mcp-server` · `🔀 +agent-ops` — Official Neon Serverless Postgres MCP supporting instant copy-on-write database branching for safe migrations
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to let agents test risky SQL migrations on an instant copy-on-write Postgres branch before touching production.
  - 🚫 **Avoid fallback**: Do not run agent-generated ALTER TABLE migrations directly on production without branch testing.
  - 💻 **Quickstart**: `npx -y @neondatabase/mcp-server-neon`
  </details>
- 🟥 **[Redis Official MCP](https://github.com/redis/mcp-redis)** `🏛️ Official · Redis` · `★ 650` · `mcp-server` · `🔀 +agent-ops` — Official Redis MCP server for inspecting and managing caches, Streams, JSON documents, and vector indexes
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to inspect cache TTLs, debug Redis Streams/queues, and query Redis JSON/vector indexes.
  - 🚫 **Avoid fallback**: Do not run blocking `KEYS *` commands on production Redis instances.
  - 💻 **Quickstart**: `uvx --from redis-mcp-server@latest redis-mcp-server`
  </details>
- 🧱 **[dbt Official MCP](https://github.com/dbt-labs/dbt-mcp)** `🏛️ Official · dbt Labs` · `★ 626` · `mcp-server` · `🔀 +data-docs, office-biz` — Official dbt MCP server exposing warehouse lineage, Semantic Layer metrics, and dbt model commands
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when enterprise metrics live in dbt so agents query canonical Semantic Layer definitions and verify lineage.
  - 🚫 **Avoid fallback**: Do not let agents invent inconsistent ad-hoc SQL metric definitions bypassing your dbt Semantic Layer.
  - 💻 **Quickstart**: `uvx dbt-mcp`
  </details>
- 🛡️ **[Trivy](https://github.com/aquasecurity/trivy)** `🏛️ Official · Aqua Security` · `★ 40.6k` · `cli` · `🔀 +sec-qa, dev-infra` — All-in-one security scanner for container images, dependency CVEs, IaC misconfigurations, secrets, and SBOMs
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use in CI/CD or before release to scan containers, lockfiles, Terraform/K8s IaC, and generate SBOMs.
  - 🚫 **Avoid fallback**: Do not manually audit hundreds of transitive dependencies for CVEs when Trivy scans them in seconds.
  - 💻 **Quickstart**: `trivy fs --severity HIGH,CRITICAL .`
  </details>
- ⚡ **[Grafana k6](https://github.com/grafana/k6)** `🏛️ Official · Grafana Labs` · `★ 32.6k` · `cli` · `🔀 +sec-qa, dev-infra` — Developer-friendly load and stress testing tool scripted in JavaScript and powered by a high-concurrency Go engine
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to benchmark API QPS/P99 latency under load and enforce performance thresholds in CI.
  - 🚫 **Avoid fallback**: Do not use clunky XML test plans or single-threaded Python loops to simulate real high-concurrency load.
  - 💻 **Quickstart**: `k6 run --vus 50 --duration 30s script.js`
  </details>
- 🔎 **[Grype](https://github.com/anchore/grype)** `🏛️ Official · Anchore` · `★ 13.5k` · `cli` · `🔀 +sec-qa` — Fast vulnerability scanner for container images, filesystems, and CycloneDX/SPDX SBOM inventories
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use alongside SBOM inventories to audit software supply-chain vulnerabilities across containers and filesystems.
  - 🚫 **Avoid fallback**: Do not scramble manually across repos during a zero-day CVE when SBOM + Grype answers in seconds.
  - 💻 **Quickstart**: `grype dir:.`
  </details>
- ✅ **[Checkov](https://github.com/bridgecrewio/checkov)** `🏛️ Official · Bridgecrew / Prisma` · `★ 9.2k` · `cli` · `🔀 +sec-qa` — Static IaC security & compliance scanner for Terraform, Kubernetes, Dockerfile, Helm, and CloudFormation
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use before cloud deployment to catch public S3 buckets, privileged containers, and unencrypted volumes.
  - 🚫 **Avoid fallback**: Do not wait for post-deployment cloud alerts when Checkov catches IaC misconfigurations at PR time.
  - 💻 **Quickstart**: `pip install checkov && checkov -d .`
  </details>
- 🧬 **[Mem0](https://github.com/mem0ai/mem0)** `🏛️ Official · Mem0` · `★ 70.6k` · `framework` · `🔀 +agent-ops` — 70k-star drop-in memory layer for AI agents automating extraction, conflict resolution, and retrieval of user/session memory
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when building multi-user AI apps or assistants needing automated fact extraction, deduplication, and memory updates.
  - 🚫 **Avoid fallback**: Do not stuff hundreds of raw historical chat transcripts into every system prompt instead of distilled memory.
  - 💻 **Quickstart**: `pip install mem0ai`
  </details>
- 🕸️ **[Graphiti (Temporal Knowledge Graph)](https://github.com/getzep/graphiti)** `🏛️ Official · Zep` · `★ 33.6k` · `framework` · `🔀 +agent-ops, data-docs` — Real-time temporal knowledge-graph engine for agents tracking evolving entities, relationships, and bi-temporal validity
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when enterprise facts change over time and agents must reason accurately over temporal state transitions.
  - 🚫 **Avoid fallback**: Do not rely on timeless vector chunks alone for evolving facts where stale and current states collide.
  - 💻 **Quickstart**: `pip install graphiti-core`
  </details>
- 🔀 **[LiteLLM AI Gateway](https://github.com/BerriAI/litellm)** `🏛️ Official · BerriAI` · `★ 65.2k` · `platform` · `🔀 +agent-ops` — 65k-star unified LLM gateway & SDK routing 100+ providers behind one API with automatic fallbacks, rate limits, and spend caps
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use in production agent backends for multi-provider routing, automatic outage fallbacks, and per-key budget enforcement.
  - 🚫 **Avoid fallback**: Do not scatter incompatible vendor SDKs across business code without centralized fallback and spend guardrails.
  - 💻 **Quickstart**: `pip install 'litellm[proxy]' && litellm --port 4000`
  </details>

#### 🌱 Community-Created Skills, Plugins & Engines

- ☸️ **[Kubernetes MCP Server](https://github.com/Flux159/mcp-server-kubernetes)** `🌱 Community · @Flux159` · `★ 1.6k` · `mcp-server` · `🔀 +dev-infra` — MCP server for Kubernetes cluster diagnostics, pod logs, events, resource inspection, and Helm operations
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to diagnose CrashLoopBackOff, OOMKilled pods, events, and Helm releases via structured K8s tools.
  - 🚫 **Avoid fallback**: Do not run blind destructive kubectl commands before inspecting pod events, logs, and rollout state.
  - 💻 **Quickstart**: `npx -y mcp-server-kubernetes`
  </details>

### 🎨 Visual Design, Generative Media & Diagrams (`design-creative` · 17 — 🏛️ Official 14 / 🌱 Community 3)

_Design-to-code Figma context extraction, open-source UI prototyping (Penpot), node-based diffusion image workflows (ComfyUI), background removal (Rembg), vector/SVG optimization (SVGO), interactive animations (Rive), and diagram-as-code (Excalidraw/Mermaid)._

#### 🏛️ Official & Core Upstream

- 🎞️ **[FFmpeg](https://github.com/FFmpeg/FFmpeg)** `🏛️ Official · FFmpeg Project` · `★ 69.7k` · `cli` · `🔀 +web-av, agent-ops` — Automate audio/video transcoding, lossless muxing, filtergraphs, frame extraction, and multi-track mixing
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for batch encoding, format conversion, audio/video muxing, subtitle burn-in, and server-side media pipelines.
  - 🚫 **Avoid fallback**: Do not decode and rewrite video frames in pure Python loops for standard transcoding, trimming, or audio sync.
  - 💻 **Quickstart**: `ffmpeg -i input.mp4 -c:v libx264 -crf 20 -c:a aac output.mp4`
  </details>
- 🔪 **[Sharp (libvips)](https://github.com/lovell/sharp)** `🏛️ Official · Lovell Fuller / libvips` · `★ 32.9k` · `library` · `🔀 +web-av, dev-infra` — High-speed Node.js image processing powered by libvips for WebP/AVIF resizing, cropping, and compositing
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use in Node.js/TypeScript backends or build pipelines for high-throughput thumbnailing and AVIF/WebP conversion.
  - 🚫 **Avoid fallback**: Do not use pure-JS pixel decoders or browser canvas polyfills for high-throughput Node.js image pipelines.
  - 💻 **Quickstart**: `npm install sharp`
  </details>
- 📄 **[Typst](https://github.com/typst/typst)** `🏛️ Official · Typst GmbH` · `★ 57.9k` · `cli` · `🔀 +data-docs, web-av, office-biz, research-pkm` — Modern Rust programmable typesetting system compiling publication-grade PDFs, math, and reports in milliseconds
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when agents generate publication-grade PDFs, technical specs, or math-heavy reports with millisecond compile times.
  - 🚫 **Avoid fallback**: Do not fight brittle multi-pass LaTeX package conflicts or sloppy browser print-to-PDF dumps for clean reports.
  - 💻 **Quickstart**: `typst compile report.typ report.pdf`
  </details>
- 🎨 **[ComfyUI](https://github.com/Comfy-Org/ComfyUI)** `🏛️ Official · Comfy Org` · `★ 151.7k` · `engine` · `🔀 +web-av` — Modular node-graph diffusion engine and headless API for Flux, SDXL, ControlNet, and video generation
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for reproducible local image/video generation pipelines with ControlNet, LoRAs, and headless API execution.
  - 🚫 **Avoid fallback**: Do not rely on unreproducible manual prompt roulette for batch visual assets needing ControlNet consistency.
  - 💻 **Quickstart**: `python main.py --listen 0.0.0.0 --port 8188`
  </details>
- ✏️ **[Excalidraw](https://github.com/excalidraw/excalidraw)** `🏛️ Official · Excalidraw` · `★ 137.6k` · `app` · `🔀 +office-biz` — Open-source hand-drawn virtual whiteboard with clean JSON schema for programmatic architecture diagrams
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for clean, editable hand-drawn system architecture diagrams and quick product wireframes.
  - 🚫 **Avoid fallback**: Do not deliver ugly ASCII box art for stakeholder architecture reviews when Excalidraw JSON/SVG works cleanly.
  - 💻 **Quickstart**: `https://excalidraw.com / npm install @excalidraw/excalidraw`
  </details>
- 📐 **[Penpot](https://github.com/penpot/penpot)** `🏛️ Official · Penpot` · `★ 63.6k` · `platform` · `🔀 +web-av` — Open-source UI/UX design & prototyping platform built natively on open SVG and CSS Grid/Flexbox standards
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for self-hosted design systems exporting native SVG, Design Tokens, and real CSS Grid/Flexbox specs.
  - 🚫 **Avoid fallback**: Do not hand off flat PNG mockups forcing developers to eyeball spacing when structured SVG/CSS specs exist.
  - 💻 **Quickstart**: `docker compose up -d # https://github.com/penpot/penpot`
  </details>
- ✂️ **[Rembg](https://github.com/danielgatis/rembg)** `🏛️ Official · Daniel Gatis` · `★ 26.2k` · `cli` · `🔀 +web-av` — One-line CLI and Python library for high-precision batch image background removal to transparent PNG
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for automated, high-precision batch background removal on product photos, sprites, and portraits.
  - 🚫 **Avoid fallback**: Do not use crude RGB threshold masking for hair or complex edges when neural matting (Rembg) is one command.
  - 💻 **Quickstart**: `pip install 'rembg[cli]' && rembg i input.png output.png`
  </details>
- 🗜️ **[SVGO](https://github.com/svg/svgo)** `🏛️ Official · SVG Team` · `★ 22.9k` · `cli` · `🔀 +web-av` — Node.js CLI and library for stripping metadata and aggressively optimizing SVG vector files
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to strip editor bloat, resolve ID collisions, and shrink SVG assets by 50–80% before shipping to web.
  - 🚫 **Avoid fallback**: Do not inline bloated raw editor-exported SVGs directly into production web bundles.
  - 💻 **Quickstart**: `npx svgo -f ./icons -o ./icons-min`
  </details>
- 🧜 **[Mermaid CLI (mmdc)](https://github.com/mermaid-js/mermaid-cli)** `🏛️ Official · Mermaid` · `★ 5.2k` · `cli` · `🔀 +data-docs, office-biz` — Official headless CLI rendering Mermaid text diagrams into crisp SVG, PNG, or PDF assets
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to render version-controlled flowcharts, sequence diagrams, ERDs, and Gantt charts into crisp SVG/PNG.
  - 🚫 **Avoid fallback**: Do not manually drag flowchart boxes in slide editors when code-driven Mermaid diagrams render cleanly.
  - 💻 **Quickstart**: `npx -p @mermaid-js/mermaid-cli mmdc -i diagram.mmd -o diagram.svg`
  </details>
- ✨ **[Rive Runtime (Web/App)](https://github.com/rive-app/rive-wasm)** `🏛️ Official · Rive` · `★ 1.1k` · `library` · `🔀 +web-av, mobile-desktop` — Tiny-footprint interactive state-machine vector animation runtime for web, iOS, Android, and Flutter
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for lightweight interactive state-machine animations that react in real time to user inputs.
  - 🚫 **Avoid fallback**: Do not ship multi-megabyte GIFs or static video loops for interactive UI animations.
  - 💻 **Quickstart**: `npm install @rive-app/canvas`
  </details>
- 🏛️ **[Anthropic Official Skills Suite](https://github.com/anthropics/skills)** `🏛️ Official · Anthropic` · `★ 208.8k` · `skill` · `🔀 +agent-ops, office-biz` — Anthropic's official 208k-star skills suite for production `.docx`/`.pptx`/`.xlsx`/`.pdf` files, frontend design, and MCP building
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for polished native Office/PDF deliverables, distinctive non-generic web UIs, and well-structured MCP server authoring.
  - 🚫 **Avoid fallback**: Do not ship unstyled text dumps as business documents or generic purple-gradient AI landing pages.
  - 💻 **Quickstart**: `npx skills add anthropics/skills`
  </details>
- ▲ **[Vercel Official React & Design Skills](https://github.com/vercel-labs/agent-skills)** `🏛️ Official · Vercel Labs` · `★ 36.0k` · `skill` · `🔀 +web-av` — Vercel's official skills encoding 70+ React/Next.js performance rules, clean composition patterns, and Web Design Guidelines
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use on React and Next.js apps to prevent request waterfalls, bundle bloat, boolean-prop sprawl, and accessibility bugs.
  - 🚫 **Avoid fallback**: Do not write serial client-side fetch waterfalls or brittle 15-boolean-prop components in React/Next.js.
  - 💻 **Quickstart**: `npx skills add vercel-labs/agent-skills`
  </details>
- 📙 **[python-pptx](https://github.com/scanny/python-pptx)** `🏛️ Official · Steve Canny` · `★ 3.6k` · `library` · `🔀 +office-biz` — Canonical Python library for programmatic OpenXML PowerPoint (.pptx) decks, master layouts, shapes, and editable native charts
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to generate or update editable `.pptx` presentations with real native charts, tables, and master slide layouts.
  - 🚫 **Avoid fallback**: Do not flatten slide text and charts into uneditable raster images inside `.pptx` deliverables.
  - 💻 **Quickstart**: `pip install python-pptx`
  </details>
- 🖥️ **[Slidev](https://github.com/slidevjs/slidev)** `🏛️ Official · Slidev` · `★ 49.9k` · `framework` · `🔀 +office-biz, web-av` — 50k-star Markdown-based presentation framework for developers with live code walkthroughs, Shiki highlighting, and PDF/PPTX export
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for technical talks, architecture reviews, and animated code-walkthrough decks authored cleanly in Markdown.
  - 🚫 **Avoid fallback**: Do not paste blurry code screenshots into traditional slide tools for technical presentations.
  - 💻 **Quickstart**: `npm init slidev@latest`
  </details>

#### 🌱 Community-Created Skills, Plugins & Engines

- 🎯 **[Framelink Figma MCP](https://github.com/GLips/Figma-Context-MCP)** `🌱 Community · @GLips` · `★ 16.5k` · `mcp-server` · `🔀 +web-av, agent-ops` — MCP server distilling Figma design files into clean layout trees, typography, and color tokens for coding agents
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for high-fidelity design-to-code from Figma links so agents read exact layout, spacing, and tokens.
  - 🚫 **Avoid fallback**: Do not rely solely on a blurry screenshot for pixel-accurate UI implementation when Figma MCP gives exact specs.
  - 💻 **Quickstart**: `npx -y figma-developer-mcp --figma-api-key=YOUR_KEY --stdio`
  </details>
- ✨ **[UI/UX Pro Max Skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)** `🌱 Community · NextLevelBuilder` · `★ 164.7k` · `skill` · `🔀 +web-av` — 164k-star design intelligence skill supplying curated industry palettes, typography scales, UX rules, and anti-generic-UI checks
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when building greenfield web/mobile UIs without a designer so agents apply cohesive typography, contrast, and industry palettes.
  - 🚫 **Avoid fallback**: Do not let coding agents improvise clashing neon colors, inconsistent spacing, and cookie-cutter AI cards.
  - 💻 **Quickstart**: `npx skills add nextlevelbuilder/ui-ux-pro-max-skill`
  </details>
- 🎞️ **[PPTAgent](https://github.com/icip-cas/PPTAgent)** `🌱 Community · ICIP-CAS` · `★ 5.3k` · `framework` · `🔀 +office-biz, agent-ops` — Two-stage reflective agentic framework turning long documents/papers into structured, visually critiqued `.pptx` presentations
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to convert long reports or papers into structured `.pptx` decks with automated layout reference and visual self-critique.
  - 🚫 **Avoid fallback**: Do not cram 800 words of unformatted bullets onto a slide without layout hierarchy and overflow inspection.
  - 💻 **Quickstart**: `https://github.com/icip-cas/PPTAgent`
  </details>

### 🔒 Security Auditing, Load Testing & QA Gates (`sec-qa` · 14 — 🏛️ Official 14 / 🌱 Community 0)

_Static application security testing (Semgrep), secret scanning (Gitleaks), container/SBOM/IaC vulnerability scanners (Trivy, Grype, Checkov), DAST/template pentesting (Nuclei, OWASP ZAP), and programmable load/stress testing (k6, Locust)._

#### 🏛️ Official & Core Upstream

- 🎭 **[Playwright](https://github.com/microsoft/playwright)** `🏛️ Official · Microsoft` · `★ 102.7k` · `cli` · `🔀 +dev-infra, web-av` — Cross-browser automation and E2E testing framework with auto-waiting, network interception, and trace viewer
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for reliable browser E2E testing, rendered UI screenshot verification, authenticated flows, and network mocking.
  - 🚫 **Avoid fallback**: Do not write flaky sleep-riddled Selenium scripts or curl-scrape JS-hydrated SPAs.
  - 💻 **Quickstart**: `npx playwright install chromium && npx playwright test`
  </details>
- 🎼 **[Maestro](https://github.com/mobile-dev-inc/Maestro)** `🏛️ Official · Mobile.dev` · `★ 16.8k` · `cli` · `🔀 +mobile-desktop` — Declarative YAML-based mobile (iOS/Android) and web E2E UI automation framework resistant to flakiness
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for clean, flake-resistant declarative YAML E2E flows that agents can easily author and run on iOS/Android.
  - 🚫 **Avoid fallback**: Do not write brittle sleep-heavy Appium scripts when declarative Maestro flows handle UI settling natively.
  - 💻 **Quickstart**: `curl -Ls 'https://get.maestro.mobile.dev' | bash && maestro test flow.yaml`
  </details>
- 🛡️ **[Trivy](https://github.com/aquasecurity/trivy)** `🏛️ Official · Aqua Security` · `★ 40.6k` · `cli` · `🔀 +db-cloud, dev-infra` — All-in-one security scanner for container images, dependency CVEs, IaC misconfigurations, secrets, and SBOMs
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use in CI/CD or before release to scan containers, lockfiles, Terraform/K8s IaC, and generate SBOMs.
  - 🚫 **Avoid fallback**: Do not manually audit hundreds of transitive dependencies for CVEs when Trivy scans them in seconds.
  - 💻 **Quickstart**: `trivy fs --severity HIGH,CRITICAL .`
  </details>
- ☢️ **[Nuclei](https://github.com/projectdiscovery/nuclei)** `🏛️ Official · ProjectDiscovery` · `★ 33.8k` · `cli` · `🔀 +dev-infra` — Fast, template-driven vulnerability and misconfiguration scanner backed by thousands of community YAML templates
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use on authorized staging/production targets to verify security headers, misconfigurations, and CVE fixes.
  - 🚫 **Avoid fallback**: Do not hand-code ad-hoc curl probes for standard misconfigurations (and only scan authorized targets).
  - 💻 **Quickstart**: `nuclei -u https://staging.example.com -severity medium,high,critical`
  </details>
- ⚡ **[Grafana k6](https://github.com/grafana/k6)** `🏛️ Official · Grafana Labs` · `★ 32.6k` · `cli` · `🔀 +dev-infra, db-cloud` — Developer-friendly load and stress testing tool scripted in JavaScript and powered by a high-concurrency Go engine
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to benchmark API QPS/P99 latency under load and enforce performance thresholds in CI.
  - 🚫 **Avoid fallback**: Do not use clunky XML test plans or single-threaded Python loops to simulate real high-concurrency load.
  - 💻 **Quickstart**: `k6 run --vus 50 --duration 30s script.js`
  </details>
- 🔑 **[Gitleaks](https://github.com/gitleaks/gitleaks)** `🏛️ Official · Gitleaks` · `★ 31.9k` · `cli` · `🔀 +dev-infra` — Fast secret scanner for detecting hardcoded API keys, tokens, and credentials in Git repos and pre-commit hooks
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use as a pre-commit hook and CI gate to block accidental commits of API keys, tokens, or private keys.
  - 🚫 **Avoid fallback**: Do not rely on eyeball code review or naive grep patterns to prevent credential leaks in Git history.
  - 💻 **Quickstart**: `gitleaks detect --source . --verbose`
  </details>
- 🦗 **[Locust](https://github.com/locustio/locust)** `🏛️ Official · Locust` · `★ 28.4k` · `framework` · `🔀 +dev-infra` — Scalable open-source load testing framework defining realistic stateful user journeys in plain Python
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when load tests require complex stateful user journeys, Python libraries, or distributed worker scaling.
  - 🚫 **Avoid fallback**: Do not benchmark only a static GET health endpoint when real traffic follows stateful multi-step flows.
  - 💻 **Quickstart**: `pip install locust && locust -f locustfile.py`
  </details>
- 🔍 **[Semgrep](https://github.com/semgrep/semgrep)** `🏛️ Official · Semgrep` · `★ 18.4k` · `cli` · `🔀 +dev-infra` — Fast, semantic static analysis (SAST) engine supporting 30+ languages for security bugs and custom rules
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to catch SQLi, XSS, SSRF, auth bypasses, and unsafe patterns in human or AI-generated code.
  - 🚫 **Avoid fallback**: Do not use regex scripts for security code auditing when semantic AST/taint analysis catches real bugs.
  - 💻 **Quickstart**: `pip install semgrep && semgrep --config auto`
  </details>
- 🕸️ **[OWASP ZAP](https://github.com/zaproxy/zaproxy)** `🏛️ Official · OWASP / Checkmarx` · `★ 16.5k` · `cli` — World's most widely used open-source Dynamic Application Security Testing (DAST) scanner for web apps & APIs
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for automated black-box OWASP Top 10 baseline and OpenAPI security scans against staging apps.
  - 🚫 **Avoid fallback**: Do not skip runtime DAST checks for headers, cookies, and CORS just because static analysis passed.
  - 💻 **Quickstart**: `docker run -t ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t https://staging.example.com`
  </details>
- 🔎 **[Grype](https://github.com/anchore/grype)** `🏛️ Official · Anchore` · `★ 13.5k` · `cli` · `🔀 +db-cloud` — Fast vulnerability scanner for container images, filesystems, and CycloneDX/SPDX SBOM inventories
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use alongside SBOM inventories to audit software supply-chain vulnerabilities across containers and filesystems.
  - 🚫 **Avoid fallback**: Do not scramble manually across repos during a zero-day CVE when SBOM + Grype answers in seconds.
  - 💻 **Quickstart**: `grype dir:.`
  </details>
- ✅ **[Checkov](https://github.com/bridgecrewio/checkov)** `🏛️ Official · Bridgecrew / Prisma` · `★ 9.2k` · `cli` · `🔀 +db-cloud` — Static IaC security & compliance scanner for Terraform, Kubernetes, Dockerfile, Helm, and CloudFormation
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use before cloud deployment to catch public S3 buckets, privileged containers, and unencrypted volumes.
  - 🚫 **Avoid fallback**: Do not wait for post-deployment cloud alerts when Checkov catches IaC misconfigurations at PR time.
  - 💻 **Quickstart**: `pip install checkov && checkov -d .`
  </details>
- 🧪 **[Wokwi CLI](https://github.com/wokwi/wokwi-cli)** `🏛️ Official · Wokwi` · `★ 78` · `cli` · `🔀 +hw-robotics` — Headless MCU & electronics circuit simulator CLI for running ESP32/Arduino/RP2040 firmware tests in CI without hardware
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to run compiled ESP32/Arduino/RP2040 firmware against simulated sensors in CI without physical boards.
  - 🚫 **Avoid fallback**: Do not mentally dry-run embedded firmware pin/UART logic when Wokwi CLI simulates real binaries in CI.
  - 💻 **Quickstart**: `wokwi-cli --timeout 10000 --expect-text 'READY' .`
  </details>
- 🛡️ **[Trail of Bits Security Skills](https://github.com/trailofbits/skills)** `🏛️ Official · Trail of Bits` · `★ 9.0k` · `skill` · `🔀 +agent-ops` — Official Trail of Bits security research skills for vulnerability auditing, CodeQL/Semgrep variant analysis, and fuzzing
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for rigorous security code reviews, hunting bug variants across a codebase, and guided fuzzing/static analysis.
  - 🚫 **Avoid fallback**: Do not rely on vague generic LLM 'check for security bugs' prompts instead of structured audit workflows.
  - 💻 **Quickstart**: `npx skills add trailofbits/skills`
  </details>
- 🧪 **[Promptfoo](https://github.com/promptfoo/promptfoo)** `🏛️ Official · Promptfoo` · `★ 28.5k` · `cli` · `🔀 +agent-ops` — 28k-star CLI-first evaluation and AI red-teaming suite testing prompts, RAG, and agents for regressions, jailbreaks, and PII leaks
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use in CI before shipping customer-facing agents to catch quality regressions, prompt injections, and unauthorized tool calls.
  - 🚫 **Avoid fallback**: Do not ship prompt or model changes on gut-feel manual spot checks without automated regression and red-team suites.
  - 💻 **Quickstart**: `npx promptfoo@latest init && npx promptfoo@latest eval`
  </details>

### 🤖 Hardware, PCB, Embedded & Robotics Sim (`hw-robotics` · 13 — 🏛️ Official 10 / 🌱 Community 3)

_Electronic schematic & PCB layout automation (KiCad + KiCAD MCP), MCU firmware toolchains (PlatformIO, ESP-IDF, Wokwi CI), robotics middleware (ROS 2 + ROS MCP), physics simulation (MuJoCo, Isaac Lab), and embodied AI datasets/policies (LeRobot)._

#### 🏛️ Official & Core Upstream

- 📐 **[OpenSCAD](https://github.com/openscad/openscad)** `🏛️ Official · OpenSCAD Project` · `★ 10.9k` · `cli` · `🔀 +3d-game, dev-infra` — Script-only declarative solid 3D CAD compiler for parametric STL/3MF/DXF parts via headless CLI
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when leveraging mature .scad libraries (e.g., BOSL2 threads/gears) or batch-compiling parametric STL variants.
  - 🚫 **Avoid fallback**: Do not approximate millimeter-accurate threads or parametric enclosures by manually nudging polygon meshes.
  - 💻 **Quickstart**: `openscad -o part.stl -D 'width=40' model.scad`
  </details>
- 🤗 **[LeRobot](https://github.com/huggingface/lerobot)** `🏛️ Official · Hugging Face` · `★ 29.5k` · `framework` · `🔀 +agent-ops` — Hugging Face's open-source robotics & embodied AI framework for datasets, imitation/RL policies, and real hardware
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for embodied AI research, teleoperation datasets, and training/deploying imitation policies on real robots.
  - 🚫 **Avoid fallback**: Do not hand-roll incompatible robotics dataset loaders and training loops when LeRobot standardizes them.
  - 💻 **Quickstart**: `pip install lerobot`
  </details>
- 📡 **[ESP-IDF](https://github.com/espressif/esp-idf)** `🏛️ Official · Espressif` · `★ 19.8k` · `sdk` — Espressif's official IoT development framework for ESP32 chips with FreeRTOS, Wi-Fi/BLE, and CMake CLI
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for production ESP32 firmware requiring FreeRTOS control, Wi-Fi/BLE/Matter stacks, and OTA partitions.
  - 🚫 **Avoid fallback**: Do not rely on blocking toy Arduino sketches for production multi-tasking ESP32 firmware.
  - 💻 **Quickstart**: `idf.py build flash monitor`
  </details>
- 🦾 **[MuJoCo](https://github.com/google-deepmind/mujoco)** `🏛️ Official · Google DeepMind` · `★ 19.1k` · `engine` · `🔀 +3d-game, quant-science` — Google DeepMind's high-precision multi-joint contact dynamics physics simulator for robotics and biomechanics
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for accurate multi-joint contact physics, robotic manipulation, locomotion RL, and biomechanics.
  - 🚫 **Avoid fallback**: Do not substitute approximate game-engine physics when accurate contact forces and joint dynamics matter.
  - 💻 **Quickstart**: `pip install mujoco`
  </details>
- 👽 **[PlatformIO Core](https://github.com/platformio/platformio-core)** `🏛️ Official · PlatformIO` · `★ 9.7k` · `cli` · `🔀 +dev-infra` — Cross-platform embedded build system, library manager, and unit-testing CLI supporting 1,000+ MCU boards
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use so coding agents can reproducibly compile, unit-test, and flash embedded firmware via pure CLI.
  - 🚫 **Avoid fallback**: Do not rely on click-only legacy embedded IDEs with unpinned global libraries when PlatformIO is CLI-native.
  - 💻 **Quickstart**: `pip install platformio && pio run -t upload`
  </details>
- 🤖 **[NVIDIA Isaac Lab](https://github.com/isaac-sim/IsaacLab)** `🏛️ Official · NVIDIA / Isaac Sim` · `★ 8.9k` · `framework` · `🔀 +3d-game` — GPU-accelerated massively parallel physics simulation framework for robot learning and Sim2Real transfer
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when training robot RL policies across thousands of parallel GPU-simulated environments for Sim2Real.
  - 🚫 **Avoid fallback**: Do not run billion-step whole-body locomotion RL on single-threaded CPU simulators.
  - 💻 **Quickstart**: `https://github.com/isaac-sim/IsaacLab`
  </details>
- ⚙️ **[ROS 2](https://github.com/ros2/ros2)** `🏛️ Official · Open Robotics` · `★ 6.5k` · `framework` — Industry-standard Robot Operating System middleware with DDS messaging, SLAM, Nav2, and MoveIt ecosystems
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for multi-sensor robotic systems needing DDS pub/sub, TF transforms, SLAM, Nav2, and MoveIt.
  - 🚫 **Avoid fallback**: Do not hand-roll raw socket protocols and coordinate transform trees when ROS 2 provides battle-tested DDS/TF.
  - 💻 **Quickstart**: `ros2 topic list && colcon build`
  </details>
- 🎛️ **[KiCad (kicad-cli)](https://github.com/KiCad/kicad-source-mirror)** `🏛️ Official · KiCad` · `★ 3.3k` · `cli` · `🔀 +3d-game` — Open-source professional EDA suite with headless `kicad-cli` for automated Gerber, STEP 3D, PDF, and BOM exports
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for schematic/PCB design and headless CI exports of Gerbers, 3D STEP assemblies, BOMs, and ERC/DRC reports.
  - 🚫 **Avoid fallback**: Do not manually click through fabrication export dialogs when `kicad-cli` automates reproducible Gerber/BOM outputs.
  - 💻 **Quickstart**: `kicad-cli pcb export gerbers board.kicad_pcb -o ./gerbers`
  </details>
- 🧪 **[Wokwi CLI](https://github.com/wokwi/wokwi-cli)** `🏛️ Official · Wokwi` · `★ 78` · `cli` · `🔀 +sec-qa` — Headless MCU & electronics circuit simulator CLI for running ESP32/Arduino/RP2040 firmware tests in CI without hardware
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to run compiled ESP32/Arduino/RP2040 firmware against simulated sensors in CI without physical boards.
  - 🚫 **Avoid fallback**: Do not mentally dry-run embedded firmware pin/UART logic when Wokwi CLI simulates real binaries in CI.
  - 💻 **Quickstart**: `wokwi-cli --timeout 10000 --expect-text 'READY' .`
  </details>
- 🏠 **[Home Assistant MCP](https://github.com/homeassistant-ai/ha-mcp)** `🏛️ Official · Home Assistant AI` · `★ 8.5k` · `mcp-server` · `🔀 +growth-life` — Top-starred Home Assistant MCP enabling AI agents to inspect smart-home entities, trigger devices, and author automations
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to query live smart-home sensors, control IoT entities safely, and debug or author Home Assistant automations.
  - 🚫 **Avoid fallback**: Do not guess Home Assistant entity IDs and state schemas blindly without live MCP entity inspection.
  - 💻 **Quickstart**: `uvx ha-mcp@latest`
  </details>

#### 🌱 Community-Created Skills, Plugins & Engines

- 🦀 **[Sculta](https://github.com/wrong-nebula/sculta)** `🌱 Community · @wrong-nebula` · `★ 30.3k` · `mcp` · `🔀 +3d-game, agent-ops` — ~1.7 MB pure-Rust headless 3D polyhedral & CSG modeling engine built for AI agents (CLI, WASM, and 900-token MCP server)
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use first when agents need fast parametric/CSG 3D parts, watertight GLB/3MF exports, dimensioned SVG blueprints, or zero-GPU 4-view studio PNG previews (~80x faster cold start and ~3.5x fewer tokens than headless Blender).
  - 🚫 **Avoid fallback**: Do not spin up a 953 MB headless Blender bpy stack with fragile integer vertex indices for parametric CSG modeling or quick studio previews (reserve Blender CLI for .blend scenes, rigging, and Cycles path-tracing).
  - 💻 **Quickstart**: `npx -y sculta-3d eval --strict --out part.glb --render preview.png script.sculta  # MCP: npx -y -p sculta-3d sculta-mcp`
  </details>
- 🔌 **[KiCAD MCP Server](https://github.com/mixelpixx/KiCAD-MCP-Server)** `🌱 Community · @mixelpixx` · `★ 4.0k` · `mcp-server` · `🔀 +agent-ops` — MCP server enabling AI agents to inspect/edit KiCad schematics & PCBs, check DRC rules, and export Gerbers
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to let agents inspect KiCad schematics/PCBs, verify DRC/footprints, and automate BOM/Gerber workflows.
  - 🚫 **Avoid fallback**: Do not ask LLMs to freehand raw KiCad S-expression PCB traces without MCP/KiCad DRC validation.
  - 💻 **Quickstart**: `https://github.com/mixelpixx/KiCAD-MCP-Server`
  </details>
- 🤖 **[ROS MCP Server](https://github.com/robotmcp/ros-mcp-server)** `🌱 Community · @robotmcp` · `★ 1.6k` · `mcp-server` · `🔀 +agent-ops` — Open-source MCP bridge connecting AI agents to ROS/ROS 2 topics, services, and robot actions
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to bridge LLM task planners safely to live ROS/ROS 2 topics, services, and sensor feedback.
  - 🚫 **Avoid fallback**: Do not send unchecked raw motor serial commands from an LLM without ROS safety/velocity controllers.
  - 💻 **Quickstart**: `uvx ros-mcp-server`
  </details>

### 🎓 Academic Research, Literature & Second Brain (`research-pkm` · 13 — 🏛️ Official 9 / 🌱 Community 4)

_Citation-grounded academic search (Zotero, arXiv LaTeX, PubMed/Crossref/BioMCP), layout-preserving scientific PDF translation, bioinformatics (Biopython), and local Markdown second-brain vaults (Obsidian MCP, Basic Memory)._

#### 🏛️ Official & Core Upstream

- 📑 **[Docling](https://github.com/docling-project/docling)** `🏛️ Official · IBM / LF AI (docling-project)` · `★ 72.1k` · `cli` · `🔀 +data-docs, agent-ops, office-biz` — High-accuracy document parser converting complex multi-column PDFs, scans, DOCX, and PPTX into structured Markdown/JSON
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to parse complex multi-column PDFs, scanned reports, and intricate tables into clean LLM-ready Markdown/JSON.
  - 🚫 **Avoid fallback**: Do not use naive raw text extractors that scramble multi-column layouts and destroy financial table structure.
  - 💻 **Quickstart**: `docling report.pdf --to md`
  </details>
- 📄 **[Typst](https://github.com/typst/typst)** `🏛️ Official · Typst GmbH` · `★ 57.9k` · `cli` · `🔀 +data-docs, web-av, design-creative, office-biz` — Modern Rust programmable typesetting system compiling publication-grade PDFs, math, and reports in milliseconds
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when agents generate publication-grade PDFs, technical specs, or math-heavy reports with millisecond compile times.
  - 🚫 **Avoid fallback**: Do not fight brittle multi-pass LaTeX package conflicts or sloppy browser print-to-PDF dumps for clean reports.
  - 💻 **Quickstart**: `typst compile report.typ report.pdf`
  </details>
- 🔄 **[Pandoc](https://github.com/jgm/pandoc)** `🏛️ Official · John MacFarlane` · `★ 47.3k` · `cli` · `🔀 +data-docs, dev-infra, office-biz` — Universal document converter translating seamlessly across Markdown, DOCX, LaTeX, EPUB, HTML, and CSL citations
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for multi-format document pipelines requiring TOC, footnotes, and BibTeX/CSL citation processing.
  - 🚫 **Avoid fallback**: Do not write regex scripts to convert Markdown into LaTeX or DOCX—nested lists and escaping will break.
  - 💻 **Quickstart**: `pandoc report.md -o report.docx --toc --citeproc`
  </details>
- 🔎 **[Exa Search MCP](https://github.com/exa-labs/exa-mcp-server)** `🏛️ Official · Exa` · `★ 5.3k` · `mcp-server` · `🔀 +office-biz, agent-ops, data-docs, growth-life` — Neural semantic web search, company research, and clean content extraction MCP server for agents
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for high-signal market research, finding similar companies/papers, and clean page extraction.
  - 🚫 **Avoid fallback**: Do not rely on noisy SEO search snippets for deep company or academic research.
  - 💻 **Quickstart**: `npx -y exa-mcp-server`
  </details>
- 🌐 **[Tavily Research MCP](https://github.com/tavily-ai/tavily-mcp)** `🏛️ Official · Tavily` · `★ 2.5k` · `mcp-server` · `🔀 +office-biz, agent-ops, data-docs, growth-life` — Production MCP server for real-time web search, structured URL extraction, and site crawling
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for real-time web research, pricing-page extraction, and targeted site mapping.
  - 🚫 **Avoid fallback**: Do not use fragile regex HTML scrapers to extract clean text from modern websites.
  - 💻 **Quickstart**: `npx -y tavily-mcp@latest`
  </details>
- 🧬 **[BioMCP](https://github.com/genomoncology/biomcp)** `🏛️ Official · GenomOncology` · `★ 694` · `mcp-server` · `🔀 +quant-science` — Biomedical evidence MCP querying PubMed, ClinicalTrials.gov, ClinVar, and genomic variant knowledge bases
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for biomedical research querying verified clinical trials, variant annotations, and PubMed evidence.
  - 🚫 **Avoid fallback**: Do not guess clinical trial phases or genomic variant classifications from static model weights.
  - 💻 **Quickstart**: `pip install biomcp-cli && biomcp run`
  </details>
- 🦠 **[Biopython](https://github.com/biopython/biopython)** `🏛️ Official · Biopython` · `★ 5.3k` · `library` · `🔀 +quant-science` — Canonical Python bioinformatics library for FASTA/GenBank parsing, sequence alignment, PDB 3D structures, and Entrez
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for DNA/protein sequence parsing, alignments, macromolecular PDB structures, and NCBI Entrez queries.
  - 🚫 **Avoid fallback**: Do not hand-write brittle string parsers for GenBank/PDB formats or codon translation tables.
  - 💻 **Quickstart**: `pip install biopython`
  </details>
- 🌐 **[PDFMathTranslate (pdf2zh)](https://github.com/PDFMathTranslate/PDFMathTranslate)** `🏛️ Official · PDFMathTranslate` · `★ 39.1k` · `cli` · `🔀 +data-docs, office-biz` — Layout-preserving scientific PDF translator (`pdf2zh` CLI & MCP) keeping equations, figures, tables, and bookmarks intact
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to translate academic PDFs while preserving exact mathematical typesetting, figures, and two-column layouts.
  - 🚫 **Avoid fallback**: Do not extract plain text to translate scientific PDFs and destroy formulas, vector figures, and layout.
  - 💻 **Quickstart**: `pip install pdf2zh && pdf2zh paper.pdf`
  </details>
- 🧠 **[Basic Memory MCP](https://github.com/basicmachines-co/basic-memory)** `🏛️ Official · Basic Machines` · `★ 5.0k` · `mcp-server` · `🔀 +agent-ops` — Local-first persistent agent memory MCP storing structured knowledge graphs as clean human-readable Markdown files
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for transparent, git-friendly persistent agent memory stored as local Obsidian-compatible Markdown files.
  - 🚫 **Avoid fallback**: Do not lock personal long-term project memory inside opaque cloud black boxes when local Markdown graphs fit.
  - 💻 **Quickstart**: `uvx basic-memory mcp`
  </details>

#### 🌱 Community-Created Skills, Plugins & Engines

- 📚 **[Zotero MCP](https://github.com/54yyyu/zotero-mcp)** `🌱 Community · @54yyyu` · `★ 6.5k` · `mcp-server` · `🔀 +data-docs` — Top-starred Zotero MCP connecting AI agents to your curated research library, PDF annotations, and BibTeX metadata
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for dissertations, grants, and lit reviews grounded strictly in your personal Zotero library and highlights.
  - 🚫 **Avoid fallback**: Do not let LLMs hallucinate fake paper titles, authors, or DOIs instead of querying your real Zotero corpus.
  - 💻 **Quickstart**: `pip install zotero-mcp-server && zotero-mcp`
  </details>
- 📄 **[arXiv MCP Server](https://github.com/blazickjp/arxiv-mcp-server)** `🌱 Community · @blazickjp` · `★ 3.3k` · `mcp-server` · `🔀 +data-docs` — Local arXiv MCP server reading original LaTeX paper sections (not mangled PDFs) with clean BibTeX export
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to inspect exact mathematical derivations from original arXiv LaTeX sources and export verified BibTeX.
  - 🚫 **Avoid fallback**: Do not mangle equations via naive PDF-to-text when original LaTeX sections are available on arXiv.
  - 💻 **Quickstart**: `uvx arxiv-mcp-server`
  </details>
- 🔬 **[Paper Search MCP](https://github.com/openags/paper-search-mcp)** `🌱 Community · OpenAGS` · `★ 3.3k` · `mcp-server` · `🔀 +agent-ops` — Unified academic search & PDF download MCP/CLI spanning arXiv, PubMed, bioRxiv, Semantic Scholar, and Crossref
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for cross-database academic discovery and field-level DOI/citation verification against Crossref & PubMed.
  - 🚫 **Avoid fallback**: Do not ship LLM-generated bibliography entries without verifying every DOI/PMID against live academic indexes.
  - 💻 **Quickstart**: `uvx paper-search-mcp`
  </details>
- 💎 **[Obsidian MCP](https://github.com/MarkusPfundstein/mcp-obsidian)** `🌱 Community · @MarkusPfundstein` · `★ 4.6k` · `mcp-server` · `🔀 +office-biz` — Top-starred Obsidian MCP server for searching, reading backlinks, and organizing local Markdown knowledge vaults
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when your personal knowledge base lives in an Obsidian vault and agents need grounded read/write access.
  - 🚫 **Avoid fallback**: Do not manually hunt and paste individual Markdown notes into chat every session.
  - 💻 **Quickstart**: `uvx mcp-obsidian`
  </details>

### 🚀 Growth, SEO, Content Polish & Digital Life (`growth-life` · 14 — 🏛️ Official 12 / 🌱 Community 2)

_Anti-AI-slop prose editing (Humanizer), Google Analytics & SERP/e-commerce extraction (GA4 MCP, Apify MCP), social publishing (Postiz), transactional email (Resend MCP), open-source e-signatures (Documenso), WhatsApp & Home Assistant IoT MCPs._

#### 🏛️ Official & Core Upstream

- 🔥 **[Firecrawl](https://github.com/firecrawl/firecrawl)** `🏛️ Official · Firecrawl (Mendable)` · `★ 221.2k` · `mcp` · `🔀 +dev-infra, data-docs, agent-ops` — Web crawling and scraping engine turning JS-rendered sites into clean LLM-ready Markdown and structured JSON
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to crawl docs sites or dynamic web pages into clean, low-noise Markdown or structured JSON for agents.
  - 🚫 **Avoid fallback**: Do not feed raw HTML full of navbars, scripts, and boilerplate straight into an LLM context window.
  - 💻 **Quickstart**: `npx -y firecrawl-mcp  # or self-host via docker compose`
  </details>
- ⚡ **[n8n](https://github.com/n8n-io/n8n)** `🏛️ Official · n8n` · `★ 214.4k` · `platform` · `🔀 +office-biz, agent-ops` — Self-hostable visual workflow automation engine with 400+ SaaS integrations and native AI Agent nodes
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to orchestrate event-driven or scheduled workflows across email, Slack, Notion, CRM, DBs, and LLM agents.
  - 🚫 **Avoid fallback**: Do not hand-code fragile cron scripts with ad-hoc OAuth refresh and webhook retry boilerplate.
  - 💻 **Quickstart**: `npx n8n`
  </details>
- 🤝 **[Twenty CRM](https://github.com/twentyhq/twenty)** `🏛️ Official · Twenty` · `★ 62.3k` · `platform` · `🔀 +office-biz` — Modern open-source CRM alternative to Salesforce built with clean GraphQL/REST APIs for AI automation
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for self-hosted CRM pipelines where agents programmatically sync leads, deals, and customer notes.
  - 🚫 **Avoid fallback**: Do not track multi-user sales pipelines and customer history in ad-hoc spreadsheets.
  - 💻 **Quickstart**: `docker compose up -d # https://github.com/twentyhq/twenty`
  </details>
- 🔎 **[Exa Search MCP](https://github.com/exa-labs/exa-mcp-server)** `🏛️ Official · Exa` · `★ 5.3k` · `mcp-server` · `🔀 +office-biz, agent-ops, data-docs, research-pkm` — Neural semantic web search, company research, and clean content extraction MCP server for agents
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for high-signal market research, finding similar companies/papers, and clean page extraction.
  - 🚫 **Avoid fallback**: Do not rely on noisy SEO search snippets for deep company or academic research.
  - 💻 **Quickstart**: `npx -y exa-mcp-server`
  </details>
- 🌐 **[Tavily Research MCP](https://github.com/tavily-ai/tavily-mcp)** `🏛️ Official · Tavily` · `★ 2.5k` · `mcp-server` · `🔀 +office-biz, agent-ops, data-docs, research-pkm` — Production MCP server for real-time web search, structured URL extraction, and site crawling
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for real-time web research, pricing-page extraction, and targeted site mapping.
  - 🚫 **Avoid fallback**: Do not use fragile regex HTML scrapers to extract clean text from modern websites.
  - 💻 **Quickstart**: `npx -y tavily-mcp@latest`
  </details>
- 💳 **[Stripe Agent Toolkit & MCP](https://github.com/stripe/ai)** `🏛️ Official · Stripe` · `★ 2.1k` · `mcp-server` · `🔀 +office-biz, db-cloud` — Official Stripe AI toolkit and MCP server for payments, invoices, subscriptions, and billing operations
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for SaaS billing operations, invoice generation, payment links, and subscription support.
  - 🚫 **Avoid fallback**: Do not let agents craft raw payment HTTP calls without official SDK guardrails and scoped permissions.
  - 💻 **Quickstart**: `npx -y @stripe/mcp --tools=all`
  </details>
- 🕷️ **[Apify Official MCP](https://github.com/apify/apify-mcp-server)** `🏛️ Official · Apify` · `★ 21.2k` · `mcp-server` · `🔀 +office-biz, data-docs` — Official Apify MCP exposing thousands of ready-made Actors for e-commerce, social media, Google Maps, and SERP extraction
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for structured data extraction from e-commerce sites, social platforms, Google Maps, and search results.
  - 🚫 **Avoid fallback**: Do not build brittle custom scrapers from scratch for heavily protected social or e-commerce sites.
  - 💻 **Quickstart**: `npx -y @apify/actors-mcp-server`
  </details>
- 📊 **[Google Analytics Official MCP](https://github.com/googleanalytics/google-analytics-mcp)** `🏛️ Official · Google Analytics` · `★ 4.0k` · `mcp-server` · `🔀 +office-biz` — Google's official GA4 MCP server letting agents query real property dimensions, conversion funnels, and realtime traffic
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to let agents query live GA4 traffic, acquisition channels, and conversion drop-offs directly.
  - 🚫 **Avoid fallback**: Do not manually export partial GA4 CSV snapshots when the official MCP queries exact dimensions on demand.
  - 💻 **Quickstart**: `pipx run analytics-mcp`
  </details>
- 📣 **[Postiz](https://github.com/gitroomhq/postiz-app)** `🏛️ Official · Gitroom` · `★ 43.9k` · `platform` · `🔀 +office-biz` — Open-source agent-ready social media scheduling, cross-channel publishing, and analytics platform with CLI/API
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use for programmatic multi-channel social media scheduling, draft approvals, and post performance tracking.
  - 🚫 **Avoid fallback**: Do not automate social posting via risky headless browser login hacks when official OAuth scheduling APIs exist.
  - 💻 **Quickstart**: `docker compose up -d # https://github.com/gitroomhq/postiz-app`
  </details>
- ✉️ **[Resend Official Email MCP](https://github.com/resend/resend-mcp)** `🏛️ Official · Resend` · `★ 592` · `mcp-server` · `🔀 +office-biz` — Official Resend MCP server for sending transactional/campaign emails, managing audiences, and tracking delivery
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use when agents need reliable transactional or outbound email sending with domain authentication and delivery logs.
  - 🚫 **Avoid fallback**: Do not send product or campaign emails via unauthenticated raw SMTP scripts that land straight in spam.
  - 💻 **Quickstart**: `claude mcp add --transport http resend https://mcp.resend.com/mcp`
  </details>
- 🖋️ **[Documenso](https://github.com/documenso/documenso)** `🏛️ Official · Documenso` · `★ 16.1k` · `platform` · `🔀 +office-biz` — Open-source programmable e-signature infrastructure (DocuSign alternative) with clean REST APIs and webhooks
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to programmatically populate contract templates, send legally binding e-sign requests, and track completion webhooks.
  - 🚫 **Avoid fallback**: Do not paste a flat signature PNG onto a PDF without cryptographic certificates and audit trails for real contracts.
  - 💻 **Quickstart**: `https://github.com/documenso/documenso`
  </details>
- 🏠 **[Home Assistant MCP](https://github.com/homeassistant-ai/ha-mcp)** `🏛️ Official · Home Assistant AI` · `★ 8.5k` · `mcp-server` · `🔀 +hw-robotics` — Top-starred Home Assistant MCP enabling AI agents to inspect smart-home entities, trigger devices, and author automations
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to query live smart-home sensors, control IoT entities safely, and debug or author Home Assistant automations.
  - 🚫 **Avoid fallback**: Do not guess Home Assistant entity IDs and state schemas blindly without live MCP entity inspection.
  - 💻 **Quickstart**: `uvx ha-mcp@latest`
  </details>

#### 🌱 Community-Created Skills, Plugins & Engines

- ✍️ **[Humanizer Skill](https://github.com/blader/humanizer)** `🌱 Community · @blader` · `★ 81.6k` · `skill` · `🔀 +office-biz` — 80k+ star editing skill systematically stripping unmistakable LLM writing tells, filler transitions, and robotic cadence
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use whenever drafting blogs, launch posts, essays, or external emails that must read like crisp human prose.
  - 🚫 **Avoid fallback**: Do not ship raw unedited LLM prose riddled with cliché transitions, symmetry padding, and hollow conclusions.
  - 💻 **Quickstart**: `npx skills add blader/humanizer`
  </details>
- 🟢 **[GOWA WhatsApp REST & MCP](https://github.com/aldinokemal/go-whatsapp-web-multidevice)** `🌱 Community · @aldinokemal` · `★ 5.2k` · `mcp-server` · `🔀 +office-biz` — Lightweight Go-based multi-device WhatsApp REST API, webhook bridge, and native MCP server
  <details><summary><sub>Routing Guardrails & Quickstart</sub></summary>

  - ✅ **When to use**: Use to connect AI customer-support or personal workflows with WhatsApp via native MCP and webhooks.
  - 🚫 **Avoid fallback**: Do not run heavy, flaky Selenium browser loops to maintain WhatsApp sessions.
  - 💻 **Quickstart**: `claude mcp add --transport http gowa http://localhost:3000/mcp`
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
