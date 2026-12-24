<div align="center">

<img src="./assets/hero-banner.jpg" alt="Awesome Agent Magicbox Banner" width="100%" />

<br />

# Awesome Agent Magicbox

**Drop-in vertical tool routing `SKILL.md` for AI coding agents — with explicit anti-fallback guardrails and a live visual studio for humans.**

Works with **Claude Code** · **OpenAI Codex** · **Cursor** · **Gemini CLI** · **GitHub Copilot** · **Windsurf**

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![Tools Count](https://img.shields.io/badge/Curated_Tools-290_Verified-10b981?style=flat-square)](./registry/tools.json)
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
| **3. Intra-Domain Ambiguity & Provenance** | Searching *"3D"* or *"PDF"* mixes CAD, Cycles raytracing, 3DGS, and mesh repair—and blurs official upstream tools with unvetted scripts. | **6 Disambiguation Decision Trees** + strict **`🏛️ Official` vs. `🌱 Community`** provenance tagging (`--official-only` policy flag), verified on every commit by our **32-case Zero-Keyword Routing Eval CI** (`evals/run_evals.py`). |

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

👉 **[Browse, filter by 20 real-world scenarios, sort by GitHub Stars, and test live symptom routing in the Interactive Visual Studio →](https://indomi.github.io/awesome-agent-magicbox/)** *(Full machine-readable registry: [`registry/tools.json`](./registry/tools.json))*

| Domain | Verified (`🏛️ Off / 🌱 Com`) | Top Category-King Representatives | Agent Shard |
| :--- | :---: | :--- | :---: |
| 🎬 **Web, Motion & Audio/Video** | **96** (`58` / `38`) | [React + TypeScript](https://react.dev/) ★251.4k · [yt-dlp](https://github.com/yt-dlp/yt-dlp) ★216.1k · [Flutter](https://github.com/flutter/flutter) ★181.6k | [`web-av.json`](./skills/agent-magicbox/references/registry/domains/web-av.json) |
| 🎮 **Game Dev, 3D Graphics & Spatial Engines** | **66** (`31` / `35`) | [Godot Engine CLI](https://github.com/godotengine/godot) ★122.3k · [Bevy Engine](https://github.com/bevyengine/bevy) ★50.5k · [PixiJS](https://github.com/pixijs/pixijs) ★49.1k | [`3d-game.json`](./skills/agent-magicbox/references/registry/domains/3d-game.json) |
| ⚙️ **Agent Workflows, MCP & Backend Ops** | **154** (`67` / `87`) | [Matt Pocock Engineering Skills (Grill Me / Handoff)](https://github.com/mattpocock/skills) ★349.9k · [Superpowers Workflow Skills](https://github.com/obra/superpowers) ★339.3k · [DeepSeek Harness (dsh)](https://github.com/deepseek-ai/deepseek-harness) ★296.3k | [`agent-ops.json`](./skills/agent-magicbox/references/registry/domains/agent-ops.json) |
| 📊 **Data, Search, Scientific Compute & Docs** | **54** (`41` / `13`) | [Firecrawl](https://github.com/firecrawl/firecrawl) ★221.2k · [MarkItDown](https://github.com/microsoft/markitdown) ★202.4k · [D3.js](https://github.com/d3/d3) ★114.1k | [`data-docs.json`](./skills/agent-magicbox/references/registry/domains/data-docs.json) |
| 🛠️ **Browser Automation, Sandboxes & Dev Infra** | **72** (`46` / `26`) | [Matt Pocock Engineering Skills (Grill Me / Handoff)](https://github.com/mattpocock/skills) ★349.9k · [Superpowers Workflow Skills](https://github.com/obra/superpowers) ★339.3k · [Karpathy Coding Guardrails](https://github.com/multica-ai/andrej-karpathy-skills) ★241.6k | [`dev-infra.json`](./skills/agent-magicbox/references/registry/domains/dev-infra.json) |
| 💼 **Office Automation, Knowledge & Business Ops** | **43** (`35` / `8`) | [n8n](https://github.com/n8n-io/n8n) ★214.4k · [Anthropic Official Skills Suite](https://github.com/anthropics/skills) ★208.8k · [Excalidraw](https://github.com/excalidraw/excalidraw) ★137.6k | [`office-biz.json`](./skills/agent-magicbox/references/registry/domains/office-biz.json) |
| 📈 **Quant Finance, Equity Research & Scientific Computing** | **21** (`19` / `2`) | [TradingAgents](https://github.com/TauricResearch/TradingAgents) ★126.5k · [OpenBB Platform](https://github.com/openbq-org/OpenBB) ★76.4k · [Apache ECharts](https://github.com/apache/echarts) ★68.0k | [`quant-science.json`](./skills/agent-magicbox/references/registry/domains/quant-science.json) |
| 📱 **Mobile Apps & Lightweight Desktop** | **14** (`11` / `3`) | [Flutter](https://github.com/flutter/flutter) ★181.6k · [Electron](https://github.com/electron/electron) ★124.4k · [Tauri](https://github.com/tauri-apps/tauri) ★113.7k | [`mobile-desktop.json`](./skills/agent-magicbox/references/registry/domains/mobile-desktop.json) |
| ☁️ **Databases, Backend & Cloud Infrastructure** | **26** (`25` / `1`) | [FastAPI](https://github.com/fastapi/fastapi) ★105.5k · [Mem0](https://github.com/mem0ai/mem0) ★70.6k · [LiteLLM AI Gateway](https://github.com/BerriAI/litellm) ★65.2k | [`db-cloud.json`](./skills/agent-magicbox/references/registry/domains/db-cloud.json) |
| 🎨 **Visual Design, Generative Media & Diagrams** | **24** (`16` / `8`) | [Anthropic Official Skills Suite](https://github.com/anthropics/skills) ★208.8k · [UI/UX Pro Max Skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) ★164.7k · [ComfyUI](https://github.com/Comfy-Org/ComfyUI) ★151.7k | [`design-creative.json`](./skills/agent-magicbox/references/registry/domains/design-creative.json) |
| 🔒 **Security Auditing, Load Testing & QA Gates** | **16** (`15` / `1`) | [Playwright](https://github.com/microsoft/playwright) ★102.7k · [Trivy](https://github.com/aquasecurity/trivy) ★40.6k · [Nuclei](https://github.com/projectdiscovery/nuclei) ★33.8k | [`sec-qa.json`](./skills/agent-magicbox/references/registry/domains/sec-qa.json) |
| 🤖 **Hardware, PCB, Embedded & Robotics Sim** | **13** (`10` / `3`) | [Sculta](https://github.com/wrong-nebula/sculta) ★30.3k · [LeRobot](https://github.com/huggingface/lerobot) ★29.5k · [ESP-IDF](https://github.com/espressif/esp-idf) ★19.8k | [`hw-robotics.json`](./skills/agent-magicbox/references/registry/domains/hw-robotics.json) |
| 🎓 **Academic Research, Literature & Second Brain** | **15** (`10` / `5`) | [Docling](https://github.com/docling-project/docling) ★72.1k · [Typst](https://github.com/typst/typst) ★57.9k · [Pandoc](https://github.com/jgm/pandoc) ★47.3k | [`research-pkm.json`](./skills/agent-magicbox/references/registry/domains/research-pkm.json) |
| 🚀 **Growth, SEO, Content Polish & Digital Life** | **18** (`13` / `5`) | [Firecrawl](https://github.com/firecrawl/firecrawl) ★221.2k · [n8n](https://github.com/n8n-io/n8n) ★214.4k · [MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) ★150.6k | [`growth-life.json`](./skills/agent-magicbox/references/registry/domains/growth-life.json) |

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
