<div align="center">

<img src="./assets/hero-banner.jpg" alt="Awesome Agent Magicbox Banner" width="100%" />

<br />

# Awesome Agent Magicbox

**面向 AI Coding Agent 的即插即用垂类工具路由 `SKILL.md` —— 内置显式反退化护栏，并配套人类友好的双主题可视化路由工坊。**

原生支持 **Claude Code** · **OpenAI Codex** · **Cursor** · **Gemini CLI** · **GitHub Copilot** · **Windsurf**

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![已收录工具](https://img.shields.io/badge/已验证核心工具-290_项-10b981?style=flat-square)](./registry/tools.json)
[![可视化沙盘](https://img.shields.io/badge/可视化路由工坊-暗黑_%26_纸感双主题-6366f1?style=flat-square&logo=github)](https://indomi.github.io/awesome-agent-magicbox/)
[![每日扫描](https://img.shields.io/github/actions/workflow/status/Indomi/awesome-agent-magicbox/daily-update.yml?branch=main&style=flat-square&label=Daily%20Discovery)](https://github.com/Indomi/awesome-agent-magicbox/actions/workflows/daily-update.yml)
[![零关键词路由评测 CI](https://github.com/Indomi/awesome-agent-magicbox/actions/workflows/routing-eval.yml/badge.svg)](https://github.com/Indomi/awesome-agent-magicbox/actions/workflows/routing-eval.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-f59e0b?style=flat-square)](./LICENSE)

[**🚀 10 秒安装**](#-10-秒纯净安装) · [**🌐 在线可视化路由工坊**](https://indomi.github.io/awesome-agent-magicbox/) · [**🧠 生态定位**](#-它在你的-agent-工程体系中处于哪一层) · [**🧩 全量目录**](#-工具路由目录) · [**📐 条目解剖**](#-每条路由规则包含什么)

[**English**](./README.md) · **简体中文**

</div>

---

## 🎯 为什么有限上下文内，关键词检索拿不到最合适的工具？（三大结构性盲区）

在受限的上下文窗口内，Agent 靠字面关键词 grep 极易选错工具。**`awesome-agent-magicbox`** 存在的全部价值，正是为了系统性补齐这三大盲区：

| 结构性盲区 | 纯关键词检索为何失效 | Magicbox 的工程解法 |
| :--- | :--- | :--- |
| **1. 症状 ≠ 工具名** | 用户只会描述痛点（*“20 万航线浏览器卡死”*、*“5GB CSV 内存 OOM”*、*“2 分钟接口 504 超时”*），几乎不会主动说出 `deck.gl`、`DuckDB` 或 `Celery`。 | **症状→概念扩展图 + 意图剧本**（`route.py` 与 `index.json`），仅消耗 ~400 Token 即可零关键词直达正确技术栈。 |
| **2. 隐性伴生基建缺失** | 搜“短视频”只能搜到渲染库，却漏掉逐词对齐的 `WhisperX`、防止 HTTP 阻塞的 `Redis + Celery` 或发布前瘦身的 `glTF-Transform`。 | **主从伴生共召回规则（Companion Co-Retrieval）**，在路由阶段自动补齐生产级异步队列、安全审计与压缩管线。 |
| **3. 领域内消歧与来源混杂** | 搜“3D”或“PDF”会把 CAD、光追、3DGS、网格修复混为一谈，且不区分官方上游与社区第三方脚本。 | **13 套领域消歧决策树** + 严格 **`🏛️ 官方出品` / `🌱 社区创造`** 来源标记（支持 `--official-only` 策略锁），并由 **32 条零关键词路由回归评测 CI**（`evals/run_evals.py`）每次提交自动门禁验证。 |

---

## 🧠 它在你的 Agent 工程体系中处于哪一层？

现代 Agentic Engineering 推崇用大模型最擅长理解的轻量结构化文件各司其职：

| 规范文件 | 谁来读取 | 负责定义什么 |
| :--- | :--- | :--- |
| `AGENTS.md` / `CLAUDE.md` | 编码 Agent | 当前项目的目录结构、构建命令与测试规范 |
| `DESIGN.md` | 设计 / 前端 Agent | 视觉色彩 Token、字体层级、组件质感与排版语言 |
| **`agent-magicbox` (`SKILL.md`)** | **工具路由 Agent** | **面对具体垂类任务该选用哪套专业库 / CLI / 模型 / MCP，以及严禁退化到哪些低质方案** |

没有路由护栏时，大模型极易**偷懒退化**：用 `Pillow` 逐帧画图拼视频而不调 **Remotion**、用 `pyttsx3` 机械音充当配音而不调 **Qwen3-TTS**、往地图塞几万个 DOM 节点卡死浏览器而不调 **MapLibre GL + deck.gl**，或在 HTTP 线程里同步死等长耗时渲染而不上 **Redis + Celery**。Magicbox 用渐进式分片一次性根治选型退化。

---

## 🚀 10 秒纯净安装

执行一行命令，仅将纯净的 `skills/agent-magicbox`（约 15 KB，彻底剥离网页与爬虫脚本）装入你的本地 Agent：

```bash
npx skills add Indomi/awesome-agent-magicbox
```

随后直接用自然语言向 Agent 布置跨领域任务：

> *“把这段播客 WAV 音频与文稿生成带逐词高亮卡拉 OK 字幕、自然中英双语片头旁白的 60fps 1080p 短视频。”*

| 执行阶段 | ❌ 无护栏时的常见退化 | ✅ 挂载 `agent-magicbox` 后的路由方案 |
| :--- | :--- | :--- |
| **1. 语音对齐与合成** | 粗略段落时间戳 + `espeak`/`pyttsx3` 机械音 | **WhisperX**（音素级词时间戳对齐）+ **Qwen3-TTS** |
| **2. 视频动效合成** | Python `Pillow` / `OpenCV` 循环画框写字 | **Remotion**（声明式 React 组件 + 弹簧缓动曲线） |
| **3. 压制与异步调度** | Web 接口同步阻塞跑单线程脚本 | **FFmpeg**（`libx264` 标准管线）+ **Redis + Celery** 分布式队列 |

---

## 🌟 跨领域黄金工具链组合

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>🎬 代码驱动短视频与语音工坊</h4>
      <p><code>WhisperX</code> → <code>Qwen3-TTS</code> → <code>Remotion</code> → <code>FFmpeg</code></p>
      <p><sub>从结构化 JSON 与原始录音全自动产出逐词卡点字幕、多语种拟人配音与高帧率动效成片。</sub></p>
    </td>
    <td width="50%" valign="top">
      <h4>🌍 百万级点位 3D 地理空间数字孪生</h4>
      <p><code>React + TS</code> → <code>MapLibre GL + deck.gl</code> → <code>FastAPI</code></p>
      <p><sub>在免密钥开源矢量底图上通过 GPU 图层 60fps 渲染海量轨迹、三维蜂窝热力柱与实时态势。</sub></p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h4>🧊 无头 3D 资产批处理与游戏 CI 管线</h4>
      <p><code>Blender CLI</code> → <code>Python + NumPy/SciPy</code> → <code>Unity CLI</code></p>
      <p><sub>脚本化批量减面、烘焙 GLB 材质、离线 Cycles 出图并无缝衔接 Unity 多平台无头自动打包。</sub></p>
    </td>
    <td width="50%" valign="top">
      <h4>⚡ 生产级异步 AI 推理服务底座</h4>
      <p><code>FastAPI</code> → <code>Redis + Celery</code> → <code>Codex + Agent Workflow</code></p>
      <p><sub>用带严格类型校验的 OpenAPI 网关封装重度渲染与模型推理，具备队列重试与沙箱自动化验证。</sub></p>
    </td>
  </tr>
</table>

---

## 🧩 工具路由目录

<!-- MAGICBOX_CATALOG_START -->

👉 **[全部 290 个工具详情、20 个实际场景筛选、Star 排序与零关键词症状实测，请直接访问在线可视化路由工坊 →](https://indomi.github.io/awesome-agent-magicbox/)** *（完整结构化数据源：[`registry/tools.json`](./registry/tools.json)）*

| 垂直领域 | 收录数 (`🏛️官方 / 🌱社区`) | 赛道冠军代表（按 Star 精选） | 按需分片 |
| :--- | :---: | :--- | :---: |
| 🎬 **Web 交互、动效与音视频** | **96** (`58` / `38`) | [React + TypeScript](https://react.dev/) ★251.4k · [yt-dlp](https://github.com/yt-dlp/yt-dlp) ★216.1k · [Flutter](https://github.com/flutter/flutter) ★181.6k | [`web-av.json`](./skills/agent-magicbox/references/registry/domains/web-av.json) |
| 🎮 **游戏开发、3D 渲染与空间计算** | **66** (`31` / `35`) | [Godot Engine CLI](https://github.com/godotengine/godot) ★122.3k · [Bevy Engine](https://github.com/bevyengine/bevy) ★50.5k · [PixiJS](https://github.com/pixijs/pixijs) ★49.1k | [`3d-game.json`](./skills/agent-magicbox/references/registry/domains/3d-game.json) |
| ⚙️ **Agent 编排、MCP 与后端服务** | **154** (`67` / `87`) | [Matt Pocock Engineering Skills (Grill Me / Handoff)](https://github.com/mattpocock/skills) ★349.9k · [Superpowers Workflow Skills](https://github.com/obra/superpowers) ★339.3k · [DeepSeek Harness (dsh)](https://github.com/deepseek-ai/deepseek-harness) ★296.3k | [`agent-ops.json`](./skills/agent-magicbox/references/registry/domains/agent-ops.json) |
| 📊 **数据工程、检索、科学计算与文档解析** | **54** (`41` / `13`) | [Firecrawl](https://github.com/firecrawl/firecrawl) ★221.2k · [MarkItDown](https://github.com/microsoft/markitdown) ★202.4k · [D3.js](https://github.com/d3/d3) ★114.1k | [`data-docs.json`](./skills/agent-magicbox/references/registry/domains/data-docs.json) |
| 🛠️ **浏览器自动化、沙箱安全与工程效能** | **72** (`46` / `26`) | [Matt Pocock Engineering Skills (Grill Me / Handoff)](https://github.com/mattpocock/skills) ★349.9k · [Superpowers Workflow Skills](https://github.com/obra/superpowers) ★339.3k · [Karpathy Coding Guardrails](https://github.com/multica-ai/andrej-karpathy-skills) ★241.6k | [`dev-infra.json`](./skills/agent-magicbox/references/registry/domains/dev-infra.json) |
| 💼 **办公自动化、知识协作与商业运营** | **43** (`35` / `8`) | [n8n](https://github.com/n8n-io/n8n) ★214.4k · [Anthropic Official Skills Suite](https://github.com/anthropics/skills) ★208.8k · [Excalidraw](https://github.com/excalidraw/excalidraw) ★137.6k | [`office-biz.json`](./skills/agent-magicbox/references/registry/domains/office-biz.json) |
| 📈 **量化金融、财报投研与科学计算** | **21** (`19` / `2`) | [TradingAgents](https://github.com/TauricResearch/TradingAgents) ★126.5k · [OpenBB Platform](https://github.com/openbq-org/OpenBB) ★76.4k · [Apache ECharts](https://github.com/apache/echarts) ★68.0k | [`quant-science.json`](./skills/agent-magicbox/references/registry/domains/quant-science.json) |
| 📱 **移动端 App 与轻量桌面端** | **14** (`11` / `3`) | [Flutter](https://github.com/flutter/flutter) ★181.6k · [Electron](https://github.com/electron/electron) ★124.4k · [Tauri](https://github.com/tauri-apps/tauri) ★113.7k | [`mobile-desktop.json`](./skills/agent-magicbox/references/registry/domains/mobile-desktop.json) |
| ☁️ **数据库、后端与云基础设施** | **26** (`25` / `1`) | [FastAPI](https://github.com/fastapi/fastapi) ★105.5k · [Mem0](https://github.com/mem0ai/mem0) ★70.6k · [LiteLLM AI Gateway](https://github.com/BerriAI/litellm) ★65.2k | [`db-cloud.json`](./skills/agent-magicbox/references/registry/domains/db-cloud.json) |
| 🎨 **视觉设计、生图与图表创作** | **24** (`16` / `8`) | [Anthropic Official Skills Suite](https://github.com/anthropics/skills) ★208.8k · [UI/UX Pro Max Skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) ★164.7k · [ComfyUI](https://github.com/Comfy-Org/ComfyUI) ★151.7k | [`design-creative.json`](./skills/agent-magicbox/references/registry/domains/design-creative.json) |
| 🔒 **安全审计、压测与质量门禁** | **16** (`15` / `1`) | [Playwright](https://github.com/microsoft/playwright) ★102.7k · [Trivy](https://github.com/aquasecurity/trivy) ★40.6k · [Nuclei](https://github.com/projectdiscovery/nuclei) ★33.8k | [`sec-qa.json`](./skills/agent-magicbox/references/registry/domains/sec-qa.json) |
| 🤖 **硬件、PCB、嵌入式与机器人仿真** | **13** (`10` / `3`) | [Sculta](https://github.com/wrong-nebula/sculta) ★30.3k · [LeRobot](https://github.com/huggingface/lerobot) ★29.5k · [ESP-IDF](https://github.com/espressif/esp-idf) ★19.8k | [`hw-robotics.json`](./skills/agent-magicbox/references/registry/domains/hw-robotics.json) |
| 🎓 **学术科研、文献溯源与个人知识库** | **15** (`10` / `5`) | [Docling](https://github.com/docling-project/docling) ★72.1k · [Typst](https://github.com/typst/typst) ★57.9k · [Pandoc](https://github.com/jgm/pandoc) ★47.3k | [`research-pkm.json`](./skills/agent-magicbox/references/registry/domains/research-pkm.json) |
| 🚀 **电商增长、去AI味写作与数字生活** | **18** (`13` / `5`) | [Firecrawl](https://github.com/firecrawl/firecrawl) ★221.2k · [n8n](https://github.com/n8n-io/n8n) ★214.4k · [MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) ★150.6k | [`growth-life.json`](./skills/agent-magicbox/references/registry/domains/growth-life.json) |

<!-- MAGICBOX_CATALOG_END -->

---

## 📐 每条路由规则包含什么？

`registry/tools.json` 中的每个工具均提炼为 9 个面向 Agent 决策与供应链区分的结构化字段：

| # | 字段 | 作用说明 |
| :---: | :--- | :--- |
| 1 | `id` & `tool` | 稳定短横线主键与标准技术栈名称 |
| 2 | `origin` & `maintainer` | **来源归属区分**：`🏛️ official`（官方出品 / 核心上游）vs `🌱 community`（社区创造的插件、Skill、MCP 与独立引擎，标注 `@作者`） |
| 3 | `type` | 调用形态（`library`、`cli`、`model`、`mcp`、`workflow`、`infra`） |
| 4 | `domains` | 多领域归属数组（`web-av`、`3d-game`、`agent-ops` 跨界复用） |
| 5 | `task` | 一句话精准界定核心工程任务 |
| 6 | `when_to_use` | 正向选型触发条件与数据规模阈值 |
| 7 | `avoid_fallback` | **显式反退化禁令**，直接堵死大模型常见偷懒路径 |
| 8 | `invoke_hint` | 经核验的极简 CLI 启动命令或包安装入口 |
| 9 | `last_verified` | 最近人工核验日期与官方仓库/文档溯源链接 |

同时，仓库在物理目录上严格区分**下发给 Agent 的运行时包**与**面向人类的展示/维护层**：

| 路径 | 消费对象 | 设计职责 |
| :--- | :--- | :--- |
| `skills/agent-magicbox/` | **AI Coding Agents** | ~15 KB 纯净 `SKILL.md` + `index.json` 与分片（`npx skills add` **仅安装此目录**） |
| `docs/index.html` | **开发者 / 人类读者** | 支持暗黑/纸感双主题的交互式路由沙盘、单条规则复制器与 `AGENTS.md` 组合导出器 |
| `registry/tools.json` | **仓库维护者** | 单源真相主表，由 `scripts/build_views.py` 自动同步至 `skills/`、`docs/` 与中英 README |
| `pending/` | **每日扫描 Action** | 每日 `01:00 UTC` 自动抓取的新锐候选隔离池，未审核前绝不进入主库 |

---

## 🤖 每日自动发现与一键合并工作流

[`daily-update.yml`](./.github/workflows/daily-update.yml) 每天 **UTC 01:00** 按新锐轨（`<=30 天`）与活跃黑马轨（`<=180 天`）自动扫描 **MCP Server、Agent CLI、TTS/ASR 语音模型、Web 动效视频、AI 3D/Blender/Unity 与开发者 CLI**，去重后写入 `pending/`：

```bash
# 1. 查看待审候选池
python3 scripts/merge_candidate.py --list

# 2. 一键合入一个或多个领域（自动刷新 skills/ 分片、网页数据与中英 README）
python3 scripts/merge_candidate.py --approve <candidate-id> --domains web-av,agent-ops

# 3. 永久忽略不相关仓库
python3 scripts/merge_candidate.py --reject <candidate-id> --reason "out of scope"
```

---

## 🤝 参与贡献与开源协议

欢迎参阅 [CONTRIBUTING.md](./CONTRIBUTING.md) 提交高质量垂类工具或补充反退化规则。基于 [MIT License](./LICENSE) 开源。
