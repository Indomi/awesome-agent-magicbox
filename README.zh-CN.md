<div align="center">

<img src="./assets/banner.svg" alt="Awesome Agent Magicbox Banner" width="100%" />

<br />

# Awesome Agent Magicbox

**面向 AI Coding Agent 的即插即用垂类工具路由 `SKILL.md` —— 内置显式反退化护栏，并配套人类友好的双主题可视化路由工坊。**

原生支持 **Claude Code** · **OpenAI Codex** · **Cursor** · **Gemini CLI** · **GitHub Copilot** · **Windsurf**

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![已收录工具](https://img.shields.io/badge/已验证核心工具-130_项-10b981?style=flat-square)](./registry/tools.json)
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
| **3. 领域内消歧与来源混杂** | 搜“3D”或“PDF”会把 CAD、光追、3DGS、网格修复混为一谈，且不区分官方上游与社区第三方脚本。 | **6 套领域消歧决策树** + 严格 **`🏛️ 官方出品` / `🌱 社区创造`** 来源标记（支持 `--official-only` 策略锁），并由 **18 条零关键词路由回归评测 CI**（`evals/run_evals.py`）每次提交自动门禁验证。 |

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

> 🖥️ **偏爱可视化交互？** 打开 [**Magicbox 在线可视化路由工坊**](https://indomi.github.io/awesome-agent-magicbox/) —— 支持 **Void 极夜暗黑 / Paper 纸感浅色**双主题切换、**实时路由对比沙盘**、单卡一键复制路由规则以及多工具组合导出 `AGENTS.md`。

<!-- MAGICBOX_CATALOG_START -->

### 🎬 Web 交互、动效与音视频 (`web-av` · 55 — 🏛️ 官方 29 / 🌱 社区 26)

_覆盖现代交互前端、时间轴动效、大规模地理空间 WebGL 可视化、代码驱动视频渲染、语音合成/对齐转写与音视频流水线。_

#### 🏛️ 官方出品与核心上游（Official）

- ⚛️ **[React + TypeScript](https://react.dev/)** `🏛️ 官方出品 · Meta / Microsoft` · `★ 251.4k` · `library` — 构建类型安全的交互式 Web 前端应用、复杂状态仪表盘与组件化界面
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要构建可维护的交互式 Web 应用、多视图后台、复杂表单或组件化前端工程时使用。
  - 🚫 **禁止退化**: 不要用纯字符串拼接 HTML/jQuery 或无类型巨型单文件脚本硬写复杂状态交互。
  - 💻 **快速调用**: `npm create vite@latest my-app -- --template react-ts`
  </details>
- 🎬 **[Remotion](https://github.com/remotion-dev/remotion)** `🏛️ 官方出品 · Remotion (remotion-dev)` · `★ 79.9k` · `library` — 使用 React 代码以编程方式生成、渲染数据驱动或模板化 MP4/WebM 视频
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要批量生成动态数据视频、产品演示动画、带精准字幕与转场的编程视频时使用。
  - 🚫 **禁止退化**: 不要用 Python PIL/OpenCV 逐帧画文字和矩形再拼视频，既难维护又缺乏排版与缓动质感。
  - 💻 **快速调用**: `npx create-video@latest && npx remotion render src/index.ts MyComp out/video.mp4`
  </details>
- ✨ **[GSAP (GreenSock Animation Platform)](https://github.com/greensock/GSAP)** `🏛️ 官方出品 · GreenSock / Webflow` · `★ 32.4k` · `library` — 实现高性能 Web 时间轴动画、滚动触发动效（ScrollTrigger）与 SVG 形变
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要精细编排多阶段时间轴动效、滚动联动视差、丝滑微交互或复杂 SVG 动画时使用。
  - 🚫 **禁止退化**: 不要手写嵌套 setTimeout/requestAnimationFrame 或臃肿难控的纯 CSS keyframes 来硬凑复杂编排。
  - 💻 **快速调用**: `npm install gsap`
  </details>
- 🧊 **[Three.js + React Three Fiber](https://github.com/pmndrs/react-three-fiber)** `🏛️ 官方出品 · Three.js & Poimandres` · `★ 34.5k` · `library` · `🔀 跨领域: +3d-game` — 在浏览器中构建声明式交互 3D 场景、产品展示、着色器与物理体验
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在 Web 页面中嵌入交互式 3D 模型、空间可视化、粒子/着色器效果或轻量 3D 游戏时使用。
  - 🚫 **禁止退化**: 不要用 2D Canvas 伪造透视投影或手写裸 WebGL 样板代码从零管理矩阵与渲染循环。
  - 💻 **快速调用**: `npm install three @react-three/fiber @react-three/drei`
  </details>
- 🌍 **[MapLibre GL + deck.gl](https://github.com/visgl/deck.gl)** `🏛️ 官方出品 · MapLibre & OpenJS vis.gl` · `★ 14.9k` · `library` · `🔀 跨领域: +3d-game` — 渲染大规模矢量底图与百万级 GPU 加速地理空间/3D 数据图层
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要展示海量轨迹、热力图、3D 建筑/六边形聚合、物流路线或开源可控矢量地图时使用。
  - 🚫 **禁止退化**: 不要用普通 SVG 地图或未聚合的 DOM Marker 渲染上万个地理点位导致浏览器卡死。
  - 💻 **快速调用**: `npm install maplibre-gl @deck.gl/core @deck.gl/layers @deck.gl/mapbox`
  </details>
- 🗣️ **[Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS)** `🏛️ 官方出品 · Alibaba Qwen (QwenLM)` · `★ 15.2k` · `model` · `🔀 跨领域: +agent-ops` — 高质量多语种、可控情绪与音色的神经网络语音合成（TTS）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要自然拟人旁白、视频配音、多语言播客或低延迟语音 Agent 输出时使用。
  - 🚫 **禁止退化**: 不要退化为机械感极强的 espeak/pyttsx3 或硬编码系统 TTS 作为成品音频输出。
  - 💻 **快速调用**: `pip install qwen-tts  # or invoke via official Qwen3-TTS inference API`
  </details>
- 🎞️ **[FFmpeg](https://github.com/FFmpeg/FFmpeg)** `🏛️ 官方出品 · FFmpeg Project` · `★ 69.7k` · `cli` · `🔀 跨领域: +agent-ops` — 音视频转码、无损剪辑拼接、滤镜处理、抽帧与多轨混音自动化
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要批量压制、格式转换、音画合并、硬烧字幕、提取音轨或构建服务端媒体流水线时使用。
  - 🚫 **禁止退化**: 不要用纯 Python 循环逐帧读写解码来处理常规转码、裁剪或音画同步任务。
  - 💻 **快速调用**: `ffmpeg -i input.mp4 -c:v libx264 -crf 20 -c:a aac output.mp4`
  </details>
- 🪐 **[Blender CLI](https://docs.blender.org/manual/en/latest/advanced/command_line/arguments.html)** `🏛️ 官方出品 · Blender Foundation` · `★ 23.8k` · `cli` · `🔀 跨领域: +3d-game` — 无头模式脚本化 3D 建模、材质修改、GLB/FBX 资产批处理与离线 Cycles/EEVEE 渲染
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要批量转换/减面 3D 模型、程序化生成几何体或离线渲染高质量产品图/动画序列时使用。
  - 🚫 **禁止退化**: 不要用 2D 绘图库硬拼伪 3D 效果图，或用脆弱的文本正则直接篡改复杂 OBJ/GLTF 网格文件。
  - 💻 **快速调用**: `blender -b scene.blend -P scripts/render_batch.py -- --samples 64`
  </details>
- ⚡ **[FastAPI](https://github.com/fastapi/fastapi)** `🏛️ 官方出品 · FastAPI (tiangolo)` · `★ 105.5k` · `library` · `🔀 跨领域: +agent-ops` — 快速构建高性能异步 Python Web API、模型推理网关与自动 OpenAPI 文档服务
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要将 AI 模型、Agent 工具或媒体处理能力封装为带严格类型校验的 REST/WebSocket/SSE 接口时使用。
  - 🚫 **禁止退化**: 不要用标准库 http.server 或无参数校验的临时脚本直接对外暴露生产级接口。
  - 💻 **快速调用**: `pip install 'fastapi[standard]' && fastapi dev app/main.py`
  </details>
- ▲ **[Next.js](https://github.com/vercel/next.js)** `🏛️ 官方出品 · Vercel` · `★ 144.1k` · `library` · `🔀 跨领域: +dev-infra` — 构建支持服务端渲染（SSR）、静态生成、API 路由与 SEO 优化的全栈 React Web 应用
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要首屏 SEO、服务端数据预取、全栈路由或生产级 React Web 交付时使用。
  - 🚫 **禁止退化**: 不要用纯客户端 SPA 硬做强 SEO 内容站，也不要手写脆弱的自定义 Express+React SSR 胶水。
  - 💻 **快速调用**: `npx create-next-app@latest`
  </details>
- 🎨 **[Tailwind CSS](https://github.com/tailwindlabs/tailwindcss)** `🏛️ 官方出品 · Tailwind Labs` · `★ 99.2k` · `library` — 原子化实用优先 CSS 框架，支持零运行时构建、响应式断点与一致的设计令牌系统
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要快速构建高颜值、深浅色切换、响应式布局且避免样式命名冲突的前端界面时使用。
  - 🚫 **禁止退化**: 不要在大项目中堆砌数千行全局覆盖的 !important 样式表或分散的内联 style 对象。
  - 💻 **快速调用**: `npm install tailwindcss @tailwindcss/vite`
  </details>
- 🧩 **[shadcn/ui](https://github.com/shadcn-ui/ui)** `🏛️ 官方出品 · shadcn / Vercel` · `★ 130.8k` · `library` — 可源码拷贝的无障碍 React + Tailwind 组件体系（基于 Radix UI 原语，完全可控无黑盒锁定）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要下拉菜单、模态框、命令面板、数据表格等高无障碍标准（ARIA/键盘导航）的企业级 UI 组件时使用。
  - 🚫 **禁止退化**: 不要手写裸 div 弹窗与下拉框导致焦点陷阱缺失、键盘不可操作与 z-index 错乱。
  - 💻 **快速调用**: `npx shadcn@latest init && npx shadcn@latest add dialog table`
  </details>
- 🌊 **[Motion (Framer Motion)](https://github.com/motiondivision/motion)** `🏛️ 官方出品 · Motion Division` · `★ 36.8k` · `library` — 声明式弹簧物理动画、布局重排过渡（Layout Animation）与手势交互库（React & Vanilla JS）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在 React 状态切换、列表增删重排、抽屉拖拽或共享元素过渡中呈现自然物理阻尼动效时使用。
  - 🚫 **禁止退化**: 不要用生硬的 CSS transition: all 硬凑列表重排与手势跟手动画。
  - 💻 **快速调用**: `npm install motion`
  </details>
- ⚡ **[PixiJS](https://github.com/pixijs/pixijs)** `🏛️ 官方出品 · PixiJS` · `★ 49.1k` · `library` · `🔀 跨领域: +3d-game` — 基于 WebGL/WebGPU 的超高速 2D 渲染引擎，支持数万级精灵、粒子、滤镜与交互画布
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要渲染海量 2D 节点、互动白板、粒子特效或 60fps 浏览器 2D 游戏画布时使用。
  - 🚫 **禁止退化**: 不要在高频重绘数千个动态图形时硬扛普通 DOM/SVG 或未批处理的 Canvas 2D API。
  - 💻 **快速调用**: `npm install pixi.js`
  </details>
- 📊 **[Apache ECharts](https://github.com/apache/echarts)** `🏛️ 官方出品 · Apache Software Foundation` · `★ 68.0k` · `library` · `🔀 跨领域: +data-docs` — 企业级开源数据可视化图表库，内置数十种统计图表、大屏地图、大数据采样与交互联动
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要快速交付折线/柱状/K线/桑基/关系图、大屏联动刷选或十万点级 Canvas 统计图表时使用。
  - 🚫 **禁止退化**: 不要为了常见统计图表从零手算 SVG 坐标轴、刻度格式化与 Tooltip 碰撞避让。
  - 💻 **快速调用**: `npm install echarts`
  </details>
- 📈 **[D3.js](https://github.com/d3/d3)** `🏛️ 官方出品 · Observable / Mike Bostock` · `★ 114.1k` · `library` · `🔀 跨领域: +data-docs` — 数据驱动文档与底层可视化原语库（比例尺、力导向图、地理投影、树图与定制信息图）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要构建非标定制信息图、复杂力导向网络、层次打包图或精确地理投影算法时使用。
  - 🚫 **禁止退化**: 不要在非标拓扑/信息图上硬改现成图表库配置项，也不要手写不稳定的弹簧斥力物理循环。
  - 💻 **快速调用**: `npm install d3`
  </details>
- 🧜 **[Mermaid](https://github.com/mermaid-js/mermaid)** `🏛️ 官方出品 · Mermaid.js` · `★ 91.5k` · `library` · `🔀 跨领域: +data-docs` — 基于文本声明的流程图、时序图、ER 图、状态机与架构图渲染引擎（原生兼容 Markdown）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Agent 用版本可控的纯文本声明自动生成清晰架构图、时序图或数据库 ER 图时使用。
  - 🚫 **禁止退化**: 不要手画易错位的 ASCII 字符框线图，也不要手动硬算绝对坐标拼装连线 SVG。
  - 💻 **快速调用**: `npm install mermaid  # or npx @mermaid-js/mermaid-cli -i in.mmd -o out.svg`
  </details>
- 📡 **[LiveKit Agents](https://github.com/livekit/agents)** `🏛️ 官方出品 · LiveKit` · `★ 15.6k` · `library` · `🔀 跨领域: +agent-ops` — 基于 WebRTC 的生产级实时音视频多模态 AI Agent 框架（低延迟打断、VAD、房间调度）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要构建电话级低延迟实时语音/视频通话 Agent、支持说话人打断与回声消除时使用。
  - 🚫 **禁止退化**: 不要用普通 HTTP 轮询或无抖动缓冲的裸 WebSocket 传原始 PCM 硬凑实时双向语音通话。
  - 💻 **快速调用**: `pip install 'livekit-agents[openai,silero]'`
  </details>
- ⬇️ **[yt-dlp](https://github.com/yt-dlp/yt-dlp)** `🏛️ 官方出品 · yt-dlp Maintainers` · `★ 216.1k` · `cli` · `🔀 跨领域: +dev-infra` — 支持上千个音视频站点的命令行媒体、字幕与元数据提取工具（FFmpeg 流水线前置标配）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要拉取公开视频/播客音轨、字幕文件或流媒体元信息供后续 WhisperX/FFmpeg 分析处理时使用。
  - 🚫 **禁止退化**: 不要手写脆弱的页面 HTML 正则去扒 HLS/DASH 视频分片直链。
  - 💻 **快速调用**: `yt-dlp -f 'bv*+ba/b' --write-auto-subs --sub-lang en,zh <URL>`
  </details>
- 🪄 **[ImageMagick](https://github.com/ImageMagick/ImageMagick)** `🏛️ 官方出品 · ImageMagick Studio` · `★ 18.1k` · `cli` · `🔀 跨领域: +dev-infra` — 命令行全能图像批处理引擎，支持 200+ 格式互转、拼图、水印、色彩空间转换与 GIF/WebP 优化
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在脚本或 CI 中批量转格式、裁切拼图、生成雪碧图或处理 CMYK/TIFF/ICO 等专业图像格式时使用。
  - 🚫 **禁止退化**: 不要在 Shell 流水线里仅为缩放/转格式就启动整套浏览器截图或重型 GUI 图像软件。
  - 💻 **快速调用**: `magick input.png -resize 1200x -strip -quality 85 output.webp`
  </details>
- 🔪 **[Sharp (libvips)](https://github.com/lovell/sharp)** `🏛️ 官方出品 · Lovell Fuller / libvips` · `★ 32.9k` · `library` · `🔀 跨领域: +dev-infra` — 基于 libvips 的 Node.js 高性能流式图像处理库，比传统方案快 4-5 倍且内存占用极低
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在 Node.js/TypeScript 后端或构建管线中高速批量压缩、生成多分辨率缩略图与 AVIF/WebP 时使用。
  - 🚫 **禁止退化**: 不要在 Node.js 服务端用纯 JS 像素解码库或浏览器 Canvas 模拟来处理高并发图片缩放。
  - 💻 **快速调用**: `npm install sharp`
  </details>
- 🏛️ **[Babylon.js](https://github.com/BabylonJS/Babylon.js)** `🏛️ 官方出品 · Microsoft / Babylon.js` · `★ 26.7k` · `library` · `🔀 跨领域: +3d-game` — 微软主导的企业级 WebGL/WebGPU 3D 引擎，开箱集成物理引擎、WebXR、碰撞检测与场景检查器
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要开箱即用的 Web 3D 游戏框架、数字孪生工厂、WebXR 体验或完备内置物理/碰撞系统时使用。
  - 🚫 **禁止退化**: 不要在需要完整碰撞/物理/XR 管线的 Web 3D 工程里从零拼接十几个互不兼容的小插件。
  - 💻 **快速调用**: `npm install @babylonjs/core @babylonjs/loaders`
  </details>
- 🌐 **[CesiumJS](https://github.com/CesiumGS/cesium)** `🏛️ 官方出品 · CesiumGS` · `★ 16.1k` · `library` · `🔀 跨领域: +3d-game` — 行星级真实椭球体 3D 地球引擎，原生支持 3D Tiles 倾斜摄影、地形高程、卫星轨道与航空时空可视化
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要真实三维地球曲率、倾斜摄影白模（3D Tiles）、卫星/无人机三维航迹或全球地形高程分析时使用。
  - 🚫 **禁止退化**: 不要用平面墨卡托 2D 地图强行模拟跨极地卫星轨道或加载百 GB 级三维倾斜摄影模型。
  - 💻 **快速调用**: `npm install cesium`
  </details>
- 📦 **[glTF-Transform](https://github.com/donmccurdy/glTF-Transform)** `🏛️ 官方出品 · Don McCurdy / Khronos Ecosystem` · `★ 2.2k` · `cli` · `🔀 跨领域: +3d-game` — glTF/GLB 资产压缩、Draco/Meshopt 几何瘦身、KTX2/WebP 贴图压制与节点校验工具链
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要将几十 MB 的原始 3D 模型压缩至 Web/移动端秒开体积（<2 MB）或批量清理冗余贴图与节点时使用。
  - 🚫 **禁止退化**: 不要把未经几何压缩与贴图降采样的原始导出 GLB 直接塞进网页导致首屏白屏和移动端显存崩溃。
  - 💻 **快速调用**: `npx @gltf-transform/cli optimize input.glb output.glb --compress meshopt --texture-compress webp`
  </details>
- 🔌 **[MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)** `🏛️ 官方出品 · Model Context Protocol` · `★ 13.9k` · `mcp` · `🔀 跨领域: +agent-ops` — 官方 Model Context Protocol TypeScript SDK，支持 stdio 与 Streamable HTTP 传输构建标准 MCP 服务
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在 Node.js/TypeScript 生态构建跨 IDE/Agent 复用的标准 MCP 工具服务器或客户端宿主时使用。
  - 🚫 **禁止退化**: 不要用裸 Express 路由拼装未经 Schema 校验的自定义工具调用端点替代标准 MCP 协议。
  - 💻 **快速调用**: `npm install @modelcontextprotocol/sdk zod`
  </details>
- 📄 **[Typst](https://github.com/typst/typst)** `🏛️ 官方出品 · Typst GmbH` · `★ 57.9k` · `cli` · `🔀 跨领域: +data-docs` — Rust 编写的现代可编程排版引擎，毫秒级增量编译出版级 PDF、数学公式、简历与技术白皮书
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Agent 稳定生成精美排版 PDF、数学文档、技术规范或动态数据报告（比 LaTeX 语法更简洁且编译快百倍）时使用。
  - 🚫 **禁止退化**: 不要在无复杂宏包历史包袱的新报告里硬写动辄数千行脆弱的 LaTeX 报错样板或低质 HTML 打印截图。
  - 💻 **快速调用**: `typst compile report.typ report.pdf`
  </details>
- 🎭 **[Playwright](https://github.com/microsoft/playwright)** `🏛️ 官方出品 · Microsoft` · `★ 102.7k` · `cli` · `🔀 跨领域: +dev-infra` — 微软官方跨浏览器自动化与 E2E 测试框架（Chromium/Firefox/WebKit），支持自动等待、网络拦截与追踪录像
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要驱动真实渲染引擎执行复杂前端交互测试、动态页面截图验收、登录态自动化或网络 Mock 时使用。
  - 🚫 **禁止退化**: 不要用脆弱的 sleep(5) 硬编码 Selenium 旧脚本，也不要用 curl 尝试抓取重度 JS 渲染的单页应用。
  - 💻 **快速调用**: `npx playwright install chromium && npx playwright test`
  </details>
- 🥟 **[Bun](https://github.com/oven-sh/bun)** `🏛️ 官方出品 · Oven` · `★ 97.3k` · `cli` · `🔀 跨领域: +dev-infra` — 一体化高速 JavaScript/TypeScript 运行时、包管理器、打包器与测试框架，原生直跑 .ts/.tsx
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要极速安装前端依赖、零配置直接运行 TypeScript 工具脚本或毫秒级执行单测时使用。
  - 🚫 **禁止退化**: 不要为了运行一个轻量 TypeScript 脚本专门配置繁琐的 ts-node + webpack + jest 复杂编译链。
  - 💻 **快速调用**: `bun install && bun test && bun run index.ts`
  </details>
- 🌿 **[Biome](https://github.com/biomejs/biome)** `🏛️ 官方出品 · Biome` · `★ 26.4k` · `cli` · `🔀 跨领域: +dev-infra` — Rust 编写的前端一体化 Linter 与格式化器（JS/TS/JSX/JSON/CSS），零配置冲突替代 ESLint + Prettier
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在前端或全栈 TS 仓库中让 Agent 快速通过统一格式与静态规则校验时使用。
  - 🚫 **禁止退化**: 不要在 Agent 自动修复阶段陷入 ESLint 与 Prettier 互相打架的死循环。
  - 💻 **快速调用**: `npx @biomejs/biome check --write .`
  </details>

#### 🌱 社区创造（Community Skills / MCP / 原生引擎）

- 🎙️ **[WhisperX](https://github.com/m-bain/whisperX)** `🌱 社区创造 · @m-bain` · `★ 26.9k` · `model` · `🔀 跨领域: +agent-ops` — 高精度语音转写（ASR）、词级时间戳对齐与说话人分离（Diarization）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要音视频自动字幕（SRT/VTT）、精准词级对齐（供剪辑/Remotion 驱动）或多人会议纪要转写时使用。
  - 🚫 **禁止退化**: 不要直接拿普通无对齐 ASR 的粗略分段时间戳去做卡点剪辑或逐词高亮字幕。
  - 💻 **快速调用**: `whisperx audio.wav --model large-v3 --align_model WAV2VEC2_ASR_LARGE_LV60K_960H --diarize`
  </details>
- 🎥 **[video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft)** `🌱 社区创造 · @Vincentwei1021` · `★ 27.5k` · `workflow` · `🔀 跨领域: +agent-ops` — 面向 Coding Agent 的电影级 Remotion 产品宣传片技能包（内置 124 张镜头配方卡与节拍同步模板）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Claude Code 或 Codex 基于 Remotion 快速产出具备专业运镜、节拍卡点与音效编排的产品演示片时使用。
  - 🚫 **禁止退化**: 不要让大模型在没有任何镜头配方约束下盲写单调的静态淡入淡出幻灯片式视频。
  - 💻 **快速调用**: `npx skills add Vincentwei1021/video-shotcraft`
  </details>
- ✂️ **[ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill)** `🌱 社区创造 · @kajisho5` · `★ 17.3k` · `mcp` · `🔀 跨领域: +agent-ops` — 将 41 个本地 FFmpeg 剪辑、字幕、混音与质检操作封装为带自检契约的 Agent Skill 与 MCP Server
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Coding Agent 在本地执行多段裁剪、响度标准化、音画同步与成片自动自检（doctor/probe）时配合 FFmpeg 使用。
  - 🚫 **禁止退化**: 不要让 Agent 盲拼未经 ffprobe 输出校验的复杂 FFmpeg filter_complex 长命令导致黑屏或静音成片。
  - 💻 **快速调用**: `npx ffmpeg-skill && npx ffmpeg-skill doctor`
  </details>
- 🌌 **[Gaussian-Splat-Lite](https://github.com/WilliamLiu-1997/Gaussian-Splat-Lite)** `🌱 社区创造 · @WilliamLiu-1997` · `★ 892` · `library` · `🔀 跨领域: +3d-game` — 基于 Three.js 的高性能 WebGPU / WebGL2 3D Gaussian Splatting（3DGS）渲染器，支持 PLY/SPZ 与流式 LOD
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在浏览器或 Three.js 场景中流畅加载实景扫描 3DGS（PLY/SPZ/RAD）资产并实现大场景流式细节层次加载时使用。
  - 🚫 **禁止退化**: 不要把数百万高斯点强行转成普通三角网格（OBJ/GLTF）导致画质崩塌和显存溢出。
  - 💻 **快速调用**: `npm install gaussian-splat-lite three`
  </details>
- 🔊 **[speech.cpp](https://github.com/nyosegawa/speech.cpp)** `🌱 社区创造 · @nyosegawa` · `★ 798` · `cli` · `🔀 跨领域: +agent-ops` — 基于 C++/ggml 的零 Python 依赖本地语音运行时，单二进制集成 Qwen3-TTS、Qwen3-ASR 与 VAD
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在本地边缘端、Mac 或无繁重 Python/CUDA 环境的机器上快速运行低延迟离线 TTS/ASR 与实时语音对话时使用。
  - 🚫 **禁止退化**: 不要在仅需轻量本地语音推理的客户端环境强装数 GB 的 PyTorch + CUDA 工具链。
  - 💻 **快速调用**: `curl -fsSL https://raw.githubusercontent.com/nyosegawa/speech.cpp/main/install.sh | sh`
  </details>
- 🎞️ **[rea-video](https://github.com/JuneYaooo/rea-video)** `🌱 社区创造 · @JuneYaooo` · `★ 19.7k` · `workflow` · `🔀 跨领域: +agent-ops` — 逐镜头逆向拆解任意实拍/AI/代码视频并输出开放 VIDEO.md 复刻蓝图的 Agent 技能
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要分析爆款视频分镜节奏、转场技法并让 Coding Agent 按 VIDEO.md 复刻同款风格视频时使用。
  - 🚫 **禁止退化**: 不要仅凭一段笼统文字描述让大模型盲猜参考视频的镜头时长、景别与剪辑节奏。
  - 💻 **快速调用**: `npx skills add JuneYaooo/rea-video  # outputs structured VIDEO.md shot breakdowns`
  </details>
- 🎬 **[OpenChatCut](https://github.com/0xsline/OpenChatCut)** `🌱 社区创造 · @0xsline` · `★ 3.7k` · `mcp` · `🔀 跨领域: +agent-ops` — 开源本地优先的对话式多轨 AI 视频剪辑器（专业时间轴 + Agent 驱动剪辑工作流）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要结合自然语言指令与可视化多轨时间轴在本地精细微调剪辑、音轨与字幕时使用。
  - 🚫 **禁止退化**: 不要用纯黑盒云端剪辑或反复重跑全量 FFmpeg 命令来做需要人机协同微调的多轨剪辑。
  - 💻 **快速调用**: `git clone https://github.com/0xsline/OpenChatCut  # local-first conversational video editor`
  </details>
- 🎧 **[qwen-audio-agent](https://github.com/QwenAudio/qwen-audio-agent)** `🌱 社区创造 · @QwenAudio` · `★ 3.4k` · `model` · `🔀 跨领域: +agent-ops` — 面向 Coding/AI Agent 的实时语音运行时，让 Agent 在后台干活的同时保持自然语音在线交互
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要给 Claude Code/Codex/OpenCode 等终端 Agent 装上低延迟实时语音对话伴侣层时使用。
  - 🚫 **禁止退化**: 不要用串行“说完→等整段转写→等任务跑完→再整段朗读”的卡顿模式做实时语音协作。
  - 💻 **快速调用**: `git clone https://github.com/QwenAudio/qwen-audio-agent  # realtime voice runtime for agents`
  </details>
- ✨ **[motion-skills (56 Skills)](https://github.com/iart-ai/motion-skills)** `🌱 社区创造 · @iart-ai` · `★ 3.2k` · `mcp` · `🔀 跨领域: +3d-game, agent-ops` — 56 个开源动态图形、交互动效与视觉编排 Agent Skills 集合
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Agent 产出具设计感的缓动曲线、品牌动效、交互过渡与动态图形而非生硬默认动画时使用。
  - 🚫 **禁止退化**: 不要让大模型仅用线性 linear 缓动和千篇一律的 fadeIn 硬凑产品级动态视觉。
  - 💻 **快速调用**: `npx skills add iart-ai/motion-skills  # 56 motion graphics agent skills`
  </details>
- 🎥 **[explainer-video](https://github.com/doorlessai/explainer-video)** `🌱 社区创造 · @doorlessai` · `★ 2.8k` · `mcp` · `🔀 跨领域: +3d-game, agent-ops` — 用纯 Three.js 与 Canvas 代码复现 100+ 爆款科普频道（Vox/Kurzgesagt/3Blue1Brown）视觉风格
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要制作高信息密度科普讲解动画、数学可视化或杂志级信息图视频时使用。
  - 🚫 **禁止退化**: 不要用呆板的 PPT 翻页录屏来制作需要空间隐喻与流畅镜头推拉的科普讲解视频。
  - 💻 **快速调用**: `npx skills add doorlessai/explainer-video  # 100+ explainer channel styles`
  </details>
- 📥 **[Captae](https://github.com/sol1560/Captae)** `🌱 社区创造 · @sol1560` · `★ 2.5k` · `mcp` · `🔀 跨领域: +agent-ops` — 跨平台本地媒体下载与素材库管理桌面端（Rust/Tauri），内置浏览器扩展与 AI 助手 MCP Server
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要把网页音视频素材自动归档到本地媒体库并让 AI Agent 直接按 MCP 检索调用素材时使用。
  - 🚫 **禁止退化**: 不要把散落在下载文件夹里的几十个无命名临时视频文件靠人工逐个找给 Agent 处理。
  - 💻 **快速调用**: `git clone https://github.com/sol1560/Captae  # local media library + MCP`
  </details>
- 🦉 **[Gufo](https://github.com/gufo-org/gufo)** `🌱 社区创造 · @gufo-org` · `★ 1.6k` · `model` · `🔀 跨领域: +agent-ops, dev-infra` — 面向 AMD Strix Halo 统一内存平台的开源单二进制全模态引擎（文本/向量/语音/图像/视频）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 在 AMD Ryzen AI / Strix Halo（gfx1151）大统一内存工作站上本地部署全模态模型与 OpenAI 兼容服务时使用。
  - 🚫 **禁止退化**: 不要在 AMD 统一内存主机上徒劳强行适配仅支持 NVIDIA CUDA 的推理脚本。
  - 💻 **快速调用**: `git clone https://github.com/gufo-org/gufo  # AMD Strix Halo multimodal AI engine`
  </details>
- 🔥 **[Crucible](https://github.com/codepawl/crucible)** `🌱 社区创造 · @codepawl` · `★ 1.2k` · `mcp` · `🔀 跨领域: +3d-game, agent-ops` — 专为 AI Agent 编程驱动而设计的现代 3D 引擎（支持高斯泼溅与脚本化实时场景构建）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 AI Agent 直接以代码和 MCP 工具实时搭建、检视并迭代交互式 3D 场景时使用。
  - 🚫 **禁止退化**: 不要强迫 Agent 去操作为人类鼠标点击设计的复杂传统 3D 编辑器菜单。
  - 💻 **快速调用**: `git clone https://github.com/codepawl/crucible  # 3D engine driven by AI agents`
  </details>
- 🪶 **[tiny-voca](https://github.com/n4ze3m/tiny-voca)** `🌱 社区创造 · @n4ze3m` · `★ 1.0k` · `model` · `🔀 跨领域: +agent-ops` — 仅 4.5M 参数、从零训练的超轻量 ONNX 双音色英语神经语音合成模型
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在纯 CPU、浏览器边缘端或极低内存容器里以毫秒延迟合成清晰英文语音时使用。
  - 🚫 **禁止退化**: 不要为了简单的英文状态播报或边缘设备提示音去加载数 GB 的重型多模态语音大模型。
  - 💻 **快速调用**: `git clone https://github.com/n4ze3m/tiny-voca  # 4.5M-param ONNX English TTS`
  </details>
- 📱 **[LumReels](https://github.com/lumtekvn/lumreels)** `🌱 社区创造 · @lumtekvn` · `★ 883` · `mcp` · `🔀 跨领域: +3d-game, agent-ops` — 160+ 风格文本转 9:16 竖屏短视频 MCP（AI 为每镜编写 HTML/SVG/WebGL 并配乐配音渲染 MP4）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要批量生成抖音/Reels/Shorts 竖屏视觉短片、支持自定义视觉风格与配乐合成时使用。
  - 🚫 **禁止退化**: 不要用横屏 16:9 模板硬裁左右黑边去凑竖屏短视频。
  - 💻 **快速调用**: `git clone https://github.com/lumtekvn/lumreels  # 9:16 vertical video MCP`
  </details>
- 🎙️ **[sophon-realtime](https://github.com/adventists-ai/sophon-realtime)** `🌱 社区创造 · @adventists-ai` · `★ 864` · `model` · `🔀 跨领域: +agent-ops` — 开源全双工语音大模型（听懂语气并以对应语气回应），支持单卡 vLLM-Omni 或 Mac MLX 离线零样本克隆
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要构建具备真实语气感知、随时可打断且支持本地 Mac/单卡部署的开源全双工语音对话系统时使用。
  - 🚫 **禁止退化**: 不要用无情感感知的串联 ASR→文本LLM→TTS 管线去勉强模拟自然全双工情感通话。
  - 💻 **快速调用**: `git clone https://github.com/adventists-ai/sophon-realtime  # full-duplex voice model`
  </details>
- 🎥 **[splat-walkthrough](https://github.com/michaelrubloff/splat-walkthrough)** `🌱 社区创造 · @michaelrubloff` · `★ 169` · `workflow` · `🔀 跨领域: +3d-game, agent-ops` — 将 3D Gaussian Splatting 场景编导为完全可控运镜视频的 Coding Agent Skill（对接 Remotion）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要把实景扫描的 3DGS 点云资产做成丝滑电影级运镜漫游宣传片而非静态网页截图时使用。
  - 🚫 **禁止退化**: 不要靠人工在网页里手拖鼠标录屏来制作晃动卡顿的 3DGS 场景展示视频。
  - 💻 **快速调用**: `npx skills add michaelrubloff/splat-walkthrough  # controllable 3DGS walkthrough video skill`
  </details>
- 🎬 **[anything2explainer](https://github.com/Vincentwei1021/anything2explainer)** `🌱 社区创造 · @Vincentwei1021` · `★ 4.1k` · `workflow` · `🔀 跨领域: +agent-ops` — 主题进、配音科普视频出的 Coding Agent 技能，自动生成黑底动态图形讲解视频与 TTS 旁白
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要把任意技术概念、论文或话题一键转为结构清晰、带旁白的黑底动态图形讲解短视频时使用。
  - 🚫 **禁止退化**: 不要把纯文字摘要直接录屏或拼成毫无视觉层次的静态白板图片。
  - 💻 **快速调用**: `git clone https://github.com/Vincentwei1021/anything2explainer.git`
  </details>
- 🦴 **[Rigby2D](https://github.com/jaisurya-dev-art/rigby2d)** `🌱 社区创造 · @jaisurya-dev-art` · `★ 593` · `mcp` · `🔀 跨领域: +3d-game, agent-ops` — 开源 2D 骨骼动画编辑器（支持分层 PSD 自动绑骨、关键帧动画与游戏/影视导出 + MCP）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要将分层立绘 PSD 快速自动绑定 2D 骨骼并导出流畅角色动画用于游戏或短视频时使用。
  - 🚫 **禁止退化**: 不要为了流畅 2D 角色动作逐帧重画几十张序列帧雪碧图。
  - 💻 **快速调用**: `git clone https://github.com/jaisurya-dev-art/rigby2d.git`
  </details>
- 👁️ **[OpenLive](https://github.com/katipally/openlive)** `🌱 社区创造 · @katipally` · `★ 447` · `cli` · `🔀 跨领域: +agent-ops, dev-infra` — 开源端侧实时语音 + 视觉交互层，可接入任意模型或 Coding Agent 实现边看边聊协作
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要给本地 Coding Agent 或自定义模型叠加端侧实时看屏 + 语音对话交互层时使用。
  - 🚫 **禁止退化**: 不要靠反复手动截屏粘贴到聊天框来让模型理解动态界面变化。
  - 💻 **快速调用**: `git clone https://github.com/katipally/openlive.git`
  </details>
- 🎨 **[world-taste](https://github.com/StarKnightt/world-taste)** `🌱 社区创造 · @StarKnightt` · `★ 411` · `workflow` · `🔀 跨领域: +3d-game, agent-ops` — 赋予 Coding Agent 3D 世界审美指导、真实参考规范与浏览器视觉验收闭环的 Three.js Skill
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 当 Agent 写出的 Three.js 场景光照平淡、比例失调或“塑料感”重，需要美术指导与浏览器视觉自检时使用。
  - 🚫 **禁止退化**: 不要在没有任何光照/色彩参考与渲染截图验收的情况下交付粗糙的默认灰盒 3D 场景。
  - 💻 **快速调用**: `npx skills add StarKnightt/world-taste`
  </details>
- 📽️ **[oil-slide](https://github.com/oil-oil/oil-slide)** `🌱 社区创造 · @oil-oil` · `★ 342` · `workflow` · `🔀 跨领域: +agent-ops` — 面向 Agent 的视觉优先演示文稿生成 Skill（先按整页视觉设计成图，再高保真重建可编辑幻灯片）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Agent 产出超越普通单调文字模板、具备强视觉构图与设计张力的演示文稿时使用。
  - 🚫 **禁止退化**: 不要直接用千篇一律的纯标题+五条项目符号模板敷衍高规格视觉演示。
  - 💻 **快速调用**: `npx skills add oil-oil/oil-slide`
  </details>
- 📼 **[vhs-productions](https://github.com/dmitrykurash/vhs-productions)** `🌱 社区创造 · @dmitrykurash` · `★ 169` · `library` · `🔀 跨领域: +3d-game` — 69 款浏览器端复古模拟视频滤镜库（VHS 磁带、CRT 显像管、胶片颗粒、视频合成器 GLSL Shader）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要为 Remotion 视频或 Web 视觉作品一键叠加真实感复古 VHS/CRT/胶片质感与转场滤镜时使用。
  - 🚫 **禁止退化**: 不要用粗糙的 CSS blur/sepia 滤镜硬凑复古胶片与 CRT 扫描线视觉效果。
  - 💻 **快速调用**: `git clone https://github.com/dmitrykurash/vhs-productions.git`
  </details>
- 🧍 **[ai-3d-character-pipeline](https://github.com/bakboem/ai-3d-character-pipeline)** `🌱 社区创造 · @bakboem` · `★ 160` · `mcp` · `🔀 跨领域: +3d-game, agent-ops` — 文本直出 60fps WebGPU 就绪绑定与动画 3D 角色管线（~1.1MB GLB，串联 Codex/Tripo/Blender/Mixamo）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要端到端把文本设定转为带骨骼动作、体积控制在 ~1MB 级可直接跑在网页的 3D 角色资产时使用。
  - 🚫 **禁止退化**: 不要把未经绑定压缩、高达上百 MB 的静态 AI 裸模直接丢进浏览器动画场景。
  - 💻 **快速调用**: `git clone https://github.com/bakboem/ai-3d-character-pipeline.git`
  </details>
- 💎 **[typegpu-kit](https://github.com/software-mansion/typegpu-kit)** `🌱 社区创造 · @software-mansion` · `★ 127` · `library` · `🔀 跨领域: +3d-game` — 基于 TypeGPU 的类型安全 WebGPU 3D 模块套件（光照场景、后处理、粒子、文本与 glTF 加载）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在 TypeScript 中直接基于现代 WebGPU 编写类型安全自定义着色器、粒子系统与后处理管线时使用。
  - 🚫 **禁止退化**: 不要在 TypeScript WebGPU 项目里手写无类型校验、易出错的裸 WGSL 字符串拼接。
  - 💻 **快速调用**: `npm install typegpu`
  </details>
- 🗣️ **[Libra-TTS](https://github.com/ekambrar100/Libra-TTS)** `🌱 社区创造 · @ekambrar100` · `★ 100` · `model` · `🔀 跨领域: +agent-ops` — 仅 0.3B 参数、支持 16 种语言与 8 种音色的超实时多语种开源语音合成模型（Mac/PC 本地流畅运行）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在普通笔记本或单机环境以超实时速度合成中/英/日等 16 语种语音且显存预算紧张时使用。
  - 🚫 **禁止退化**: 不要为了常规多语种轻量配音强行部署占用数十 GB 显存的超大参数语音模型。
  - 💻 **快速调用**: `pip install 'libra-tts[ja] @ git+https://github.com/ekambrar100/Libra-TTS'`
  </details>

### 🧊 3D 渲染、空间计算与游戏引擎 (`3d-game` · 37 — 🏛️ 官方 14 / 🌱 社区 23)

_覆盖浏览器实时 3D 场景、参数化 CAD/CSG、3D 高斯泼溅、无头 Blender 管线与游戏引擎自动化构建打包。_

#### 🏛️ 官方出品与核心上游（Official）

- 🧊 **[Three.js + React Three Fiber](https://github.com/pmndrs/react-three-fiber)** `🏛️ 官方出品 · Three.js & Poimandres` · `★ 34.5k` · `library` · `🔀 跨领域: +web-av` — 在浏览器中构建声明式交互 3D 场景、产品展示、着色器与物理体验
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在 Web 页面中嵌入交互式 3D 模型、空间可视化、粒子/着色器效果或轻量 3D 游戏时使用。
  - 🚫 **禁止退化**: 不要用 2D Canvas 伪造透视投影或手写裸 WebGL 样板代码从零管理矩阵与渲染循环。
  - 💻 **快速调用**: `npm install three @react-three/fiber @react-three/drei`
  </details>
- 🌍 **[MapLibre GL + deck.gl](https://github.com/visgl/deck.gl)** `🏛️ 官方出品 · MapLibre & OpenJS vis.gl` · `★ 14.9k` · `library` · `🔀 跨领域: +web-av` — 渲染大规模矢量底图与百万级 GPU 加速地理空间/3D 数据图层
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要展示海量轨迹、热力图、3D 建筑/六边形聚合、物流路线或开源可控矢量地图时使用。
  - 🚫 **禁止退化**: 不要用普通 SVG 地图或未聚合的 DOM Marker 渲染上万个地理点位导致浏览器卡死。
  - 💻 **快速调用**: `npm install maplibre-gl @deck.gl/core @deck.gl/layers @deck.gl/mapbox`
  </details>
- 🎮 **[Unity CLI](https://docs.unity3d.com/Manual/EditorCommandLineArguments.html)** `🏛️ 官方出品 · Unity Technologies` · `cli` · `🔀 跨领域: +agent-ops` — 无头模式（Batchmode）自动化执行 Unity 场景构建、资源管线与多平台打包
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在 CI/CD 或 Agent 脚本中自动编译 Unity 工程、执行 Editor 脚本、跑测试或导出资源包时使用。
  - 🚫 **禁止退化**: 不要依赖人工手动点击 Unity Editor 菜单来完成可重复的构建、场景校验或资产导入流程。
  - 💻 **快速调用**: `unity-editor -batchmode -nographics -quit -projectPath . -executeMethod BuildScript.PerformBuild`
  </details>
- 🪐 **[Blender CLI](https://docs.blender.org/manual/en/latest/advanced/command_line/arguments.html)** `🏛️ 官方出品 · Blender Foundation` · `★ 23.8k` · `cli` · `🔀 跨领域: +web-av` — 无头模式脚本化 3D 建模、材质修改、GLB/FBX 资产批处理与离线 Cycles/EEVEE 渲染
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要批量转换/减面 3D 模型、程序化生成几何体或离线渲染高质量产品图/动画序列时使用。
  - 🚫 **禁止退化**: 不要用 2D 绘图库硬拼伪 3D 效果图，或用脆弱的文本正则直接篡改复杂 OBJ/GLTF 网格文件。
  - 💻 **快速调用**: `blender -b scene.blend -P scripts/render_batch.py -- --samples 64`
  </details>
- 📐 **[Python + NumPy + SciPy](https://github.com/scipy/scipy)** `🏛️ 官方出品 · NumPy & SciPy Core` · `★ 15.3k` · `library` · `🔀 跨领域: +data-docs, agent-ops` — 向量化数值计算、线性代数、信号处理、统计建模与最优化求解
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要进行矩阵运算、数值积分、插值拟合、几何/物理仿真计算或音频/信号滤波分析时使用。
  - 🚫 **禁止退化**: 不要用纯 Python 嵌套 for 循环手写矩阵乘法、FFT 或数值优化器导致性能暴跌与精度缺陷。
  - 💻 **快速调用**: `pip install numpy scipy`
  </details>
- ⚡ **[PixiJS](https://github.com/pixijs/pixijs)** `🏛️ 官方出品 · PixiJS` · `★ 49.1k` · `library` · `🔀 跨领域: +web-av` — 基于 WebGL/WebGPU 的超高速 2D 渲染引擎，支持数万级精灵、粒子、滤镜与交互画布
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要渲染海量 2D 节点、互动白板、粒子特效或 60fps 浏览器 2D 游戏画布时使用。
  - 🚫 **禁止退化**: 不要在高频重绘数千个动态图形时硬扛普通 DOM/SVG 或未批处理的 Canvas 2D API。
  - 💻 **快速调用**: `npm install pixi.js`
  </details>
- 🤖 **[Godot Engine CLI](https://github.com/godotengine/godot)** `🏛️ 官方出品 · Godot Foundation` · `★ 122.3k` · `cli` · `🔀 跨领域: +dev-infra` — 完全开源轻量的 2D/3D 游戏引擎，原生支持无头 CLI 构建、文本化 .tscn 场景（极度友好 Agent 读写）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要轻量开源、无版权税、且让 Coding Agent 直接读写文本化场景与 GDScript/C# 自动化打包的游戏项目时使用。
  - 🚫 **禁止退化**: 不要为了中小型 2D/3D 独立游戏或原型验证强行引入数十 GB 的重型专有引擎栈。
  - 💻 **快速调用**: `godot --headless --path . --export-release 'Web' build/index.html`
  </details>
- 🐦 **[Bevy Engine](https://github.com/bevyengine/bevy)** `🏛️ 官方出品 · Bevy Foundation` · `★ 50.5k` · `library` — 纯 Rust 数据驱动 ECS 架构游戏与仿真引擎，支持原生桌面与 WebGPU/WASM 统一编译
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要构建高并发实体仿真、内存安全、完全代码驱动（无必须 GUI）的 Rust 2D/3D 游戏或可视化应用时使用。
  - 🚫 **禁止退化**: 不要在 Rust 仿真/游戏中手写不安全的裸指针实体管理器与自研渲染管线。
  - 💻 **快速调用**: `cargo add bevy`
  </details>
- 🏛️ **[Babylon.js](https://github.com/BabylonJS/Babylon.js)** `🏛️ 官方出品 · Microsoft / Babylon.js` · `★ 26.7k` · `library` · `🔀 跨领域: +web-av` — 微软主导的企业级 WebGL/WebGPU 3D 引擎，开箱集成物理引擎、WebXR、碰撞检测与场景检查器
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要开箱即用的 Web 3D 游戏框架、数字孪生工厂、WebXR 体验或完备内置物理/碰撞系统时使用。
  - 🚫 **禁止退化**: 不要在需要完整碰撞/物理/XR 管线的 Web 3D 工程里从零拼接十几个互不兼容的小插件。
  - 💻 **快速调用**: `npm install @babylonjs/core @babylonjs/loaders`
  </details>
- 🌐 **[CesiumJS](https://github.com/CesiumGS/cesium)** `🏛️ 官方出品 · CesiumGS` · `★ 16.1k` · `library` · `🔀 跨领域: +web-av` — 行星级真实椭球体 3D 地球引擎，原生支持 3D Tiles 倾斜摄影、地形高程、卫星轨道与航空时空可视化
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要真实三维地球曲率、倾斜摄影白模（3D Tiles）、卫星/无人机三维航迹或全球地形高程分析时使用。
  - 🚫 **禁止退化**: 不要用平面墨卡托 2D 地图强行模拟跨极地卫星轨道或加载百 GB 级三维倾斜摄影模型。
  - 💻 **快速调用**: `npm install cesium`
  </details>
- 🔺 **[Trimesh](https://github.com/mikedh/trimesh)** `🏛️ 官方出品 · Michael Dawson-Haggerty` · `★ 3.8k` · `library` · `🔀 跨领域: +data-docs` — 纯 Python 三角网格加载、水密性检查、体积/碰撞体计算、布尔运算与 STL/OBJ/GLB 转换库
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在 Python 后端或数据脚本中快速检测 3D 模型水密性、计算包围盒/体积、切片或格式转换时使用。
  - 🚫 **禁止退化**: 不要仅为读取网格顶点数、算体积或检查法线方向就启动整套 Blender 进程。
  - 💻 **快速调用**: `pip install 'trimesh[easy]'`
  </details>
- ☁️ **[Open3D](https://github.com/isl-org/Open3D)** `🏛️ 官方出品 · Intel ISL / Open3D` · `★ 14.3k` · `library` · `🔀 跨领域: +data-docs` — 现代三维点云处理、配准（ICP）、表面重建（Poisson/TSDF）与 RGB-D 传感器数据处理库
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要处理激光雷达（LiDAR）点云滤波、多视角点云配准、泊松表面重建或深度图转网格时使用。
  - 🚫 **禁止退化**: 不要用纯 Python 列表循环手写 K-D 树近邻搜索与点云法向量估计。
  - 💻 **快速调用**: `pip install open3d`
  </details>
- 📦 **[glTF-Transform](https://github.com/donmccurdy/glTF-Transform)** `🏛️ 官方出品 · Don McCurdy / Khronos Ecosystem` · `★ 2.2k` · `cli` · `🔀 跨领域: +web-av` — glTF/GLB 资产压缩、Draco/Meshopt 几何瘦身、KTX2/WebP 贴图压制与节点校验工具链
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要将几十 MB 的原始 3D 模型压缩至 Web/移动端秒开体积（<2 MB）或批量清理冗余贴图与节点时使用。
  - 🚫 **禁止退化**: 不要把未经几何压缩与贴图降采样的原始导出 GLB 直接塞进网页导致首屏白屏和移动端显存崩溃。
  - 💻 **快速调用**: `npx @gltf-transform/cli optimize input.glb output.glb --compress meshopt --texture-compress webp`
  </details>
- 📐 **[OpenSCAD](https://github.com/openscad/openscad)** `🏛️ 官方出品 · OpenSCAD Project` · `★ 10.9k` · `cli` · `🔀 跨领域: +dev-infra` — 老牌声明式脚本参数化实体 CAD 编译器，支持命令行批量传参编译 STL/3MF/DXF 工程件
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要维护已有 .scad 参数化库（如 BOSL2 齿轮/螺纹生态）并通过命令行批量生成变体 STL 时使用。
  - 🚫 **禁止退化**: 不要在需要严格毫米级螺纹/齿轮公差的参数化零件上靠手工拖拽多边形网格去凑尺寸。
  - 💻 **快速调用**: `openscad -o part.stl -D 'width=40' model.scad`
  </details>

#### 🌱 社区创造（Community Skills / MCP / 原生引擎）

- 🦀 **[Sculta](https://github.com/wrong-nebula/sculta)** `🌱 社区创造 · @wrong-nebula` · `★ 30.3k` · `mcp` · `🔀 跨领域: +agent-ops` — 专为 AI Agent 设计的 ~1.7MB 纯 Rust 无头 3D 多面体/CAD 建模引擎（支持 CLI、WASM 与 900-token 极简 MCP Server）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Agent 通过声明式管道（Sculta-Pipe）快速生成水密参数化零件/机械结构、执行严格布尔运算、导出 GLB/3MF/工程 SVG 蓝图或零 GPU 渲染四视图预览时优先使用（冷启动比 Blender 快 ~80 倍，节省 ~3.5 倍输出 Token）。
  - 🚫 **禁止退化**: 不要为了基础参数化几何体、布尔开孔或快速四视图预览就强行拉起近 1GB 的 Blender 桌面栈手写易碎的顶点索引 bpy 脚本（有机雕刻、骨骼绑定与 Cycles 光追仍用 Blender CLI）。
  - 💻 **快速调用**: `npx -y sculta-3d eval --strict --out part.glb --render preview.png script.sculta  # MCP: npx -y -p sculta-3d sculta-mcp`
  </details>
- 🌌 **[Gaussian-Splat-Lite](https://github.com/WilliamLiu-1997/Gaussian-Splat-Lite)** `🌱 社区创造 · @WilliamLiu-1997` · `★ 892` · `library` · `🔀 跨领域: +web-av` — 基于 Three.js 的高性能 WebGPU / WebGL2 3D Gaussian Splatting（3DGS）渲染器，支持 PLY/SPZ 与流式 LOD
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在浏览器或 Three.js 场景中流畅加载实景扫描 3DGS（PLY/SPZ/RAD）资产并实现大场景流式细节层次加载时使用。
  - 🚫 **禁止退化**: 不要把数百万高斯点强行转成普通三角网格（OBJ/GLTF）导致画质崩塌和显存溢出。
  - 💻 **快速调用**: `npm install gaussian-splat-lite three`
  </details>
- 🔩 **[SolidCraft](https://github.com/tangency-labs/solidcraft)** `🌱 社区创造 · @tangency-labs` · `★ 21.9k` · `mcp` · `🔀 跨领域: +agent-ops` — 纯 Rust 编写的开源参数化 3D CAD 应用与内核（支持桌面、Web 与 Agent 驱动实体建模）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要带交互草图/约束预览的开源现代 Rust 参数化 CAD 工程或跨端实体建模工作流时使用。
  - 🚫 **禁止退化**: 不要用纯三角网格建模器硬做需要参数约束与特征树回溯的工业 CAD 结构件。
  - 💻 **快速调用**: `git clone https://github.com/tangency-labs/solidcraft  # Rust parametric 3D CAD`
  </details>
- 🎭 **[blender-skills (94 Specialists)](https://github.com/arjun988/blender-skills)** `🌱 社区创造 · @arjun988` · `★ 8.3k` · `mcp` · `🔀 跨领域: +agent-ops` — 覆盖从白模搭建到引擎导出的 94 个 Blender 专家级 Agent Skill 与 MCP 生产管线
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Coding Agent 按专业 3D 美术流程在 Blender 中完成白模、材质、灯光到游戏引擎导出时使用。
  - 🚫 **禁止退化**: 不要让大模型在缺乏领域分步规范的情况下一次性盲写几百行报错频发的裸 bpy 脚本。
  - 💻 **快速调用**: `npx skills add arjun988/blender-skills  # 94 specialist Blender MCP skills`
  </details>
- 🎮 **[OpenGame](https://github.com/nexu-io/opengame)** `🌱 社区创造 · @nexu-io` · `★ 7.1k` · `mcp` · `🔀 跨领域: +agent-ops` — 面向 Unity 与 Unreal 的 AI 游戏开发编排 Agent 与 MCP 套件（兼容 20+ Coding Agent）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Coding Agent 结合现成玩法模板与引擎工具链端到端构建 Unity/Unreal 游戏原型时使用。
  - 🚫 **禁止退化**: 不要在没有引擎实时场景反馈的情况下让 Agent 盲写脱离 Inspector 绑定的孤立 C#/C++ 脚本。
  - 💻 **快速调用**: `git clone https://github.com/nexu-io/opengame  # Unity & Unreal MCP game agent`
  </details>
- ✨ **[motion-skills (56 Skills)](https://github.com/iart-ai/motion-skills)** `🌱 社区创造 · @iart-ai` · `★ 3.2k` · `mcp` · `🔀 跨领域: +web-av, agent-ops` — 56 个开源动态图形、交互动效与视觉编排 Agent Skills 集合
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Agent 产出具设计感的缓动曲线、品牌动效、交互过渡与动态图形而非生硬默认动画时使用。
  - 🚫 **禁止退化**: 不要让大模型仅用线性 linear 缓动和千篇一律的 fadeIn 硬凑产品级动态视觉。
  - 💻 **快速调用**: `npx skills add iart-ai/motion-skills  # 56 motion graphics agent skills`
  </details>
- 🎥 **[explainer-video](https://github.com/doorlessai/explainer-video)** `🌱 社区创造 · @doorlessai` · `★ 2.8k` · `mcp` · `🔀 跨领域: +web-av, agent-ops` — 用纯 Three.js 与 Canvas 代码复现 100+ 爆款科普频道（Vox/Kurzgesagt/3Blue1Brown）视觉风格
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要制作高信息密度科普讲解动画、数学可视化或杂志级信息图视频时使用。
  - 🚫 **禁止退化**: 不要用呆板的 PPT 翻页录屏来制作需要空间隐喻与流畅镜头推拉的科普讲解视频。
  - 💻 **快速调用**: `npx skills add doorlessai/explainer-video  # 100+ explainer channel styles`
  </details>
- 🔌 **[dsh-blender-plugin](https://github.com/sixtysevenlf/dsh-blender-plugin)** `🌱 社区创造 · @sixtysevenlf` · `★ 2.5k` · `mcp` · `🔀 跨领域: +agent-ops` — DeepSeek Harness × Blender 直连插件（15 个工具，支持视口捕获、无头 Worker 与事务回滚）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 在 DeepSeek Harness 中需要让 AI 安全驱动 GUI/无头 Blender 建模并支持出错一键回滚时使用。
  - 🚫 **禁止退化**: 不要在无事务回滚机制下让 Agent 直接覆盖修改珍贵的原始 .blend 生产工程文件。
  - 💻 **快速调用**: `dsh plugin add dsh-blender-plugin  # 15 Blender tools with rollback`
  </details>
- 🦀 **[rust-blender-mcp](https://github.com/EL4CTEO/rust-blender-mcp)** `🌱 社区创造 · @EL4CTEO` · `★ 1.6k` · `mcp` · `🔀 跨领域: +agent-ops` — 纯 Rust 重写的高性能 Blender MCP 桥接服务器，工具调用延迟降低 ~20 倍
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 当 Agent 高频与 Blender 实例交互（数百次细粒度材质/变换调用）遇到 Python MCP 桥接瓶颈时使用。
  - 🚫 **禁止退化**: 不要在高频细粒度 3D 场景编辑循环中忍受每次工具调用数百毫秒的序列化开销。
  - 💻 **快速调用**: `git clone https://github.com/EL4CTEO/rust-blender-mcp  # 20x faster Rust Blender MCP`
  </details>
- 🔥 **[Crucible](https://github.com/codepawl/crucible)** `🌱 社区创造 · @codepawl` · `★ 1.2k` · `mcp` · `🔀 跨领域: +web-av, agent-ops` — 专为 AI Agent 编程驱动而设计的现代 3D 引擎（支持高斯泼溅与脚本化实时场景构建）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 AI Agent 直接以代码和 MCP 工具实时搭建、检视并迭代交互式 3D 场景时使用。
  - 🚫 **禁止退化**: 不要强迫 Agent 去操作为人类鼠标点击设计的复杂传统 3D 编辑器菜单。
  - 💻 **快速调用**: `git clone https://github.com/codepawl/crucible  # 3D engine driven by AI agents`
  </details>
- ⚡ **[Baku](https://github.com/anomalyco/baku)** `🌱 社区创造 · @anomalyco` · `★ 941` · `mcp` · `🔀 跨领域: +agent-ops` — Agent 优先的无头 Blender 常驻守护进程（CLI + MCP + JS 版 bpy API，消除每次冷启动开销）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要频繁调用无头 Blender 做增量 3D 修改、避免每次重新启动进程耗时数秒时使用。
  - 🚫 **禁止退化**: 不要在 Agent 多轮微调场景时每改一个参数就冷重启一次 Blender 进程。
  - 💻 **快速调用**: `git clone https://github.com/anomalyco/baku  # warm headless Blender daemon + MCP`
  </details>
- 📱 **[LumReels](https://github.com/lumtekvn/lumreels)** `🌱 社区创造 · @lumtekvn` · `★ 883` · `mcp` · `🔀 跨领域: +web-av, agent-ops` — 160+ 风格文本转 9:16 竖屏短视频 MCP（AI 为每镜编写 HTML/SVG/WebGL 并配乐配音渲染 MP4）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要批量生成抖音/Reels/Shorts 竖屏视觉短片、支持自定义视觉风格与配乐合成时使用。
  - 🚫 **禁止退化**: 不要用横屏 16:9 模板硬裁左右黑边去凑竖屏短视频。
  - 💻 **快速调用**: `git clone https://github.com/lumtekvn/lumreels  # 9:16 vertical video MCP`
  </details>
- 🩹 **[mesh-repair-mcp](https://github.com/alphadl/mesh-repair-mcp)** `🌱 社区创造 · @alphadl` · `★ 132` · `mcp` · `🔀 跨领域: +agent-ops` — 本地 3D 网格修复 MCP Server，支持检测并修复 Blender/STL/OBJ 非流形边、孔洞与法线翻转并预览
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 当 AI 生成或扫描得到的 STL/OBJ 存在破面、非流形边无法切片 3D 打印时，让 Agent 自动诊断修复。
  - 🚫 **禁止退化**: 不要把未经流形检查与法线修复的 AI 生成网格直接发给 3D 打印切片软件导致悬空错层。
  - 💻 **快速调用**: `git clone https://github.com/alphadl/mesh-repair-mcp  # local 3D mesh repair MCP`
  </details>
- 🎥 **[splat-walkthrough](https://github.com/michaelrubloff/splat-walkthrough)** `🌱 社区创造 · @michaelrubloff` · `★ 169` · `workflow` · `🔀 跨领域: +web-av, agent-ops` — 将 3D Gaussian Splatting 场景编导为完全可控运镜视频的 Coding Agent Skill（对接 Remotion）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要把实景扫描的 3DGS 点云资产做成丝滑电影级运镜漫游宣传片而非静态网页截图时使用。
  - 🚫 **禁止退化**: 不要靠人工在网页里手拖鼠标录屏来制作晃动卡顿的 3DGS 场景展示视频。
  - 💻 **快速调用**: `npx skills add michaelrubloff/splat-walkthrough  # controllable 3DGS walkthrough video skill`
  </details>
- 🦴 **[Rigby2D](https://github.com/jaisurya-dev-art/rigby2d)** `🌱 社区创造 · @jaisurya-dev-art` · `★ 593` · `mcp` · `🔀 跨领域: +web-av, agent-ops` — 开源 2D 骨骼动画编辑器（支持分层 PSD 自动绑骨、关键帧动画与游戏/影视导出 + MCP）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要将分层立绘 PSD 快速自动绑定 2D 骨骼并导出流畅角色动画用于游戏或短视频时使用。
  - 🚫 **禁止退化**: 不要为了流畅 2D 角色动作逐帧重画几十张序列帧雪碧图。
  - 💻 **快速调用**: `git clone https://github.com/jaisurya-dev-art/rigby2d.git`
  </details>
- 🎨 **[world-taste](https://github.com/StarKnightt/world-taste)** `🌱 社区创造 · @StarKnightt` · `★ 411` · `workflow` · `🔀 跨领域: +web-av, agent-ops` — 赋予 Coding Agent 3D 世界审美指导、真实参考规范与浏览器视觉验收闭环的 Three.js Skill
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 当 Agent 写出的 Three.js 场景光照平淡、比例失调或“塑料感”重，需要美术指导与浏览器视觉自检时使用。
  - 🚫 **禁止退化**: 不要在没有任何光照/色彩参考与渲染截图验收的情况下交付粗糙的默认灰盒 3D 场景。
  - 💻 **快速调用**: `npx skills add StarKnightt/world-taste`
  </details>
- 🏠 **[3D New Era AI](https://github.com/3dneweraai/3d-new-era-ai)** `🌱 社区创造 · @3dneweraai` · `★ 408` · `mcp` · `🔀 跨领域: +agent-ops` — 纯 Rust 编写的开源户型设计与室内 3D 编辑器（Sweet Home 3D 现代替代，支持 AI 对话驱动建筑布局）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要通过自然语言与 Agent 协作绘制建筑平面图、家具排布并实时生成三维室内漫游视图时使用。
  - 🚫 **禁止退化**: 不要用通用多边形建模工具从零手拼墙体门窗尺寸来做室内户型方案。
  - 💻 **快速调用**: `git clone https://github.com/3dneweraai/3d-new-era-ai.git`
  </details>
- ✏️ **[SketchCraft](https://github.com/jasonsutter87/sketchcraft)** `🌱 社区创造 · @jasonsutter87` · `★ 306` · `mcp` · `🔀 跨领域: +agent-ops` — 开源 SketchUp 风格推拉（Push/Pull）3D 建模器，支持脚本化轮廓拉伸与 Agent 协作
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要快速进行建筑体块、家具木工或直觉化轮廓推拉三维建模并支持脚本化控制时使用。
  - 🚫 **禁止退化**: 不要为了简单的轮廓拉伸与体块推敲去配置复杂的高级 NURBS/曲面管线。
  - 💻 **快速调用**: `git clone https://github.com/jasonsutter87/sketchcraft.git`
  </details>
- ⚡ **[OpenECraft](https://github.com/nilres/OpenECraft)** `🌱 社区创造 · @nilres` · `★ 213` · `mcp` · `🔀 跨领域: +agent-ops` — 纯 Rust 编写的开源电气 CAE 编辑器（原理图绘制、BOM 报表与 3D 电气柜布局 + MCP）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要绘制工业电气原理图、自动生成线号/BOM 报表并同步预览 3D 机柜布局时使用。
  - 🚫 **禁止退化**: 不要用普通流程图软件画缺少电气连接关系与自动清单校验的工业原理图。
  - 💻 **快速调用**: `cargo run --release -p openecraft`
  </details>
- 🛡️ **[game-release-guard](https://github.com/huangzhuzhu75-bit/game-release-guard)** `🌱 社区创造 · @huangzhuzhu75-bit` · `★ 182` · `mcp` · `🔀 跨领域: +dev-infra, agent-ops` — 面向 Unity / Godot / Unreal / Cocos / GameMaker 的游戏发布安全加固 MCP（去符号、防反编译、构筑校验）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 在打包发布商业游戏客户端前，需要自动化清理调试符号、检测敏感配置泄漏并做构建加固时使用。
  - 🚫 **禁止退化**: 不要把保留完整调试符号、明文测试密钥或未加固脚本的 Debug 风格构建包直接上架。
  - 💻 **快速调用**: `git clone https://github.com/huangzhuzhu75-bit/game-release-guard.git`
  </details>
- 📼 **[vhs-productions](https://github.com/dmitrykurash/vhs-productions)** `🌱 社区创造 · @dmitrykurash` · `★ 169` · `library` · `🔀 跨领域: +web-av` — 69 款浏览器端复古模拟视频滤镜库（VHS 磁带、CRT 显像管、胶片颗粒、视频合成器 GLSL Shader）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要为 Remotion 视频或 Web 视觉作品一键叠加真实感复古 VHS/CRT/胶片质感与转场滤镜时使用。
  - 🚫 **禁止退化**: 不要用粗糙的 CSS blur/sepia 滤镜硬凑复古胶片与 CRT 扫描线视觉效果。
  - 💻 **快速调用**: `git clone https://github.com/dmitrykurash/vhs-productions.git`
  </details>
- 🧍 **[ai-3d-character-pipeline](https://github.com/bakboem/ai-3d-character-pipeline)** `🌱 社区创造 · @bakboem` · `★ 160` · `mcp` · `🔀 跨领域: +web-av, agent-ops` — 文本直出 60fps WebGPU 就绪绑定与动画 3D 角色管线（~1.1MB GLB，串联 Codex/Tripo/Blender/Mixamo）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要端到端把文本设定转为带骨骼动作、体积控制在 ~1MB 级可直接跑在网页的 3D 角色资产时使用。
  - 🚫 **禁止退化**: 不要把未经绑定压缩、高达上百 MB 的静态 AI 裸模直接丢进浏览器动画场景。
  - 💻 **快速调用**: `git clone https://github.com/bakboem/ai-3d-character-pipeline.git`
  </details>
- 💎 **[typegpu-kit](https://github.com/software-mansion/typegpu-kit)** `🌱 社区创造 · @software-mansion` · `★ 127` · `library` · `🔀 跨领域: +web-av` — 基于 TypeGPU 的类型安全 WebGPU 3D 模块套件（光照场景、后处理、粒子、文本与 glTF 加载）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在 TypeScript 中直接基于现代 WebGPU 编写类型安全自定义着色器、粒子系统与后处理管线时使用。
  - 🚫 **禁止退化**: 不要在 TypeScript WebGPU 项目里手写无类型校验、易出错的裸 WGSL 字符串拼接。
  - 💻 **快速调用**: `npm install typegpu`
  </details>

### ⚙️ Agent 编排、MCP 与后端服务 (`agent-ops` · 90 — 🏛️ 官方 31 / 🌱 社区 59)

_覆盖自主编码与多 Agent 编排底座、MCP 协议 SDK、上下文可观测性、高性能异步 API 网关、分布式任务队列与本地/GPU 模型推理。_

#### 🏛️ 官方出品与核心上游（Official）

- 🗣️ **[Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS)** `🏛️ 官方出品 · Alibaba Qwen (QwenLM)` · `★ 15.2k` · `model` · `🔀 跨领域: +web-av` — 高质量多语种、可控情绪与音色的神经网络语音合成（TTS）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要自然拟人旁白、视频配音、多语言播客或低延迟语音 Agent 输出时使用。
  - 🚫 **禁止退化**: 不要退化为机械感极强的 espeak/pyttsx3 或硬编码系统 TTS 作为成品音频输出。
  - 💻 **快速调用**: `pip install qwen-tts  # or invoke via official Qwen3-TTS inference API`
  </details>
- 🎞️ **[FFmpeg](https://github.com/FFmpeg/FFmpeg)** `🏛️ 官方出品 · FFmpeg Project` · `★ 69.7k` · `cli` · `🔀 跨领域: +web-av` — 音视频转码、无损剪辑拼接、滤镜处理、抽帧与多轨混音自动化
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要批量压制、格式转换、音画合并、硬烧字幕、提取音轨或构建服务端媒体流水线时使用。
  - 🚫 **禁止退化**: 不要用纯 Python 循环逐帧读写解码来处理常规转码、裁剪或音画同步任务。
  - 💻 **快速调用**: `ffmpeg -i input.mp4 -c:v libx264 -crf 20 -c:a aac output.mp4`
  </details>
- 🎮 **[Unity CLI](https://docs.unity3d.com/Manual/EditorCommandLineArguments.html)** `🏛️ 官方出品 · Unity Technologies` · `cli` · `🔀 跨领域: +3d-game` — 无头模式（Batchmode）自动化执行 Unity 场景构建、资源管线与多平台打包
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在 CI/CD 或 Agent 脚本中自动编译 Unity 工程、执行 Editor 脚本、跑测试或导出资源包时使用。
  - 🚫 **禁止退化**: 不要依赖人工手动点击 Unity Editor 菜单来完成可重复的构建、场景校验或资产导入流程。
  - 💻 **快速调用**: `unity-editor -batchmode -nographics -quit -projectPath . -executeMethod BuildScript.PerformBuild`
  </details>
- 📐 **[Python + NumPy + SciPy](https://github.com/scipy/scipy)** `🏛️ 官方出品 · NumPy & SciPy Core` · `★ 15.3k` · `library` · `🔀 跨领域: +data-docs, 3d-game` — 向量化数值计算、线性代数、信号处理、统计建模与最优化求解
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要进行矩阵运算、数值积分、插值拟合、几何/物理仿真计算或音频/信号滤波分析时使用。
  - 🚫 **禁止退化**: 不要用纯 Python 嵌套 for 循环手写矩阵乘法、FFT 或数值优化器导致性能暴跌与精度缺陷。
  - 💻 **快速调用**: `pip install numpy scipy`
  </details>
- ⚡ **[FastAPI](https://github.com/fastapi/fastapi)** `🏛️ 官方出品 · FastAPI (tiangolo)` · `★ 105.5k` · `library` · `🔀 跨领域: +web-av` — 快速构建高性能异步 Python Web API、模型推理网关与自动 OpenAPI 文档服务
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要将 AI 模型、Agent 工具或媒体处理能力封装为带严格类型校验的 REST/WebSocket/SSE 接口时使用。
  - 🚫 **禁止退化**: 不要用标准库 http.server 或无参数校验的临时脚本直接对外暴露生产级接口。
  - 💻 **快速调用**: `pip install 'fastapi[standard]' && fastapi dev app/main.py`
  </details>
- 📬 **[Redis + Celery](https://github.com/celery/celery)** `🏛️ 官方出品 · Redis & Celery Project` · `★ 29.4k` · `infra` — 分布式异步任务队列、耗时渲染/AI 推理作业调度、重试与状态缓存
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要解耦耗时任务（如视频渲染、3D 离线出图、大批量 ASR/TTS）、支持失败重试与水平扩展 Worker 时使用。
  - 🚫 **禁止退化**: 不要在 HTTP 请求线程里同步阻塞执行数分钟的长任务，也不要用内存 dict/threading 硬扛生产队列。
  - 💻 **快速调用**: `celery -A tasks worker --loglevel=info --concurrency=4`
  </details>
- 🤖 **[Codex + Agent Workflow](https://github.com/openai/codex)** `🏛️ 官方出品 · OpenAI` · `★ 138.8k` · `workflow` · `🔀 跨领域: +dev-infra` — 多步骤代码工程生成、仓库级重构、自动化测试验证与可编排 Agent 工作流
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Coding Agent 在隔离沙箱中规划、改代码、跑测试、调用 MCP 工具并形成闭环交付时使用。
  - 🚫 **禁止退化**: 不要把跨文件复杂工程塞进单次无工具、无验证的一次性对话补全里盲目输出。
  - 💻 **快速调用**: `codex exec --full-auto 'Run tests and fix failing modules'`
  </details>
- 🔌 **[DeepSeek Harness (dsh)](https://github.com/deepseek-ai/deepseek-harness)** `🏛️ 官方出品 · DeepSeek AI (deepseek-ai)` · `★ 296.3k` · `workflow` — 基于“万物皆插件”架构的开源多 Agent 运行底座与时空可组合编排框架
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要插件化装配多 Agent 团队、Web 控制台、定时自动化任务与上下文治理插件（如 dsh-context）时使用。
  - 🚫 **禁止退化**: 不要从零手搓脆弱的单体 WebSocket + 多进程 Agent 状态机来重复造插件与会话底座。
  - 💻 **快速调用**: `npx @deepseek-ai/dsh web`
  </details>
- 📡 **[LiveKit Agents](https://github.com/livekit/agents)** `🏛️ 官方出品 · LiveKit` · `★ 15.6k` · `library` · `🔀 跨领域: +web-av` — 基于 WebRTC 的生产级实时音视频多模态 AI Agent 框架（低延迟打断、VAD、房间调度）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要构建电话级低延迟实时语音/视频通话 Agent、支持说话人打断与回声消除时使用。
  - 🚫 **禁止退化**: 不要用普通 HTTP 轮询或无抖动缓冲的裸 WebSocket 传原始 PCM 硬凑实时双向语音通话。
  - 💻 **快速调用**: `pip install 'livekit-agents[openai,silero]'`
  </details>
- 🔌 **[MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)** `🏛️ 官方出品 · Model Context Protocol` · `★ 25.2k` · `mcp` — 官方 Model Context Protocol Python SDK（含 FastMCP），快速将 Python 能力封装为标准 MCP Server/Client
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要将 Python 数据管线、模型推理或内部系统以标准 MCP 协议暴露给 Claude/Codex/Gemini 等 Agent 时使用。
  - 🚫 **禁止退化**: 不要手写不兼容 JSON-RPC 2.0 生命周期与能力协商规范的自定义 stdio 字符串协议。
  - 💻 **快速调用**: `uv add 'mcp[cli]' && mcp dev server.py`
  </details>
- 🔌 **[MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)** `🏛️ 官方出品 · Model Context Protocol` · `★ 13.9k` · `mcp` · `🔀 跨领域: +web-av` — 官方 Model Context Protocol TypeScript SDK，支持 stdio 与 Streamable HTTP 传输构建标准 MCP 服务
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在 Node.js/TypeScript 生态构建跨 IDE/Agent 复用的标准 MCP 工具服务器或客户端宿主时使用。
  - 🚫 **禁止退化**: 不要用裸 Express 路由拼装未经 Schema 校验的自定义工具调用端点替代标准 MCP 协议。
  - 💻 **快速调用**: `npm install @modelcontextprotocol/sdk zod`
  </details>
- 🧠 **[Claude Code](https://github.com/anthropics/claude-code)** `🏛️ 官方出品 · Anthropic` · `★ 159.5k` · `workflow` · `🔀 跨领域: +dev-infra` — Anthropic 官方终端自主编码 Agent，原生支持 SKILL.md、MCP、子 Agent 编排与仓库级测试闭环
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在本地终端或 CI 中执行深度仓库理解、多文件重构、Hook 治理与 Skill 驱动工程交付时使用。
  - 🚫 **禁止退化**: 不要通过人工在网页聊天框反复复制粘贴十几段文件片段来完成跨模块重构。
  - 💻 **快速调用**: `npm install -g @anthropic-ai/claude-code && claude`
  </details>
- 🛡️ **[PydanticAI](https://github.com/pydantic/pydantic-ai)** `🏛️ 官方出品 · Pydantic` · `★ 21.7k` · `library` — 类型安全的 Python Agent 框架，依托 Pydantic 严格校验结构化输出、依赖注入与多模型路由
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在生产 Python 后端编写可测试、强类型校验、支持自动重试修正 Schema 的 Agent 服务时使用。
  - 🚫 **禁止退化**: 不要用正则硬抠大模型 Markdown JSON 输出并祈祷字段类型不出错。
  - 💻 **快速调用**: `uv add pydantic-ai`
  </details>
- 🕸️ **[LangGraph](https://github.com/langchain-ai/langgraph)** `🏛️ 官方出品 · LangChain AI` · `★ 46.4k` · `workflow` — 支持有状态循环图、持久化 Checkpoint、时间旅行调试与人工审批中断的多 Agent 编排引擎
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要构建长周期、可暂停等待人工审批、支持断点续跑与复杂条件分支的多 Agent 状态机时使用。
  - 🚫 **禁止退化**: 不要用无限 while 循环加全局变量硬扛需要持久化恢复与人工介入的多 Agent 流程。
  - 💻 **快速调用**: `pip install langgraph`
  </details>
- ⏳ **[Temporal](https://github.com/temporalio/temporal)** `🏛️ 官方出品 · Temporal Technologies` · `★ 25.1k` · `infra` · `🔀 跨领域: +dev-infra` — 持久化执行（Durable Execution）工作流引擎，保障跨数小时/数天的 Agent 与微服务流程崩溃可自动续跑
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要保证跨多服务、涉及支付/审批/长时间等待的 Agent 任务在进程崩溃后严格不丢状态、不重复扣费时使用。
  - 🚫 **禁止退化**: 不要仅靠脆弱的 Cron 定时任务和数据库状态字段轮询来维护复杂跨服务长流程。
  - 💻 **快速调用**: `temporal server start-dev`
  </details>
- 🚀 **[vLLM](https://github.com/vllm-project/vllm)** `🏛️ 官方出品 · vLLM Project` · `★ 99.0k` · `infra` — 基于 PagedAttention 与前缀缓存的高吞吐开源 LLM 推理引擎，提供 OpenAI 兼容生产级服务
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在 GPU 服务器上高并发私有化部署开源大模型、开启 Prefix Caching 降低多轮 Agent 首字延迟时使用。
  - 🚫 **禁止退化**: 不要在生产高并发场景直接用 HuggingFace transformers 的 model.generate() 单条阻塞推理。
  - 💻 **快速调用**: `vllm serve Qwen/Qwen2.5-Coder-32B-Instruct --enable-prefix-caching`
  </details>
- 🦙 **[Ollama](https://github.com/ollama/ollama)** `🏛️ 官方出品 · Ollama` · `★ 190.4k` · `cli` · `🔀 跨领域: +dev-infra` — 一键拉取并本地运行开源大模型与 Embedding 模型的跨平台运行时（支持工具调用与结构化输出）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在个人笔记本/工作站零配置运行本地离线模型、开发调试 Agent 工具调用或隐私数据推理时使用。
  - 🚫 **禁止退化**: 不要为本地开发调试阶段就手工编译复杂 CUDA 推理栈并手写模型权重分片加载脚本。
  - 💻 **快速调用**: `ollama run qwen2.5-coder:14b`
  </details>
- ⚙️ **[llama.cpp](https://github.com/ggml-org/llama.cpp)** `🏛️ 官方出品 · ggml-org` · `★ 139.5k` · `cli` · `🔀 跨领域: +dev-infra` — 纯 C/C++ 无依赖大模型量化推理引擎，支持 Apple Metal、CUDA、Vulkan 与纯 CPU 边缘部署
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在无 Python 环境、受限显存或边缘硬件上极致压榨 GGUF 量化模型吞吐与内存占用时使用。
  - 🚫 **禁止退化**: 不要在内存受限的边缘设备或纯 C++ 客户端里强塞完整的 Python + PyTorch 运行时。
  - 💻 **快速调用**: `llama-server -hf Qwen/Qwen2.5-Coder-7B-Instruct-GGUF --port 8080`
  </details>
- 🔍 **[Langfuse](https://github.com/langfuse/langfuse)** `🏛️ 官方出品 · Langfuse` · `★ 38.7k` · `infra` — 开源 LLM 工程可观测性平台，提供嵌套 Trace 追踪、Token 成本统计、Prompt 版本管理与在线评估
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在线上生产环境持续监控多步 Agent 调用链耗时、失败原因、Token 花费并沉淀回归评测集时使用。
  - 🚫 **禁止退化**: 不要仅靠 print() 日志在终端里排查线上多轮 Agent 工具调用失败与隐性成本泄漏。
  - 💻 **快速调用**: `docker compose up -d  # self-hosted LLM tracing & evals`
  </details>
- 📉 **[dbt-charts](https://github.com/dbt-labs/dbt-charts)** `🏛️ 官方出品 · dbt Labs` · `★ 616` · `workflow` · `🔀 跨领域: +data-docs` — dbt 官方推出的声明式 YAML 数据看板规范，让 AI Agent 可直接用版本化 YAML + SQL 构建可审查图表
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在 dbt 数据仓库之上让 Agent 自动生成可 Git Diff、可复现的指标看板而非一次性截图时使用。
  - 🚫 **禁止退化**: 不要让 Agent 在 BI 界面手动点选不可版本化的看板或硬编码脱离数仓口径的 SQL 碎片。
  - 💻 **快速调用**: `pip install dbt-charts  # declarative YAML dashboards over dbt SQL`
  </details>
- 🦆 **[DuckDB](https://github.com/duckdb/duckdb)** `🏛️ 官方出品 · DuckDB Foundation` · `★ 44.0k` · `cli` · `🔀 跨领域: +data-docs` — 进程内高性能列式分析型数据库，无需建库即可直接用 SQL 秒级查询 GB 级 Parquet/CSV/JSON/远程 S3
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Agent 对大体积 CSV/Parquet/JSONL 执行复杂聚合、多表 JOIN、窗口函数或格式转换时优先使用。
  - 🚫 **禁止退化**: 不要用 pandas.read_csv 把数 GB 文件全量读进内存导致 OOM，也不必为一次性分析启动整套 Postgres 集群。
  - 💻 **快速调用**: `duckdb -c "SELECT * FROM 'data/*.parquet' LIMIT 10;"`
  </details>
- 🐻‍❄️ **[Polars](https://github.com/pola-rs/polars)** `🏛️ 官方出品 · Polars` · `★ 40.8k` · `library` · `🔀 跨领域: +data-docs` — Rust 编写的多线程列式 DataFrame 引擎，支持惰性查询优化（LazyFrame）与流式处理超内存大表
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在 Python 数据管线中对百万至亿级行表格做高速清洗、特征工程与 ETL（比 Pandas 快 5–50 倍）时使用。
  - 🚫 **禁止退化**: 不要在百万行以上数据清洗中使用 Pandas 逐行 apply(lambda) 导致单核阻塞数十分钟。
  - 💻 **快速调用**: `uv add polars`
  </details>
- 📑 **[Docling](https://github.com/docling-project/docling)** `🏛️ 官方出品 · IBM / LF AI (docling-project)` · `★ 72.1k` · `cli` · `🔀 跨领域: +data-docs` — IBM 开源的高精度文档解析引擎，将复杂多栏 PDF、扫描件、DOCX、PPTX 精准还原为保留表格结构的 Markdown/JSON
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要解析含复杂跨页表格、公式、多栏排版的论文/财报/合同 PDF 喂给 Agent 或 RAG 管线时使用。
  - 🚫 **禁止退化**: 不要用仅抽纯文本流的简单库（如老旧 pypdf 裸提取）把多栏排版和财务报表搅成乱序字符流。
  - 💻 **快速调用**: `docling report.pdf --to md`
  </details>
- 📝 **[MarkItDown](https://github.com/microsoft/markitdown)** `🏛️ 官方出品 · Microsoft` · `★ 202.4k` · `cli` · `🔀 跨领域: +data-docs` — 微软开源的轻量文档转 Markdown 工具，一键将 Office（Word/Excel/PPT）、PDF、HTML、音频转为 LLM 友好文本
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要极速将各类日常办公附件（Word/Excel/PPT/HTML）统一转为低 Token 消耗的 Markdown 给 Agent 阅读时使用。
  - 🚫 **禁止退化**: 不要把原始 XML/二进制 Office 文件或满是样板标签的裸 HTML 直接塞进模型上下文。
  - 💻 **快速调用**: `pip install 'markitdown[all]' && markitdown deck.pptx > deck.md`
  </details>
- 🧲 **[Qdrant](https://github.com/qdrant/qdrant)** `🏛️ 官方出品 · Qdrant` · `★ 36.1k` · `infra` · `🔀 跨领域: +data-docs` — 纯 Rust 编写的生产级向量数据库，原生支持稠密+稀疏混合检索（BM25+Vector）、载荷过滤与量化加速
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要为线上多租户 RAG 或大规模 Agent 长期记忆提供毫秒级百万向量混合检索与精确元数据过滤时使用。
  - 🚫 **禁止退化**: 不要在十万级以上向量规模下还用内存暴力余弦相似度循环或无过滤能力的简陋文件索引。
  - 💻 **快速调用**: `docker run -p 6333:6333 qdrant/qdrant`
  </details>
- ⚡ **[LanceDB](https://github.com/lancedb/lancedb)** `🏛️ 官方出品 · LanceDB` · `★ 12.1k` · `library` · `🔀 跨领域: +data-docs` — 基于 Lance 列式格式的嵌入式/无服务器多模态向量数据库，无需独立运维服务即可持久化存储向量与原始媒体
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在本地应用、桌面 Agent 或无状态 Serverless 函数中零运维持久化百万级向量与全文索引时使用。
  - 🚫 **禁止退化**: 不要为了单机桌面或嵌入式 Agent 项目强制要求用户额外安装和维护重型分布式数据库集群。
  - 💻 **快速调用**: `pip install lancedb`
  </details>
- 🔥 **[Firecrawl](https://github.com/firecrawl/firecrawl)** `🏛️ 官方出品 · Firecrawl (Mendable)` · `★ 221.2k` · `mcp` · `🔀 跨领域: +dev-infra, data-docs` — 专为 AI Agent 打造的网页抓取与全站爬网引擎，将动态网页自动清洗为干净 Markdown 与结构化 JSON
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要将文档站点、竞品官网或动态页面批量清洗为低噪 Markdown/Schema 数据喂给 Agent 时使用。
  - 🚫 **禁止退化**: 不要把包含上万行导航栏、脚本和广告标签的原始 HTML 直接灌入上下文浪费 80% Token。
  - 💻 **快速调用**: `npx -y firecrawl-mcp  # or self-host via docker compose`
  </details>
- 📦 **[E2B Code Interpreter Sandbox](https://github.com/e2b-dev/e2b)** `🏛️ 官方出品 · E2B` · `★ 15.3k` · `infra` · `🔀 跨领域: +dev-infra` — 基于 Firecracker MicroVM 的毫秒级隔离云沙箱，安全执行 AI Agent 生成的不可信代码与终端命令
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在多租户 SaaS 或自动化 Agent 中安全运行模型生成的 Python/JS 代码、文件处理与包安装时使用。
  - 🚫 **禁止退化**: 不要直接在宿主机上用 Python exec() 或无隔离 subprocess 直接运行大模型生成的任意代码。
  - 💻 **快速调用**: `pip install e2b-code-interpreter`
  </details>
- ⚡ **[uv](https://github.com/astral-sh/uv)** `🏛️ 官方出品 · Astral` · `★ 93.3k` · `cli` · `🔀 跨领域: +dev-infra` — Rust 编写的极速 Python 包管理、虚拟环境与多版本解释器管理器（比 pip/poetry 快 10–100 倍）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Agent 在秒级内创建隔离环境、解析锁文件、运行临时依赖脚本（uv run --with）时首选使用。
  - 🚫 **禁止退化**: 不要污染系统全局 Python 环境，也不要在 Agent 循环里忍受 pip 动辄数分钟的依赖回溯。
  - 💻 **快速调用**: `uv init && uv add fastapi && uv run python app.py`
  </details>
- 🌳 **[ast-grep (sg)](https://github.com/ast-grep/ast-grep)** `🏛️ 官方出品 · ast-grep` · `★ 17.1k` · `cli` · `🔀 跨领域: +dev-infra` — 基于 Tree-sitter 语法树的结构化代码搜索与安全批量重构工具，按 AST 节点精准匹配而非脆弱文本正则
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要跨数十个文件精准重命名 API 调用、迁移废弃语法或做结构化安全审计时使用。
  - 🚫 **禁止退化**: 不要用脆弱的 sed/正则跨文件暴力替换代码，极易误伤注释、字符串字面量与多行表达式。
  - 💻 **快速调用**: `ast-grep -p 'console.log($$$ARGS)' -r 'logger.debug($$$ARGS)' -l ts`
  </details>
- 🐙 **[GitHub CLI (gh)](https://github.com/cli/cli)** `🏛️ 官方出品 · GitHub` · `★ 47.6k` · `cli` · `🔀 跨领域: +dev-infra` — GitHub 官方命令行工具，支持免手拼认证头直接操作仓库、PR、Issue、Actions 工作流与 REST/GraphQL API
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Agent 创建 PR、查看 CI 失败日志、发布 Release 或调用 GitHub API 自动化运维时使用。
  - 🚫 **禁止退化**: 不要手写脆弱的 curl + 明文 Token 拼接脚本来重复实现 PR/Issue/Actions 状态查询。
  - 💻 **快速调用**: `gh pr create --fill && gh run watch`
  </details>

#### 🌱 社区创造（Community Skills / MCP / 原生引擎）

- 🎙️ **[WhisperX](https://github.com/m-bain/whisperX)** `🌱 社区创造 · @m-bain` · `★ 26.9k` · `model` · `🔀 跨领域: +web-av` — 高精度语音转写（ASR）、词级时间戳对齐与说话人分离（Diarization）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要音视频自动字幕（SRT/VTT）、精准词级对齐（供剪辑/Remotion 驱动）或多人会议纪要转写时使用。
  - 🚫 **禁止退化**: 不要直接拿普通无对齐 ASR 的粗略分段时间戳去做卡点剪辑或逐词高亮字幕。
  - 💻 **快速调用**: `whisperx audio.wav --model large-v3 --align_model WAV2VEC2_ASR_LARGE_LV60K_960H --diarize`
  </details>
- 🦀 **[Sculta](https://github.com/wrong-nebula/sculta)** `🌱 社区创造 · @wrong-nebula` · `★ 30.3k` · `mcp` · `🔀 跨领域: +3d-game` — 专为 AI Agent 设计的 ~1.7MB 纯 Rust 无头 3D 多面体/CAD 建模引擎（支持 CLI、WASM 与 900-token 极简 MCP Server）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Agent 通过声明式管道（Sculta-Pipe）快速生成水密参数化零件/机械结构、执行严格布尔运算、导出 GLB/3MF/工程 SVG 蓝图或零 GPU 渲染四视图预览时优先使用（冷启动比 Blender 快 ~80 倍，节省 ~3.5 倍输出 Token）。
  - 🚫 **禁止退化**: 不要为了基础参数化几何体、布尔开孔或快速四视图预览就强行拉起近 1GB 的 Blender 桌面栈手写易碎的顶点索引 bpy 脚本（有机雕刻、骨骼绑定与 Cycles 光追仍用 Blender CLI）。
  - 💻 **快速调用**: `npx -y sculta-3d eval --strict --out part.glb --render preview.png script.sculta  # MCP: npx -y -p sculta-3d sculta-mcp`
  </details>
- 🔭 **[dsh-context](https://github.com/bowenliang123/dsh-context)** `🌱 社区创造 · @bowenliang123` · `★ 5.6k` · `workflow` — Agent 上下文生命周期洞察与多 Agent 协作拓扑观测（上下文组成拆解、缓存命中率、Token 成本归因与子 Agent 舰队面板）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 在 DeepSeek Harness 或复杂多 Agent 协作工作流中，需要透视每轮会话的上下文组成演进、定位缓存未命中（Cache Miss）、审计 Skill/工具调用频次或监控父子 Agent 通讯网络时使用。
  - 🚫 **禁止退化**: 不要靠肉眼翻阅裸 JSONL 日志或盲猜系统提示词膨胀原因来排查多 Agent 上下文溢出与 Token 成本飙升。
  - 💻 **快速调用**: `dsh plugin --profile web add dsh-context && dsh web`
  </details>
- 🎥 **[video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft)** `🌱 社区创造 · @Vincentwei1021` · `★ 27.5k` · `workflow` · `🔀 跨领域: +web-av` — 面向 Coding Agent 的电影级 Remotion 产品宣传片技能包（内置 124 张镜头配方卡与节拍同步模板）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Claude Code 或 Codex 基于 Remotion 快速产出具备专业运镜、节拍卡点与音效编排的产品演示片时使用。
  - 🚫 **禁止退化**: 不要让大模型在没有任何镜头配方约束下盲写单调的静态淡入淡出幻灯片式视频。
  - 💻 **快速调用**: `npx skills add Vincentwei1021/video-shotcraft`
  </details>
- ✂️ **[ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill)** `🌱 社区创造 · @kajisho5` · `★ 17.3k` · `mcp` · `🔀 跨领域: +web-av` — 将 41 个本地 FFmpeg 剪辑、字幕、混音与质检操作封装为带自检契约的 Agent Skill 与 MCP Server
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Coding Agent 在本地执行多段裁剪、响度标准化、音画同步与成片自动自检（doctor/probe）时配合 FFmpeg 使用。
  - 🚫 **禁止退化**: 不要让 Agent 盲拼未经 ffprobe 输出校验的复杂 FFmpeg filter_complex 长命令导致黑屏或静音成片。
  - 💻 **快速调用**: `npx ffmpeg-skill && npx ffmpeg-skill doctor`
  </details>
- 🔎 **[XERJ](https://github.com/xerj-org/xerj)** `🌱 社区创造 · @xerj-org` · `★ 27.5k` · `mcp` · `🔀 跨领域: +data-docs` — 单文件纯 Rust 混合检索引擎与 MCP Server（对代码、文档、JSONL/CSV 与 PDF 提供 BM25 + 向量检索）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要为 Agent 提供本地低延迟海量代码库、日志、表格或 PDF 混合全文+语义检索（免重型数据库部署）时使用。
  - 🚫 **禁止退化**: 不要对上百 MB 的日志或 PDF 目录反复跑全量 grep 塞爆上下文，也不必为轻量本地检索额外部署整套分布式集群。
  - 💻 **快速调用**: `curl -fsSL https://xerj.org/get | sh -s -- --with-model`
  </details>
- 🔊 **[speech.cpp](https://github.com/nyosegawa/speech.cpp)** `🌱 社区创造 · @nyosegawa` · `★ 798` · `cli` · `🔀 跨领域: +web-av` — 基于 C++/ggml 的零 Python 依赖本地语音运行时，单二进制集成 Qwen3-TTS、Qwen3-ASR 与 VAD
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在本地边缘端、Mac 或无繁重 Python/CUDA 环境的机器上快速运行低延迟离线 TTS/ASR 与实时语音对话时使用。
  - 🚫 **禁止退化**: 不要在仅需轻量本地语音推理的客户端环境强装数 GB 的 PyTorch + CUDA 工具链。
  - 💻 **快速调用**: `curl -fsSL https://raw.githubusercontent.com/nyosegawa/speech.cpp/main/install.sh | sh`
  </details>
- 🌐 **[Moli](https://github.com/lexmount/moli)** `🌱 社区创造 · @lexmount` · `★ 25.2k` · `cli` · `🔀 跨领域: +dev-infra` — 专为 AI Agent 打造的纯 Rust 轻量高速高兼容性无头浏览器引擎
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在高并发 Agent 网页浏览、抓取或低内存容器环境替代笨重 Chrome 实例时使用。
  - 🚫 **禁止退化**: 不要在只需轻量并发网页阅读的 Agent 集群里拉起几十个吃满内存的完整桌面浏览器进程。
  - 💻 **快速调用**: `git clone https://github.com/lexmount/moli  # Rust headless browser for AI agents`
  </details>
- 🔩 **[SolidCraft](https://github.com/tangency-labs/solidcraft)** `🌱 社区创造 · @tangency-labs` · `★ 21.9k` · `mcp` · `🔀 跨领域: +3d-game` — 纯 Rust 编写的开源参数化 3D CAD 应用与内核（支持桌面、Web 与 Agent 驱动实体建模）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要带交互草图/约束预览的开源现代 Rust 参数化 CAD 工程或跨端实体建模工作流时使用。
  - 🚫 **禁止退化**: 不要用纯三角网格建模器硬做需要参数约束与特征树回溯的工业 CAD 结构件。
  - 💻 **快速调用**: `git clone https://github.com/tangency-labs/solidcraft  # Rust parametric 3D CAD`
  </details>
- 🎞️ **[rea-video](https://github.com/JuneYaooo/rea-video)** `🌱 社区创造 · @JuneYaooo` · `★ 19.7k` · `workflow` · `🔀 跨领域: +web-av` — 逐镜头逆向拆解任意实拍/AI/代码视频并输出开放 VIDEO.md 复刻蓝图的 Agent 技能
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要分析爆款视频分镜节奏、转场技法并让 Coding Agent 按 VIDEO.md 复刻同款风格视频时使用。
  - 🚫 **禁止退化**: 不要仅凭一段笼统文字描述让大模型盲猜参考视频的镜头时长、景别与剪辑节奏。
  - 💻 **快速调用**: `npx skills add JuneYaooo/rea-video  # outputs structured VIDEO.md shot breakdowns`
  </details>
- 🧭 **[Trail-Code](https://github.com/trailhq/Trail-Code)** `🌱 社区创造 · @trailhq` · `★ 11.8k` · `mcp` · `🔀 跨领域: +data-docs, dev-infra` — 面向团队所有 Coding Agent（Claude Code/Cursor/Codex）的共享持久化工程记忆 MCP
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让团队内不同成员与不同 Coding Agent 共享架构决策、踩坑记录与代码库上下文记忆时使用。
  - 🚫 **禁止退化**: 不要让团队成员每天在各自新会话里反复重新向 Agent 解释相同的业务约定与历史坑点。
  - 💻 **快速调用**: `git clone https://github.com/trailhq/Trail-Code  # shared coding-agent memory MCP`
  </details>
- 🛡️ **[BLA (Blue Defense MCP)](https://github.com/qybaihe/bla)** `🌱 社区创造 · @qybaihe` · `★ 8.9k` · `mcp` · `🔀 跨领域: +dev-infra` — 面向 JS/TS、Electron、WASM、Python 与原生二进制的开源蓝队防护 MCP Server 与 CLI
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要对客户端代码、Electron 包或发布产物做防逆向加固与对抗性 AI 静态分析防护时使用。
  - 🚫 **禁止退化**: 不要把未做完整性保护与敏感逻辑剥离的客户端源码/密钥直接打进明文 ASAR 或前端包发布。
  - 💻 **快速调用**: `git clone https://github.com/qybaihe/bla  # Blue Defense MCP & CLI`
  </details>
- 🎭 **[blender-skills (94 Specialists)](https://github.com/arjun988/blender-skills)** `🌱 社区创造 · @arjun988` · `★ 8.3k` · `mcp` · `🔀 跨领域: +3d-game` — 覆盖从白模搭建到引擎导出的 94 个 Blender 专家级 Agent Skill 与 MCP 生产管线
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Coding Agent 按专业 3D 美术流程在 Blender 中完成白模、材质、灯光到游戏引擎导出时使用。
  - 🚫 **禁止退化**: 不要让大模型在缺乏领域分步规范的情况下一次性盲写几百行报错频发的裸 bpy 脚本。
  - 💻 **快速调用**: `npx skills add arjun988/blender-skills  # 94 specialist Blender MCP skills`
  </details>
- 🏎️ **[fast-anything](https://github.com/EL4CTEO/fast-anything)** `🌱 社区创造 · @EL4CTEO` · `★ 7.7k` · `mcp` · `🔀 跨领域: +dev-infra` — 自动定位并优化慢命令/热点代码的 Rust 性能分析与隔离验证 MCP（“修掉最慢的那 5%”）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 遇到构建慢、测试慢或脚本耗时过长，需要 Agent 自动 Profile 热点并在沙箱副本里实测提速时使用。
  - 🚫 **禁止退化**: 不要在没有任何火焰图/Profile 数据的情况下凭直觉盲目重构“以为很慢”的非热点代码。
  - 💻 **快速调用**: `git clone https://github.com/EL4CTEO/fast-anything  # profile & prove speedups via MCP`
  </details>
- 🎮 **[OpenGame](https://github.com/nexu-io/opengame)** `🌱 社区创造 · @nexu-io` · `★ 7.1k` · `mcp` · `🔀 跨领域: +3d-game` — 面向 Unity 与 Unreal 的 AI 游戏开发编排 Agent 与 MCP 套件（兼容 20+ Coding Agent）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Coding Agent 结合现成玩法模板与引擎工具链端到端构建 Unity/Unreal 游戏原型时使用。
  - 🚫 **禁止退化**: 不要在没有引擎实时场景反馈的情况下让 Agent 盲写脱离 Inspector 绑定的孤立 C#/C++ 脚本。
  - 💻 **快速调用**: `git clone https://github.com/nexu-io/opengame  # Unity & Unreal MCP game agent`
  </details>
- 🎬 **[OpenChatCut](https://github.com/0xsline/OpenChatCut)** `🌱 社区创造 · @0xsline` · `★ 3.7k` · `mcp` · `🔀 跨领域: +web-av` — 开源本地优先的对话式多轨 AI 视频剪辑器（专业时间轴 + Agent 驱动剪辑工作流）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要结合自然语言指令与可视化多轨时间轴在本地精细微调剪辑、音轨与字幕时使用。
  - 🚫 **禁止退化**: 不要用纯黑盒云端剪辑或反复重跑全量 FFmpeg 命令来做需要人机协同微调的多轨剪辑。
  - 💻 **快速调用**: `git clone https://github.com/0xsline/OpenChatCut  # local-first conversational video editor`
  </details>
- 🎧 **[qwen-audio-agent](https://github.com/QwenAudio/qwen-audio-agent)** `🌱 社区创造 · @QwenAudio` · `★ 3.4k` · `model` · `🔀 跨领域: +web-av` — 面向 Coding/AI Agent 的实时语音运行时，让 Agent 在后台干活的同时保持自然语音在线交互
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要给 Claude Code/Codex/OpenCode 等终端 Agent 装上低延迟实时语音对话伴侣层时使用。
  - 🚫 **禁止退化**: 不要用串行“说完→等整段转写→等任务跑完→再整段朗读”的卡顿模式做实时语音协作。
  - 💻 **快速调用**: `git clone https://github.com/QwenAudio/qwen-audio-agent  # realtime voice runtime for agents`
  </details>
- 🗺️ **[aoci-code](https://github.com/aoci-spec/aoci-code)** `🌱 社区创造 · @aoci-spec` · `★ 3.3k` · `mcp` · `🔀 跨领域: +data-docs, dev-infra` — 可随 Git 版本演进的代码库与数据库 Schema 持久地图 MCP，降低大型仓库上下文检索成本
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 在大型业务仓库中需要让 Agent 一眼看清模块依赖、表结构关系而无需反复全仓扫文件时使用。
  - 🚫 **禁止退化**: 不要在每次新对话开始时都让 Agent 重新 ls/grep 上千个文件去猜测表结构和模块边界。
  - 💻 **快速调用**: `git clone https://github.com/aoci-spec/aoci-code  # Git-versioned codebase & DB map MCP`
  </details>
- ✨ **[motion-skills (56 Skills)](https://github.com/iart-ai/motion-skills)** `🌱 社区创造 · @iart-ai` · `★ 3.2k` · `mcp` · `🔀 跨领域: +web-av, 3d-game` — 56 个开源动态图形、交互动效与视觉编排 Agent Skills 集合
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Agent 产出具设计感的缓动曲线、品牌动效、交互过渡与动态图形而非生硬默认动画时使用。
  - 🚫 **禁止退化**: 不要让大模型仅用线性 linear 缓动和千篇一律的 fadeIn 硬凑产品级动态视觉。
  - 💻 **快速调用**: `npx skills add iart-ai/motion-skills  # 56 motion graphics agent skills`
  </details>
- 🔬 **[zword](https://github.com/sai2fast/zword)** `🌱 社区创造 · @sai2fast` · `★ 3.2k` · `cli` · `🔀 跨领域: +dev-infra` — 专为 AI Agent 打造的纯 Rust 二进制逆向反编译引擎，秒级反编译且所有结论锚定原始字节
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让安全分析 Agent 快速反编译二进制、核验漏洞或逆向协议且杜绝大模型凭空幻觉时使用。
  - 🚫 **禁止退化**: 不要直接把裸 hexdump 或截断的 objdump 文本塞给 LLM 导致地址偏移幻觉。
  - 💻 **快速调用**: `git clone https://github.com/sai2fast/zword  # Rust binary reverse-engineering engine`
  </details>
- 🧠 **[agent-memory](https://github.com/tigerless-labs/agent-memory)** `🌱 社区创造 · @tigerless-labs` · `★ 3.1k` · `mcp` · `🔀 跨领域: +data-docs` — 以纯 Markdown 为单一事实来源的本地持久化 Agent 长期记忆运行时与 MCP Server
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要人类可直接打开编辑、Git 托管且支持本地排序检索的透明 Agent 长期记忆层时使用。
  - 🚫 **禁止退化**: 不要把关键用户偏好与项目经验锁进不透明、无法人工纠错的私有黑盒向量库里。
  - 💻 **快速调用**: `git clone https://github.com/tigerless-labs/agent-memory  # Markdown-first local memory MCP`
  </details>
- 🎥 **[explainer-video](https://github.com/doorlessai/explainer-video)** `🌱 社区创造 · @doorlessai` · `★ 2.8k` · `mcp` · `🔀 跨领域: +web-av, 3d-game` — 用纯 Three.js 与 Canvas 代码复现 100+ 爆款科普频道（Vox/Kurzgesagt/3Blue1Brown）视觉风格
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要制作高信息密度科普讲解动画、数学可视化或杂志级信息图视频时使用。
  - 🚫 **禁止退化**: 不要用呆板的 PPT 翻页录屏来制作需要空间隐喻与流畅镜头推拉的科普讲解视频。
  - 💻 **快速调用**: `npx skills add doorlessai/explainer-video  # 100+ explainer channel styles`
  </details>
- 🔌 **[dsh-blender-plugin](https://github.com/sixtysevenlf/dsh-blender-plugin)** `🌱 社区创造 · @sixtysevenlf` · `★ 2.5k` · `mcp` · `🔀 跨领域: +3d-game` — DeepSeek Harness × Blender 直连插件（15 个工具，支持视口捕获、无头 Worker 与事务回滚）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 在 DeepSeek Harness 中需要让 AI 安全驱动 GUI/无头 Blender 建模并支持出错一键回滚时使用。
  - 🚫 **禁止退化**: 不要在无事务回滚机制下让 Agent 直接覆盖修改珍贵的原始 .blend 生产工程文件。
  - 💻 **快速调用**: `dsh plugin add dsh-blender-plugin  # 15 Blender tools with rollback`
  </details>
- 🪟 **[fastsh](https://github.com/QwinkleTee/fastsh)** `🌱 社区创造 · @QwinkleTee` · `★ 2.5k` · `mcp` · `🔀 跨领域: +dev-infra` — 单文件纯 Rust Windows 10/11 原生命令执行器、智能网页提纯器与 MCP Server
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 在 Windows 环境下解决 PowerShell/CMD 编码乱码、进程挂起与慢启动，同时为 Agent 提供原生 MCP 时使用。
  - 🚫 **禁止退化**: 不要在 Windows Agent 中反复拼装易受转义和 GBK/UTF-8 编码破坏的嵌套 cmd /c 命令。
  - 💻 **快速调用**: `git clone https://github.com/QwinkleTee/fastsh  # standalone Rust Windows runner & MCP`
  </details>
- 📥 **[Captae](https://github.com/sol1560/Captae)** `🌱 社区创造 · @sol1560` · `★ 2.5k` · `mcp` · `🔀 跨领域: +web-av` — 跨平台本地媒体下载与素材库管理桌面端（Rust/Tauri），内置浏览器扩展与 AI 助手 MCP Server
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要把网页音视频素材自动归档到本地媒体库并让 AI Agent 直接按 MCP 检索调用素材时使用。
  - 🚫 **禁止退化**: 不要把散落在下载文件夹里的几十个无命名临时视频文件靠人工逐个找给 Agent 处理。
  - 💻 **快速调用**: `git clone https://github.com/sol1560/Captae  # local media library + MCP`
  </details>
- 🖥️ **[Navop](https://github.com/feigeCode/navop)** `🌱 社区创造 · @feigeCode` · `★ 2.4k` · `cli` · `🔀 跨领域: +data-docs, dev-infra` — 基于 Rust + GPUI 构建的原生极速数据库、服务器与 AI 一体化桌面工作台（零 Electron 负担）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要低内存、毫秒启动的一体化原生数据库/SSH 运维客户端并联动 AI 辅助查询时使用。
  - 🚫 **禁止退化**: 不要同时打开三四个各占 1GB 内存的 Electron 数据库/终端客户端拖慢开发机。
  - 💻 **快速调用**: `git clone https://github.com/feigeCode/navop  # Rust + GPUI DB & server workspace`
  </details>
- 🦉 **[Gufo](https://github.com/gufo-org/gufo)** `🌱 社区创造 · @gufo-org` · `★ 1.6k` · `model` · `🔀 跨领域: +web-av, dev-infra` — 面向 AMD Strix Halo 统一内存平台的开源单二进制全模态引擎（文本/向量/语音/图像/视频）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 在 AMD Ryzen AI / Strix Halo（gfx1151）大统一内存工作站上本地部署全模态模型与 OpenAI 兼容服务时使用。
  - 🚫 **禁止退化**: 不要在 AMD 统一内存主机上徒劳强行适配仅支持 NVIDIA CUDA 的推理脚本。
  - 💻 **快速调用**: `git clone https://github.com/gufo-org/gufo  # AMD Strix Halo multimodal AI engine`
  </details>
- 🦀 **[rust-blender-mcp](https://github.com/EL4CTEO/rust-blender-mcp)** `🌱 社区创造 · @EL4CTEO` · `★ 1.6k` · `mcp` · `🔀 跨领域: +3d-game` — 纯 Rust 重写的高性能 Blender MCP 桥接服务器，工具调用延迟降低 ~20 倍
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 当 Agent 高频与 Blender 实例交互（数百次细粒度材质/变换调用）遇到 Python MCP 桥接瓶颈时使用。
  - 🚫 **禁止退化**: 不要在高频细粒度 3D 场景编辑循环中忍受每次工具调用数百毫秒的序列化开销。
  - 💻 **快速调用**: `git clone https://github.com/EL4CTEO/rust-blender-mcp  # 20x faster Rust Blender MCP`
  </details>
- 🔒 **[safe-anything](https://github.com/erkamyaman/safe-anything)** `🌱 社区创造 · @erkamyaman` · `★ 1.2k` · `mcp` · `🔀 跨领域: +dev-infra` — 面向代码仓库与 AI Agent 技能/配置的安全审计 MCP（在上线前主动揪出注入与越权漏洞）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 在合并 Agent 编写的代码或引入第三方社区 Skill/MCP 前，需要自动化执行安全漏洞与提示词注入审计时使用。
  - 🚫 **禁止退化**: 不要未经安全审计就直接给第三方社区 MCP 授予宿主机读写与外网访问权限。
  - 💻 **快速调用**: `git clone https://github.com/erkamyaman/safe-anything  # security reviewer MCP`
  </details>
- 🔥 **[Crucible](https://github.com/codepawl/crucible)** `🌱 社区创造 · @codepawl` · `★ 1.2k` · `mcp` · `🔀 跨领域: +3d-game, web-av` — 专为 AI Agent 编程驱动而设计的现代 3D 引擎（支持高斯泼溅与脚本化实时场景构建）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 AI Agent 直接以代码和 MCP 工具实时搭建、检视并迭代交互式 3D 场景时使用。
  - 🚫 **禁止退化**: 不要强迫 Agent 去操作为人类鼠标点击设计的复杂传统 3D 编辑器菜单。
  - 💻 **快速调用**: `git clone https://github.com/codepawl/crucible  # 3D engine driven by AI agents`
  </details>
- 🪶 **[tiny-voca](https://github.com/n4ze3m/tiny-voca)** `🌱 社区创造 · @n4ze3m` · `★ 1.0k` · `model` · `🔀 跨领域: +web-av` — 仅 4.5M 参数、从零训练的超轻量 ONNX 双音色英语神经语音合成模型
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在纯 CPU、浏览器边缘端或极低内存容器里以毫秒延迟合成清晰英文语音时使用。
  - 🚫 **禁止退化**: 不要为了简单的英文状态播报或边缘设备提示音去加载数 GB 的重型多模态语音大模型。
  - 💻 **快速调用**: `git clone https://github.com/n4ze3m/tiny-voca  # 4.5M-param ONNX English TTS`
  </details>
- ⚡ **[Baku](https://github.com/anomalyco/baku)** `🌱 社区创造 · @anomalyco` · `★ 941` · `mcp` · `🔀 跨领域: +3d-game` — Agent 优先的无头 Blender 常驻守护进程（CLI + MCP + JS 版 bpy API，消除每次冷启动开销）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要频繁调用无头 Blender 做增量 3D 修改、避免每次重新启动进程耗时数秒时使用。
  - 🚫 **禁止退化**: 不要在 Agent 多轮微调场景时每改一个参数就冷重启一次 Blender 进程。
  - 💻 **快速调用**: `git clone https://github.com/anomalyco/baku  # warm headless Blender daemon + MCP`
  </details>
- 📱 **[LumReels](https://github.com/lumtekvn/lumreels)** `🌱 社区创造 · @lumtekvn` · `★ 883` · `mcp` · `🔀 跨领域: +web-av, 3d-game` — 160+ 风格文本转 9:16 竖屏短视频 MCP（AI 为每镜编写 HTML/SVG/WebGL 并配乐配音渲染 MP4）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要批量生成抖音/Reels/Shorts 竖屏视觉短片、支持自定义视觉风格与配乐合成时使用。
  - 🚫 **禁止退化**: 不要用横屏 16:9 模板硬裁左右黑边去凑竖屏短视频。
  - 💻 **快速调用**: `git clone https://github.com/lumtekvn/lumreels  # 9:16 vertical video MCP`
  </details>
- 🎙️ **[sophon-realtime](https://github.com/adventists-ai/sophon-realtime)** `🌱 社区创造 · @adventists-ai` · `★ 864` · `model` · `🔀 跨领域: +web-av` — 开源全双工语音大模型（听懂语气并以对应语气回应），支持单卡 vLLM-Omni 或 Mac MLX 离线零样本克隆
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要构建具备真实语气感知、随时可打断且支持本地 Mac/单卡部署的开源全双工语音对话系统时使用。
  - 🚫 **禁止退化**: 不要用无情感感知的串联 ASR→文本LLM→TTS 管线去勉强模拟自然全双工情感通话。
  - 💻 **快速调用**: `git clone https://github.com/adventists-ai/sophon-realtime  # full-duplex voice model`
  </details>
- 🛡️ **[Strands Box](https://github.com/strands-agents/box)** `🌱 社区创造 · @strands-agents` · `★ 864` · `mcp` · `🔀 跨领域: +dev-infra` — 轻量级 AI Agent 执行沙箱，细粒度限制 Agent 可执行的命令、文件读写路径与外网访问白名单
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在本地或 CI 中运行自主 Agent 且严格限制其只能访问项目目录、禁止越权联网或删库时使用。
  - 🚫 **禁止退化**: 不要在宿主机无隔离权限下直接放任自主 Agent 执行未知命令或修改用户家目录。
  - 💻 **快速调用**: `git clone https://github.com/strands-agents/box  # policy-restricted agent sandbox`
  </details>
- 📱 **[agent-sim](https://github.com/Developing-Gamer/agent-sim)** `🌱 社区创造 · @Developing-Gamer` · `★ 734` · `mcp` · `🔀 跨领域: +dev-infra` — 在无 GPU 的 Linux VM 上为 AI Agent 提供 macOS 与 iOS 模拟器环境的 MCP 工具链
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在 Linux CI/云端 Agent 沙箱中自动化测试或交互验证 iOS/macOS 应用界面时使用。
  - 🚫 **禁止退化**: 不要在缺乏真机/模拟器运行环境时仅靠静态阅读 Swift 代码盲猜 iOS 界面布局与运行时行为。
  - 💻 **快速调用**: `git clone https://github.com/Developing-Gamer/agent-sim  # macOS/iOS simulators on Linux`
  </details>
- 📚 **[SkillCorpus](https://github.com/EverMind-AI/SkillCorpus)** `🌱 社区创造 · @EverMind-AI` · `★ 719` · `workflow` · `🔀 跨领域: +data-docs` — 将分散的 SKILL.md 文件整理为可检索、可评测语料库的开源 Agent Skill 检索与评测基础设施
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 当组织内积累了数十至上百个 SKILL.md，需要统一索引检索、对比召回率与自动化路由评测时使用。
  - 🚫 **禁止退化**: 不要把上百个 SKILL.md 全量硬塞进系统提示词导致上下文爆炸与指令互相覆盖。
  - 💻 **快速调用**: `git clone https://github.com/EverMind-AI/SkillCorpus  # SKILL.md corpus & retrieval eval`
  </details>
- 📑 **[pdfctx](https://github.com/StanislavV01/pdfctx)** `🌱 社区创造 · @StanislavV01` · `★ 687` · `mcp` · `🔀 跨领域: +data-docs` — 面向 AI Agent 的高精度文档检索 MCP（支持 PDF/Word/PPT/HTML，低成本复现高分财报问答精度）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Agent 对长篇财报、研报 PDF、PPTX 做精准页级/段落级上下文检索而不塞爆窗口时使用。
  - 🚫 **禁止退化**: 不要把 200 页 PDF 整篇转成纯文本直接塞进对话窗口导致关键表格被截断遗忘。
  - 💻 **快速调用**: `git clone https://github.com/StanislavV01/pdfctx  # document retrieval MCP`
  </details>
- 🔧 **[Ratchet](https://github.com/itsthecsguy/ratchet)** `🌱 社区创造 · @itsthecsguy` · `★ 583` · `cli` · `🔀 跨领域: +dev-infra` — 纯 Rust 编写的 Skill 与 Agent 规则类型检查器，把 CLAUDE.md / AGENTS.md / SKILL.md 护栏转为确定性校验
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在 CI 中自动校验仓库内的 SKILL.md 与 AGENTS.md 规则是否一致、无失效路径与冲突约束时使用。
  - 🚫 **禁止退化**: 不要仅靠人工肉眼维护越写越长的 AGENTS.md/SKILL.md 导致规则陈旧或互相矛盾。
  - 💻 **快速调用**: `git clone https://github.com/itsthecsguy/ratchet  # typecheck AGENTS.md & SKILL.md`
  </details>
- 🧊 **[Kern](https://github.com/getkern/kern)** `🌱 社区创造 · @getkern` · `★ 502` · `infra` · `🔀 跨领域: +dev-infra` — 无 Root 权限、无常驻守护进程的容器、AI Agent 沙箱与隔离浏览器运行时
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在无 Docker Daemon 或受限非特权 Linux 环境安全拉起 Agent 沙箱与隔离浏览器时使用。
  - 🚫 **禁止退化**: 不要为了跑一个隔离 Agent 任务在宿主机强行开启高危 root 特权容器守护进程。
  - 💻 **快速调用**: `git clone https://github.com/getkern/kern  # rootless daemonless agent sandbox runtime`
  </details>
- 🛡️ **[BetterWright](https://github.com/BetterWright/betterwright)** `🌱 社区创造 · @BetterWright` · `★ 360` · `workflow` · `🔀 跨领域: +dev-infra` — 带网络策略白名单与加密状态持久化的 AI Agent 专用受控 Playwright 浏览器
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Agent 复用持久化浏览器会话同时通过网络白名单防止提示词注入导致敏感 Cookie 外泄时使用。
  - 🚫 **禁止退化**: 不要让 Agent 在无网络出口限制的浏览器里直接操作携带生产 Cookie 的个人账号。
  - 💻 **快速调用**: `git clone https://github.com/BetterWright/betterwright  # policy-guarded Playwright for agents`
  </details>
- 🩹 **[mesh-repair-mcp](https://github.com/alphadl/mesh-repair-mcp)** `🌱 社区创造 · @alphadl` · `★ 132` · `mcp` · `🔀 跨领域: +3d-game` — 本地 3D 网格修复 MCP Server，支持检测并修复 Blender/STL/OBJ 非流形边、孔洞与法线翻转并预览
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 当 AI 生成或扫描得到的 STL/OBJ 存在破面、非流形边无法切片 3D 打印时，让 Agent 自动诊断修复。
  - 🚫 **禁止退化**: 不要把未经流形检查与法线修复的 AI 生成网格直接发给 3D 打印切片软件导致悬空错层。
  - 💻 **快速调用**: `git clone https://github.com/alphadl/mesh-repair-mcp  # local 3D mesh repair MCP`
  </details>
- 🎥 **[splat-walkthrough](https://github.com/michaelrubloff/splat-walkthrough)** `🌱 社区创造 · @michaelrubloff` · `★ 169` · `workflow` · `🔀 跨领域: +3d-game, web-av` — 将 3D Gaussian Splatting 场景编导为完全可控运镜视频的 Coding Agent Skill（对接 Remotion）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要把实景扫描的 3DGS 点云资产做成丝滑电影级运镜漫游宣传片而非静态网页截图时使用。
  - 🚫 **禁止退化**: 不要靠人工在网页里手拖鼠标录屏来制作晃动卡顿的 3DGS 场景展示视频。
  - 💻 **快速调用**: `npx skills add michaelrubloff/splat-walkthrough  # controllable 3DGS walkthrough video skill`
  </details>
- 📱 **[dsh-Go](https://github.com/ccch1mneyyy/dsh-Go)** `🌱 社区创造 · @ccch1mneyyy` · `★ 59.8k` · `workflow` — DeepSeek Harness 移动端与远程控制伴侣，在手机端运行或随时遥控电脑端 Agent 会话
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在手机端随时查看、审批或远程遥控本地电脑上运行的 DeepSeek Harness Agent 团队时使用。
  - 🚫 **禁止退化**: 不要靠裸 SSH 终端在手机小屏上硬敲长命令管理长时间运行的本地 Agent 会话。
  - 💻 **快速调用**: `git clone https://github.com/ccch1mneyyy/dsh-Go.git && cd dsh-Go`
  </details>
- 🖥️ **[DSH Desktop](https://github.com/anywhere-labs/dsh-desktop)** `🌱 社区创造 · @anywhere-labs` · `★ 37.8k` · `workflow` — 基于“万物皆插件”架构打造的 DeepSeek Harness 现代化桌面端工作台
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要图形化桌面端统一管理 DeepSeek Harness 插件、多 Agent 会话与上下文面板时使用。
  - 🚫 **禁止退化**: 不要在多个零散终端窗口之间手动来回切换监控复杂的插件化 Agent 团队。
  - 💻 **快速调用**: `git clone https://github.com/anywhere-labs/dsh-desktop.git && git submodule update --init --recursive`
  </details>
- 🎬 **[anything2explainer](https://github.com/Vincentwei1021/anything2explainer)** `🌱 社区创造 · @Vincentwei1021` · `★ 4.1k` · `workflow` · `🔀 跨领域: +web-av` — 主题进、配音科普视频出的 Coding Agent 技能，自动生成黑底动态图形讲解视频与 TTS 旁白
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要把任意技术概念、论文或话题一键转为结构清晰、带旁白的黑底动态图形讲解短视频时使用。
  - 🚫 **禁止退化**: 不要把纯文字摘要直接录屏或拼成毫无视觉层次的静态白板图片。
  - 💻 **快速调用**: `git clone https://github.com/Vincentwei1021/anything2explainer.git`
  </details>
- 📈 **[CNEquity](https://github.com/rootSunc/CNEquity)** `🌱 社区创造 · @rootSunc` · `★ 1.2k` · `mcp` · `🔀 跨领域: +data-docs` — 开源中国 A 股本地量化数据湖（86 个日更数据集，涵盖行情、财务、期货、资金流向与宏观，Python/SQL/AI 直查）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要面向沪深京 A 股量化研究、回测与基本面分析，让 Agent 通过本地 SQL/Python 稳定查询可复现数据时使用。
  - 🚫 **禁止退化**: 不要每次分析都现爬易限流、口径不统一且缺失复权因子的第三方网页股票接口。
  - 💻 **快速调用**: `pip install cnequity`
  </details>
- 📊 **[google-trends-for-agent](https://github.com/meka-im/google-trends-for-agent)** `🌱 社区创造 · @meka-im` · `★ 682` · `mcp` · `🔀 跨领域: +data-docs` — 面向 AI Agent 的开源 MIT Google Trends 替代工具（CLI + MCP，基于 59 个基准锚点校准日级搜索量）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Agent 获取经过校准的搜索趋势与市场热度数据、避免传统 pytrends 频繁 429 报错时使用。
  - 🚫 **禁止退化**: 不要用早已频繁失效的旧版 pytrends 爬虫或拍脑袋估算关键词搜索热度。
  - 💻 **快速调用**: `npx -y -p google-trends-for-agent gtfa snapshot Sora --geo US --json --pretty`
  </details>
- 🦴 **[Rigby2D](https://github.com/jaisurya-dev-art/rigby2d)** `🌱 社区创造 · @jaisurya-dev-art` · `★ 593` · `mcp` · `🔀 跨领域: +3d-game, web-av` — 开源 2D 骨骼动画编辑器（支持分层 PSD 自动绑骨、关键帧动画与游戏/影视导出 + MCP）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要将分层立绘 PSD 快速自动绑定 2D 骨骼并导出流畅角色动画用于游戏或短视频时使用。
  - 🚫 **禁止退化**: 不要为了流畅 2D 角色动作逐帧重画几十张序列帧雪碧图。
  - 💻 **快速调用**: `git clone https://github.com/jaisurya-dev-art/rigby2d.git`
  </details>
- 👁️ **[OpenLive](https://github.com/katipally/openlive)** `🌱 社区创造 · @katipally` · `★ 447` · `cli` · `🔀 跨领域: +web-av, dev-infra` — 开源端侧实时语音 + 视觉交互层，可接入任意模型或 Coding Agent 实现边看边聊协作
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要给本地 Coding Agent 或自定义模型叠加端侧实时看屏 + 语音对话交互层时使用。
  - 🚫 **禁止退化**: 不要靠反复手动截屏粘贴到聊天框来让模型理解动态界面变化。
  - 💻 **快速调用**: `git clone https://github.com/katipally/openlive.git`
  </details>
- 🎨 **[world-taste](https://github.com/StarKnightt/world-taste)** `🌱 社区创造 · @StarKnightt` · `★ 411` · `workflow` · `🔀 跨领域: +3d-game, web-av` — 赋予 Coding Agent 3D 世界审美指导、真实参考规范与浏览器视觉验收闭环的 Three.js Skill
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 当 Agent 写出的 Three.js 场景光照平淡、比例失调或“塑料感”重，需要美术指导与浏览器视觉自检时使用。
  - 🚫 **禁止退化**: 不要在没有任何光照/色彩参考与渲染截图验收的情况下交付粗糙的默认灰盒 3D 场景。
  - 💻 **快速调用**: `npx skills add StarKnightt/world-taste`
  </details>
- 🏠 **[3D New Era AI](https://github.com/3dneweraai/3d-new-era-ai)** `🌱 社区创造 · @3dneweraai` · `★ 408` · `mcp` · `🔀 跨领域: +3d-game` — 纯 Rust 编写的开源户型设计与室内 3D 编辑器（Sweet Home 3D 现代替代，支持 AI 对话驱动建筑布局）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要通过自然语言与 Agent 协作绘制建筑平面图、家具排布并实时生成三维室内漫游视图时使用。
  - 🚫 **禁止退化**: 不要用通用多边形建模工具从零手拼墙体门窗尺寸来做室内户型方案。
  - 💻 **快速调用**: `git clone https://github.com/3dneweraai/3d-new-era-ai.git`
  </details>
- 📽️ **[oil-slide](https://github.com/oil-oil/oil-slide)** `🌱 社区创造 · @oil-oil` · `★ 342` · `workflow` · `🔀 跨领域: +web-av` — 面向 Agent 的视觉优先演示文稿生成 Skill（先按整页视觉设计成图，再高保真重建可编辑幻灯片）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Agent 产出超越普通单调文字模板、具备强视觉构图与设计张力的演示文稿时使用。
  - 🚫 **禁止退化**: 不要直接用千篇一律的纯标题+五条项目符号模板敷衍高规格视觉演示。
  - 💻 **快速调用**: `npx skills add oil-oil/oil-slide`
  </details>
- ✏️ **[SketchCraft](https://github.com/jasonsutter87/sketchcraft)** `🌱 社区创造 · @jasonsutter87` · `★ 306` · `mcp` · `🔀 跨领域: +3d-game` — 开源 SketchUp 风格推拉（Push/Pull）3D 建模器，支持脚本化轮廓拉伸与 Agent 协作
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要快速进行建筑体块、家具木工或直觉化轮廓推拉三维建模并支持脚本化控制时使用。
  - 🚫 **禁止退化**: 不要为了简单的轮廓拉伸与体块推敲去配置复杂的高级 NURBS/曲面管线。
  - 💻 **快速调用**: `git clone https://github.com/jasonsutter87/sketchcraft.git`
  </details>
- 🖥️ **[agent-desktop-fleet](https://github.com/CodeGeek04/agent-desktop-fleet)** `🌱 社区创造 · @CodeGeek04` · `★ 277` · `mcp` · `🔀 跨领域: +dev-infra` — 在本地电脑并发运行多个轻量隔离 Linux MicroVM 桌面的 AI Agent 沙箱集群 MCP
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要并发运行多个 Computer-Use / 桌面操作 Agent 且每个 Agent 拥有独立隔离图形桌面时使用。
  - 🚫 **禁止退化**: 不要让多个桌面自动化 Agent 争抢宿主机唯一鼠标焦点或污染个人真实桌面环境。
  - 💻 **快速调用**: `curl -fsSL https://raw.githubusercontent.com/CodeGeek04/agent-desktop-fleet/main/install.sh | sh`
  </details>
- ⚡ **[OpenECraft](https://github.com/nilres/OpenECraft)** `🌱 社区创造 · @nilres` · `★ 213` · `mcp` · `🔀 跨领域: +3d-game` — 纯 Rust 编写的开源电气 CAE 编辑器（原理图绘制、BOM 报表与 3D 电气柜布局 + MCP）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要绘制工业电气原理图、自动生成线号/BOM 报表并同步预览 3D 机柜布局时使用。
  - 🚫 **禁止退化**: 不要用普通流程图软件画缺少电气连接关系与自动清单校验的工业原理图。
  - 💻 **快速调用**: `cargo run --release -p openecraft`
  </details>
- 🛡️ **[game-release-guard](https://github.com/huangzhuzhu75-bit/game-release-guard)** `🌱 社区创造 · @huangzhuzhu75-bit` · `★ 182` · `mcp` · `🔀 跨领域: +3d-game, dev-infra` — 面向 Unity / Godot / Unreal / Cocos / GameMaker 的游戏发布安全加固 MCP（去符号、防反编译、构筑校验）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 在打包发布商业游戏客户端前，需要自动化清理调试符号、检测敏感配置泄漏并做构建加固时使用。
  - 🚫 **禁止退化**: 不要把保留完整调试符号、明文测试密钥或未加固脚本的 Debug 风格构建包直接上架。
  - 💻 **快速调用**: `git clone https://github.com/huangzhuzhu75-bit/game-release-guard.git`
  </details>
- 🧍 **[ai-3d-character-pipeline](https://github.com/bakboem/ai-3d-character-pipeline)** `🌱 社区创造 · @bakboem` · `★ 160` · `mcp` · `🔀 跨领域: +3d-game, web-av` — 文本直出 60fps WebGPU 就绪绑定与动画 3D 角色管线（~1.1MB GLB，串联 Codex/Tripo/Blender/Mixamo）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要端到端把文本设定转为带骨骼动作、体积控制在 ~1MB 级可直接跑在网页的 3D 角色资产时使用。
  - 🚫 **禁止退化**: 不要把未经绑定压缩、高达上百 MB 的静态 AI 裸模直接丢进浏览器动画场景。
  - 💻 **快速调用**: `git clone https://github.com/bakboem/ai-3d-character-pipeline.git`
  </details>
- 🗣️ **[Libra-TTS](https://github.com/ekambrar100/Libra-TTS)** `🌱 社区创造 · @ekambrar100` · `★ 100` · `model` · `🔀 跨领域: +web-av` — 仅 0.3B 参数、支持 16 种语言与 8 种音色的超实时多语种开源语音合成模型（Mac/PC 本地流畅运行）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在普通笔记本或单机环境以超实时速度合成中/英/日等 16 语种语音且显存预算紧张时使用。
  - 🚫 **禁止退化**: 不要为了常规多语种轻量配音强行部署占用数十 GB 显存的超大参数语音模型。
  - 💻 **快速调用**: `pip install 'libra-tts[ja] @ git+https://github.com/ekambrar100/Libra-TTS'`
  </details>

### 📊 数据工程、检索、科学计算与文档解析 (`data-docs` · 29 — 🏛️ 官方 19 / 🌱 社区 10)

_覆盖 GB 级表格分析（DuckDB/Polars）、高精度 PDF/OCR 文档解析、BM25+向量混合检索、科学计算与可编程出版级排版。_

#### 🏛️ 官方出品与核心上游（Official）

- 📐 **[Python + NumPy + SciPy](https://github.com/scipy/scipy)** `🏛️ 官方出品 · NumPy & SciPy Core` · `★ 15.3k` · `library` · `🔀 跨领域: +agent-ops, 3d-game` — 向量化数值计算、线性代数、信号处理、统计建模与最优化求解
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要进行矩阵运算、数值积分、插值拟合、几何/物理仿真计算或音频/信号滤波分析时使用。
  - 🚫 **禁止退化**: 不要用纯 Python 嵌套 for 循环手写矩阵乘法、FFT 或数值优化器导致性能暴跌与精度缺陷。
  - 💻 **快速调用**: `pip install numpy scipy`
  </details>
- 📊 **[Apache ECharts](https://github.com/apache/echarts)** `🏛️ 官方出品 · Apache Software Foundation` · `★ 68.0k` · `library` · `🔀 跨领域: +web-av` — 企业级开源数据可视化图表库，内置数十种统计图表、大屏地图、大数据采样与交互联动
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要快速交付折线/柱状/K线/桑基/关系图、大屏联动刷选或十万点级 Canvas 统计图表时使用。
  - 🚫 **禁止退化**: 不要为了常见统计图表从零手算 SVG 坐标轴、刻度格式化与 Tooltip 碰撞避让。
  - 💻 **快速调用**: `npm install echarts`
  </details>
- 📈 **[D3.js](https://github.com/d3/d3)** `🏛️ 官方出品 · Observable / Mike Bostock` · `★ 114.1k` · `library` · `🔀 跨领域: +web-av` — 数据驱动文档与底层可视化原语库（比例尺、力导向图、地理投影、树图与定制信息图）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要构建非标定制信息图、复杂力导向网络、层次打包图或精确地理投影算法时使用。
  - 🚫 **禁止退化**: 不要在非标拓扑/信息图上硬改现成图表库配置项，也不要手写不稳定的弹簧斥力物理循环。
  - 💻 **快速调用**: `npm install d3`
  </details>
- 🧜 **[Mermaid](https://github.com/mermaid-js/mermaid)** `🏛️ 官方出品 · Mermaid.js` · `★ 91.5k` · `library` · `🔀 跨领域: +web-av` — 基于文本声明的流程图、时序图、ER 图、状态机与架构图渲染引擎（原生兼容 Markdown）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Agent 用版本可控的纯文本声明自动生成清晰架构图、时序图或数据库 ER 图时使用。
  - 🚫 **禁止退化**: 不要手画易错位的 ASCII 字符框线图，也不要手动硬算绝对坐标拼装连线 SVG。
  - 💻 **快速调用**: `npm install mermaid  # or npx @mermaid-js/mermaid-cli -i in.mmd -o out.svg`
  </details>
- 🔺 **[Trimesh](https://github.com/mikedh/trimesh)** `🏛️ 官方出品 · Michael Dawson-Haggerty` · `★ 3.8k` · `library` · `🔀 跨领域: +3d-game` — 纯 Python 三角网格加载、水密性检查、体积/碰撞体计算、布尔运算与 STL/OBJ/GLB 转换库
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在 Python 后端或数据脚本中快速检测 3D 模型水密性、计算包围盒/体积、切片或格式转换时使用。
  - 🚫 **禁止退化**: 不要仅为读取网格顶点数、算体积或检查法线方向就启动整套 Blender 进程。
  - 💻 **快速调用**: `pip install 'trimesh[easy]'`
  </details>
- ☁️ **[Open3D](https://github.com/isl-org/Open3D)** `🏛️ 官方出品 · Intel ISL / Open3D` · `★ 14.3k` · `library` · `🔀 跨领域: +3d-game` — 现代三维点云处理、配准（ICP）、表面重建（Poisson/TSDF）与 RGB-D 传感器数据处理库
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要处理激光雷达（LiDAR）点云滤波、多视角点云配准、泊松表面重建或深度图转网格时使用。
  - 🚫 **禁止退化**: 不要用纯 Python 列表循环手写 K-D 树近邻搜索与点云法向量估计。
  - 💻 **快速调用**: `pip install open3d`
  </details>
- 📉 **[dbt-charts](https://github.com/dbt-labs/dbt-charts)** `🏛️ 官方出品 · dbt Labs` · `★ 616` · `workflow` · `🔀 跨领域: +agent-ops` — dbt 官方推出的声明式 YAML 数据看板规范，让 AI Agent 可直接用版本化 YAML + SQL 构建可审查图表
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在 dbt 数据仓库之上让 Agent 自动生成可 Git Diff、可复现的指标看板而非一次性截图时使用。
  - 🚫 **禁止退化**: 不要让 Agent 在 BI 界面手动点选不可版本化的看板或硬编码脱离数仓口径的 SQL 碎片。
  - 💻 **快速调用**: `pip install dbt-charts  # declarative YAML dashboards over dbt SQL`
  </details>
- 🦆 **[DuckDB](https://github.com/duckdb/duckdb)** `🏛️ 官方出品 · DuckDB Foundation` · `★ 44.0k` · `cli` · `🔀 跨领域: +agent-ops` — 进程内高性能列式分析型数据库，无需建库即可直接用 SQL 秒级查询 GB 级 Parquet/CSV/JSON/远程 S3
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Agent 对大体积 CSV/Parquet/JSONL 执行复杂聚合、多表 JOIN、窗口函数或格式转换时优先使用。
  - 🚫 **禁止退化**: 不要用 pandas.read_csv 把数 GB 文件全量读进内存导致 OOM，也不必为一次性分析启动整套 Postgres 集群。
  - 💻 **快速调用**: `duckdb -c "SELECT * FROM 'data/*.parquet' LIMIT 10;"`
  </details>
- 🐻‍❄️ **[Polars](https://github.com/pola-rs/polars)** `🏛️ 官方出品 · Polars` · `★ 40.8k` · `library` · `🔀 跨领域: +agent-ops` — Rust 编写的多线程列式 DataFrame 引擎，支持惰性查询优化（LazyFrame）与流式处理超内存大表
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在 Python 数据管线中对百万至亿级行表格做高速清洗、特征工程与 ETL（比 Pandas 快 5–50 倍）时使用。
  - 🚫 **禁止退化**: 不要在百万行以上数据清洗中使用 Pandas 逐行 apply(lambda) 导致单核阻塞数十分钟。
  - 💻 **快速调用**: `uv add polars`
  </details>
- 📑 **[Docling](https://github.com/docling-project/docling)** `🏛️ 官方出品 · IBM / LF AI (docling-project)` · `★ 72.1k` · `cli` · `🔀 跨领域: +agent-ops` — IBM 开源的高精度文档解析引擎，将复杂多栏 PDF、扫描件、DOCX、PPTX 精准还原为保留表格结构的 Markdown/JSON
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要解析含复杂跨页表格、公式、多栏排版的论文/财报/合同 PDF 喂给 Agent 或 RAG 管线时使用。
  - 🚫 **禁止退化**: 不要用仅抽纯文本流的简单库（如老旧 pypdf 裸提取）把多栏排版和财务报表搅成乱序字符流。
  - 💻 **快速调用**: `docling report.pdf --to md`
  </details>
- 📝 **[MarkItDown](https://github.com/microsoft/markitdown)** `🏛️ 官方出品 · Microsoft` · `★ 202.4k` · `cli` · `🔀 跨领域: +agent-ops` — 微软开源的轻量文档转 Markdown 工具，一键将 Office（Word/Excel/PPT）、PDF、HTML、音频转为 LLM 友好文本
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要极速将各类日常办公附件（Word/Excel/PPT/HTML）统一转为低 Token 消耗的 Markdown 给 Agent 阅读时使用。
  - 🚫 **禁止退化**: 不要把原始 XML/二进制 Office 文件或满是样板标签的裸 HTML 直接塞进模型上下文。
  - 💻 **快速调用**: `pip install 'markitdown[all]' && markitdown deck.pptx > deck.md`
  </details>
- 📄 **[Typst](https://github.com/typst/typst)** `🏛️ 官方出品 · Typst GmbH` · `★ 57.9k` · `cli` · `🔀 跨领域: +web-av` — Rust 编写的现代可编程排版引擎，毫秒级增量编译出版级 PDF、数学公式、简历与技术白皮书
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Agent 稳定生成精美排版 PDF、数学文档、技术规范或动态数据报告（比 LaTeX 语法更简洁且编译快百倍）时使用。
  - 🚫 **禁止退化**: 不要在无复杂宏包历史包袱的新报告里硬写动辄数千行脆弱的 LaTeX 报错样板或低质 HTML 打印截图。
  - 💻 **快速调用**: `typst compile report.typ report.pdf`
  </details>
- 📚 **[PyMuPDF (fitz)](https://github.com/pymupdf/PyMuPDF)** `🏛️ 官方出品 · Artifex Software` · `★ 11.3k` · `library` — 基于 C 库 MuPDF 的极速 Python PDF 读写、页面渲染转图、表单操作与区域文字坐标提取工具
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要毫秒级按坐标抽取 PDF 文本块、将 PDF 页面渲染为高清 PNG 给视觉模型审阅或批量拆分/加密 PDF 时使用。
  - 🚫 **禁止退化**: 不要用纯 Python 慢速解析器逐页渲染上百页 PDF 导致内存飙升和超时。
  - 💻 **快速调用**: `pip install pymupdf pymupdf4llm`
  </details>
- 🧲 **[Qdrant](https://github.com/qdrant/qdrant)** `🏛️ 官方出品 · Qdrant` · `★ 36.1k` · `infra` · `🔀 跨领域: +agent-ops` — 纯 Rust 编写的生产级向量数据库，原生支持稠密+稀疏混合检索（BM25+Vector）、载荷过滤与量化加速
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要为线上多租户 RAG 或大规模 Agent 长期记忆提供毫秒级百万向量混合检索与精确元数据过滤时使用。
  - 🚫 **禁止退化**: 不要在十万级以上向量规模下还用内存暴力余弦相似度循环或无过滤能力的简陋文件索引。
  - 💻 **快速调用**: `docker run -p 6333:6333 qdrant/qdrant`
  </details>
- ⚡ **[LanceDB](https://github.com/lancedb/lancedb)** `🏛️ 官方出品 · LanceDB` · `★ 12.1k` · `library` · `🔀 跨领域: +agent-ops` — 基于 Lance 列式格式的嵌入式/无服务器多模态向量数据库，无需独立运维服务即可持久化存储向量与原始媒体
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在本地应用、桌面 Agent 或无状态 Serverless 函数中零运维持久化百万级向量与全文索引时使用。
  - 🚫 **禁止退化**: 不要为了单机桌面或嵌入式 Agent 项目强制要求用户额外安装和维护重型分布式数据库集群。
  - 💻 **快速调用**: `pip install lancedb`
  </details>
- 🔄 **[Pandoc](https://github.com/jgm/pandoc)** `🏛️ 官方出品 · John MacFarlane` · `★ 47.3k` · `cli` · `🔀 跨领域: +dev-infra` — 文档格式转换瑞士军刀，支持 Markdown、DOCX、LaTeX、EPUB、RST、HTML 与学术引文（CSL）双向无损互转
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在学术论文、技术文档与出版格式之间执行带目录、脚注和 BibTeX 引文的批量转换时使用。
  - 🚫 **禁止退化**: 不要手写正则替换脚本去把 Markdown 强行转成 DOCX 或 LaTeX 导致嵌套列表与转义符全乱。
  - 💻 **快速调用**: `pandoc report.md -o report.docx --toc --citeproc`
  </details>
- 🔥 **[Firecrawl](https://github.com/firecrawl/firecrawl)** `🏛️ 官方出品 · Firecrawl (Mendable)` · `★ 221.2k` · `mcp` · `🔀 跨领域: +dev-infra, agent-ops` — 专为 AI Agent 打造的网页抓取与全站爬网引擎，将动态网页自动清洗为干净 Markdown 与结构化 JSON
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要将文档站点、竞品官网或动态页面批量清洗为低噪 Markdown/Schema 数据喂给 Agent 时使用。
  - 🚫 **禁止退化**: 不要把包含上万行导航栏、脚本和广告标签的原始 HTML 直接灌入上下文浪费 80% Token。
  - 💻 **快速调用**: `npx -y firecrawl-mcp  # or self-host via docker compose`
  </details>
- ⚡ **[ripgrep (rg)](https://github.com/BurntSushi/ripgrep)** `🏛️ 官方出品 · Andrew Gallant (BurntSushi)` · `★ 71.1k` · `cli` · `🔀 跨领域: +dev-infra` — Rust 编写的超高速递归代码搜索工具，自动尊重 .gitignore 并跳过二进制文件（Coding Agent 搜索标配）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在大型代码库中毫秒级定位符号、报错文本或配置项且避免扫进 node_modules/.git 时首选使用。
  - 🚫 **禁止退化**: 不要使用不忽略 node_modules 和编译产物的裸 grep -rn 刷爆上下文输出。
  - 💻 **快速调用**: `rg -n --glob '*.ts' 'createRouter' src/`
  </details>
- 🔧 **[jq](https://github.com/jqlang/jq)** `🏛️ 官方出品 · jqlang` · `★ 36.6k` · `cli` · `🔀 跨领域: +dev-infra` — 轻量级命令行 JSON 查询、切片、过滤与结构重组处理器（Shell 与 API 调试必备）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在终端里从庞大的 API JSON 或日志文件里精准抽取关键字段，减少喂给 Agent 的冗余 Token 时使用。
  - 🚫 **禁止退化**: 不要用 awk/sed/grep 正则去硬切嵌套 JSON，也不要把未裁剪的数万行 JSON 全量打印进上下文。
  - 💻 **快速调用**: `jq '.items[] | {name: .full_name, stars: .stargazers_count}' resp.json`
  </details>

#### 🌱 社区创造（Community Skills / MCP / 原生引擎）

- 🔎 **[XERJ](https://github.com/xerj-org/xerj)** `🌱 社区创造 · @xerj-org` · `★ 27.5k` · `mcp` · `🔀 跨领域: +agent-ops` — 单文件纯 Rust 混合检索引擎与 MCP Server（对代码、文档、JSONL/CSV 与 PDF 提供 BM25 + 向量检索）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要为 Agent 提供本地低延迟海量代码库、日志、表格或 PDF 混合全文+语义检索（免重型数据库部署）时使用。
  - 🚫 **禁止退化**: 不要对上百 MB 的日志或 PDF 目录反复跑全量 grep 塞爆上下文，也不必为轻量本地检索额外部署整套分布式集群。
  - 💻 **快速调用**: `curl -fsSL https://xerj.org/get | sh -s -- --with-model`
  </details>
- 🧭 **[Trail-Code](https://github.com/trailhq/Trail-Code)** `🌱 社区创造 · @trailhq` · `★ 11.8k` · `mcp` · `🔀 跨领域: +agent-ops, dev-infra` — 面向团队所有 Coding Agent（Claude Code/Cursor/Codex）的共享持久化工程记忆 MCP
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让团队内不同成员与不同 Coding Agent 共享架构决策、踩坑记录与代码库上下文记忆时使用。
  - 🚫 **禁止退化**: 不要让团队成员每天在各自新会话里反复重新向 Agent 解释相同的业务约定与历史坑点。
  - 💻 **快速调用**: `git clone https://github.com/trailhq/Trail-Code  # shared coding-agent memory MCP`
  </details>
- 🗺️ **[aoci-code](https://github.com/aoci-spec/aoci-code)** `🌱 社区创造 · @aoci-spec` · `★ 3.3k` · `mcp` · `🔀 跨领域: +agent-ops, dev-infra` — 可随 Git 版本演进的代码库与数据库 Schema 持久地图 MCP，降低大型仓库上下文检索成本
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 在大型业务仓库中需要让 Agent 一眼看清模块依赖、表结构关系而无需反复全仓扫文件时使用。
  - 🚫 **禁止退化**: 不要在每次新对话开始时都让 Agent 重新 ls/grep 上千个文件去猜测表结构和模块边界。
  - 💻 **快速调用**: `git clone https://github.com/aoci-spec/aoci-code  # Git-versioned codebase & DB map MCP`
  </details>
- 🧠 **[agent-memory](https://github.com/tigerless-labs/agent-memory)** `🌱 社区创造 · @tigerless-labs` · `★ 3.1k` · `mcp` · `🔀 跨领域: +agent-ops` — 以纯 Markdown 为单一事实来源的本地持久化 Agent 长期记忆运行时与 MCP Server
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要人类可直接打开编辑、Git 托管且支持本地排序检索的透明 Agent 长期记忆层时使用。
  - 🚫 **禁止退化**: 不要把关键用户偏好与项目经验锁进不透明、无法人工纠错的私有黑盒向量库里。
  - 💻 **快速调用**: `git clone https://github.com/tigerless-labs/agent-memory  # Markdown-first local memory MCP`
  </details>
- 🖥️ **[Navop](https://github.com/feigeCode/navop)** `🌱 社区创造 · @feigeCode` · `★ 2.4k` · `cli` · `🔀 跨领域: +dev-infra, agent-ops` — 基于 Rust + GPUI 构建的原生极速数据库、服务器与 AI 一体化桌面工作台（零 Electron 负担）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要低内存、毫秒启动的一体化原生数据库/SSH 运维客户端并联动 AI 辅助查询时使用。
  - 🚫 **禁止退化**: 不要同时打开三四个各占 1GB 内存的 Electron 数据库/终端客户端拖慢开发机。
  - 💻 **快速调用**: `git clone https://github.com/feigeCode/navop  # Rust + GPUI DB & server workspace`
  </details>
- 🧵 **[Weavon](https://github.com/weavon/weavon)** `🌱 社区创造 · @weavon` · `★ 1.3k` · `cli` · `🔀 跨领域: +dev-infra` — 安全 Rust 编写的 Pandoc 3.14 无缝替代品（支持 56 种输入、83 种输出格式、Lua 5.4 与引文）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在 CI 或高频文档转换管线中获得比传统 Haskell 版 Pandoc 更小体积、更快冷启动的格式转换时使用。
  - 🚫 **禁止退化**: 不要在轻量容器镜像里为了常规 Markdown/DOCX/HTML 转换塞入庞大的多百 MB 传统排版依赖。
  - 💻 **快速调用**: `git clone https://github.com/weavon/weavon  # safe Rust drop-in Pandoc replacement`
  </details>
- 📚 **[SkillCorpus](https://github.com/EverMind-AI/SkillCorpus)** `🌱 社区创造 · @EverMind-AI` · `★ 719` · `workflow` · `🔀 跨领域: +agent-ops` — 将分散的 SKILL.md 文件整理为可检索、可评测语料库的开源 Agent Skill 检索与评测基础设施
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 当组织内积累了数十至上百个 SKILL.md，需要统一索引检索、对比召回率与自动化路由评测时使用。
  - 🚫 **禁止退化**: 不要把上百个 SKILL.md 全量硬塞进系统提示词导致上下文爆炸与指令互相覆盖。
  - 💻 **快速调用**: `git clone https://github.com/EverMind-AI/SkillCorpus  # SKILL.md corpus & retrieval eval`
  </details>
- 📑 **[pdfctx](https://github.com/StanislavV01/pdfctx)** `🌱 社区创造 · @StanislavV01` · `★ 687` · `mcp` · `🔀 跨领域: +agent-ops` — 面向 AI Agent 的高精度文档检索 MCP（支持 PDF/Word/PPT/HTML，低成本复现高分财报问答精度）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Agent 对长篇财报、研报 PDF、PPTX 做精准页级/段落级上下文检索而不塞爆窗口时使用。
  - 🚫 **禁止退化**: 不要把 200 页 PDF 整篇转成纯文本直接塞进对话窗口导致关键表格被截断遗忘。
  - 💻 **快速调用**: `git clone https://github.com/StanislavV01/pdfctx  # document retrieval MCP`
  </details>
- 📈 **[CNEquity](https://github.com/rootSunc/CNEquity)** `🌱 社区创造 · @rootSunc` · `★ 1.2k` · `mcp` · `🔀 跨领域: +agent-ops` — 开源中国 A 股本地量化数据湖（86 个日更数据集，涵盖行情、财务、期货、资金流向与宏观，Python/SQL/AI 直查）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要面向沪深京 A 股量化研究、回测与基本面分析，让 Agent 通过本地 SQL/Python 稳定查询可复现数据时使用。
  - 🚫 **禁止退化**: 不要每次分析都现爬易限流、口径不统一且缺失复权因子的第三方网页股票接口。
  - 💻 **快速调用**: `pip install cnequity`
  </details>
- 📊 **[google-trends-for-agent](https://github.com/meka-im/google-trends-for-agent)** `🌱 社区创造 · @meka-im` · `★ 682` · `mcp` · `🔀 跨领域: +agent-ops` — 面向 AI Agent 的开源 MIT Google Trends 替代工具（CLI + MCP，基于 59 个基准锚点校准日级搜索量）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Agent 获取经过校准的搜索趋势与市场热度数据、避免传统 pytrends 频繁 429 报错时使用。
  - 🚫 **禁止退化**: 不要用早已频繁失效的旧版 pytrends 爬虫或拍脑袋估算关键词搜索热度。
  - 💻 **快速调用**: `npx -y -p google-trends-for-agent gtfa snapshot Sora --geo US --json --pretty`
  </details>

### 🛠️ 浏览器自动化、沙箱安全与工程效能 (`dev-infra` · 44 — 🏛️ 官方 25 / 🌱 社区 19)

_覆盖 Agent 专用无头浏览器、代码隔离沙箱、超高速 Rust 代码搜索与 AST 语法树重构、现代运行时与性能安全审计。_

#### 🏛️ 官方出品与核心上游（Official）

- 🤖 **[Codex + Agent Workflow](https://github.com/openai/codex)** `🏛️ 官方出品 · OpenAI` · `★ 138.8k` · `workflow` · `🔀 跨领域: +agent-ops` — 多步骤代码工程生成、仓库级重构、自动化测试验证与可编排 Agent 工作流
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Coding Agent 在隔离沙箱中规划、改代码、跑测试、调用 MCP 工具并形成闭环交付时使用。
  - 🚫 **禁止退化**: 不要把跨文件复杂工程塞进单次无工具、无验证的一次性对话补全里盲目输出。
  - 💻 **快速调用**: `codex exec --full-auto 'Run tests and fix failing modules'`
  </details>
- ▲ **[Next.js](https://github.com/vercel/next.js)** `🏛️ 官方出品 · Vercel` · `★ 144.1k` · `library` · `🔀 跨领域: +web-av` — 构建支持服务端渲染（SSR）、静态生成、API 路由与 SEO 优化的全栈 React Web 应用
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要首屏 SEO、服务端数据预取、全栈路由或生产级 React Web 交付时使用。
  - 🚫 **禁止退化**: 不要用纯客户端 SPA 硬做强 SEO 内容站，也不要手写脆弱的自定义 Express+React SSR 胶水。
  - 💻 **快速调用**: `npx create-next-app@latest`
  </details>
- ⬇️ **[yt-dlp](https://github.com/yt-dlp/yt-dlp)** `🏛️ 官方出品 · yt-dlp Maintainers` · `★ 216.1k` · `cli` · `🔀 跨领域: +web-av` — 支持上千个音视频站点的命令行媒体、字幕与元数据提取工具（FFmpeg 流水线前置标配）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要拉取公开视频/播客音轨、字幕文件或流媒体元信息供后续 WhisperX/FFmpeg 分析处理时使用。
  - 🚫 **禁止退化**: 不要手写脆弱的页面 HTML 正则去扒 HLS/DASH 视频分片直链。
  - 💻 **快速调用**: `yt-dlp -f 'bv*+ba/b' --write-auto-subs --sub-lang en,zh <URL>`
  </details>
- 🪄 **[ImageMagick](https://github.com/ImageMagick/ImageMagick)** `🏛️ 官方出品 · ImageMagick Studio` · `★ 18.1k` · `cli` · `🔀 跨领域: +web-av` — 命令行全能图像批处理引擎，支持 200+ 格式互转、拼图、水印、色彩空间转换与 GIF/WebP 优化
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在脚本或 CI 中批量转格式、裁切拼图、生成雪碧图或处理 CMYK/TIFF/ICO 等专业图像格式时使用。
  - 🚫 **禁止退化**: 不要在 Shell 流水线里仅为缩放/转格式就启动整套浏览器截图或重型 GUI 图像软件。
  - 💻 **快速调用**: `magick input.png -resize 1200x -strip -quality 85 output.webp`
  </details>
- 🔪 **[Sharp (libvips)](https://github.com/lovell/sharp)** `🏛️ 官方出品 · Lovell Fuller / libvips` · `★ 32.9k` · `library` · `🔀 跨领域: +web-av` — 基于 libvips 的 Node.js 高性能流式图像处理库，比传统方案快 4-5 倍且内存占用极低
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在 Node.js/TypeScript 后端或构建管线中高速批量压缩、生成多分辨率缩略图与 AVIF/WebP 时使用。
  - 🚫 **禁止退化**: 不要在 Node.js 服务端用纯 JS 像素解码库或浏览器 Canvas 模拟来处理高并发图片缩放。
  - 💻 **快速调用**: `npm install sharp`
  </details>
- 🤖 **[Godot Engine CLI](https://github.com/godotengine/godot)** `🏛️ 官方出品 · Godot Foundation` · `★ 122.3k` · `cli` · `🔀 跨领域: +3d-game` — 完全开源轻量的 2D/3D 游戏引擎，原生支持无头 CLI 构建、文本化 .tscn 场景（极度友好 Agent 读写）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要轻量开源、无版权税、且让 Coding Agent 直接读写文本化场景与 GDScript/C# 自动化打包的游戏项目时使用。
  - 🚫 **禁止退化**: 不要为了中小型 2D/3D 独立游戏或原型验证强行引入数十 GB 的重型专有引擎栈。
  - 💻 **快速调用**: `godot --headless --path . --export-release 'Web' build/index.html`
  </details>
- 📐 **[OpenSCAD](https://github.com/openscad/openscad)** `🏛️ 官方出品 · OpenSCAD Project` · `★ 10.9k` · `cli` · `🔀 跨领域: +3d-game` — 老牌声明式脚本参数化实体 CAD 编译器，支持命令行批量传参编译 STL/3MF/DXF 工程件
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要维护已有 .scad 参数化库（如 BOSL2 齿轮/螺纹生态）并通过命令行批量生成变体 STL 时使用。
  - 🚫 **禁止退化**: 不要在需要严格毫米级螺纹/齿轮公差的参数化零件上靠手工拖拽多边形网格去凑尺寸。
  - 💻 **快速调用**: `openscad -o part.stl -D 'width=40' model.scad`
  </details>
- 🧠 **[Claude Code](https://github.com/anthropics/claude-code)** `🏛️ 官方出品 · Anthropic` · `★ 159.5k` · `workflow` · `🔀 跨领域: +agent-ops` — Anthropic 官方终端自主编码 Agent，原生支持 SKILL.md、MCP、子 Agent 编排与仓库级测试闭环
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在本地终端或 CI 中执行深度仓库理解、多文件重构、Hook 治理与 Skill 驱动工程交付时使用。
  - 🚫 **禁止退化**: 不要通过人工在网页聊天框反复复制粘贴十几段文件片段来完成跨模块重构。
  - 💻 **快速调用**: `npm install -g @anthropic-ai/claude-code && claude`
  </details>
- ⏳ **[Temporal](https://github.com/temporalio/temporal)** `🏛️ 官方出品 · Temporal Technologies` · `★ 25.1k` · `infra` · `🔀 跨领域: +agent-ops` — 持久化执行（Durable Execution）工作流引擎，保障跨数小时/数天的 Agent 与微服务流程崩溃可自动续跑
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要保证跨多服务、涉及支付/审批/长时间等待的 Agent 任务在进程崩溃后严格不丢状态、不重复扣费时使用。
  - 🚫 **禁止退化**: 不要仅靠脆弱的 Cron 定时任务和数据库状态字段轮询来维护复杂跨服务长流程。
  - 💻 **快速调用**: `temporal server start-dev`
  </details>
- 🦙 **[Ollama](https://github.com/ollama/ollama)** `🏛️ 官方出品 · Ollama` · `★ 190.4k` · `cli` · `🔀 跨领域: +agent-ops` — 一键拉取并本地运行开源大模型与 Embedding 模型的跨平台运行时（支持工具调用与结构化输出）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在个人笔记本/工作站零配置运行本地离线模型、开发调试 Agent 工具调用或隐私数据推理时使用。
  - 🚫 **禁止退化**: 不要为本地开发调试阶段就手工编译复杂 CUDA 推理栈并手写模型权重分片加载脚本。
  - 💻 **快速调用**: `ollama run qwen2.5-coder:14b`
  </details>
- ⚙️ **[llama.cpp](https://github.com/ggml-org/llama.cpp)** `🏛️ 官方出品 · ggml-org` · `★ 139.5k` · `cli` · `🔀 跨领域: +agent-ops` — 纯 C/C++ 无依赖大模型量化推理引擎，支持 Apple Metal、CUDA、Vulkan 与纯 CPU 边缘部署
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在无 Python 环境、受限显存或边缘硬件上极致压榨 GGUF 量化模型吞吐与内存占用时使用。
  - 🚫 **禁止退化**: 不要在内存受限的边缘设备或纯 C++ 客户端里强塞完整的 Python + PyTorch 运行时。
  - 💻 **快速调用**: `llama-server -hf Qwen/Qwen2.5-Coder-7B-Instruct-GGUF --port 8080`
  </details>
- 🔄 **[Pandoc](https://github.com/jgm/pandoc)** `🏛️ 官方出品 · John MacFarlane` · `★ 47.3k` · `cli` · `🔀 跨领域: +data-docs` — 文档格式转换瑞士军刀，支持 Markdown、DOCX、LaTeX、EPUB、RST、HTML 与学术引文（CSL）双向无损互转
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在学术论文、技术文档与出版格式之间执行带目录、脚注和 BibTeX 引文的批量转换时使用。
  - 🚫 **禁止退化**: 不要手写正则替换脚本去把 Markdown 强行转成 DOCX 或 LaTeX 导致嵌套列表与转义符全乱。
  - 💻 **快速调用**: `pandoc report.md -o report.docx --toc --citeproc`
  </details>
- 🎭 **[Playwright](https://github.com/microsoft/playwright)** `🏛️ 官方出品 · Microsoft` · `★ 102.7k` · `cli` · `🔀 跨领域: +web-av` — 微软官方跨浏览器自动化与 E2E 测试框架（Chromium/Firefox/WebKit），支持自动等待、网络拦截与追踪录像
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要驱动真实渲染引擎执行复杂前端交互测试、动态页面截图验收、登录态自动化或网络 Mock 时使用。
  - 🚫 **禁止退化**: 不要用脆弱的 sleep(5) 硬编码 Selenium 旧脚本，也不要用 curl 尝试抓取重度 JS 渲染的单页应用。
  - 💻 **快速调用**: `npx playwright install chromium && npx playwright test`
  </details>
- 🔥 **[Firecrawl](https://github.com/firecrawl/firecrawl)** `🏛️ 官方出品 · Firecrawl (Mendable)` · `★ 221.2k` · `mcp` · `🔀 跨领域: +data-docs, agent-ops` — 专为 AI Agent 打造的网页抓取与全站爬网引擎，将动态网页自动清洗为干净 Markdown 与结构化 JSON
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要将文档站点、竞品官网或动态页面批量清洗为低噪 Markdown/Schema 数据喂给 Agent 时使用。
  - 🚫 **禁止退化**: 不要把包含上万行导航栏、脚本和广告标签的原始 HTML 直接灌入上下文浪费 80% Token。
  - 💻 **快速调用**: `npx -y firecrawl-mcp  # or self-host via docker compose`
  </details>
- 📦 **[E2B Code Interpreter Sandbox](https://github.com/e2b-dev/e2b)** `🏛️ 官方出品 · E2B` · `★ 15.3k` · `infra` · `🔀 跨领域: +agent-ops` — 基于 Firecracker MicroVM 的毫秒级隔离云沙箱，安全执行 AI Agent 生成的不可信代码与终端命令
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在多租户 SaaS 或自动化 Agent 中安全运行模型生成的 Python/JS 代码、文件处理与包安装时使用。
  - 🚫 **禁止退化**: 不要直接在宿主机上用 Python exec() 或无隔离 subprocess 直接运行大模型生成的任意代码。
  - 💻 **快速调用**: `pip install e2b-code-interpreter`
  </details>
- ⚡ **[uv](https://github.com/astral-sh/uv)** `🏛️ 官方出品 · Astral` · `★ 93.3k` · `cli` · `🔀 跨领域: +agent-ops` — Rust 编写的极速 Python 包管理、虚拟环境与多版本解释器管理器（比 pip/poetry 快 10–100 倍）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Agent 在秒级内创建隔离环境、解析锁文件、运行临时依赖脚本（uv run --with）时首选使用。
  - 🚫 **禁止退化**: 不要污染系统全局 Python 环境，也不要在 Agent 循环里忍受 pip 动辄数分钟的依赖回溯。
  - 💻 **快速调用**: `uv init && uv add fastapi && uv run python app.py`
  </details>
- 🧹 **[Ruff](https://github.com/astral-sh/ruff)** `🏛️ 官方出品 · Astral` · `★ 52.0k` · `cli` — Rust 编写的超高速 Python Linter 与代码格式化工具，单一二进制替代 Flake8、isort、Black 与 pyupgrade
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在 Agent 每次修改 Python 代码后毫秒级自动查错、清理未用导入并统一格式化风格时使用。
  - 🚫 **禁止退化**: 不要把未做静态检查的 Python 代码直接提交，也不要串联五六个慢速老旧 Python lint 插件。
  - 💻 **快速调用**: `ruff check --fix . && ruff format .`
  </details>
- 🥟 **[Bun](https://github.com/oven-sh/bun)** `🏛️ 官方出品 · Oven` · `★ 97.3k` · `cli` · `🔀 跨领域: +web-av` — 一体化高速 JavaScript/TypeScript 运行时、包管理器、打包器与测试框架，原生直跑 .ts/.tsx
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要极速安装前端依赖、零配置直接运行 TypeScript 工具脚本或毫秒级执行单测时使用。
  - 🚫 **禁止退化**: 不要为了运行一个轻量 TypeScript 脚本专门配置繁琐的 ts-node + webpack + jest 复杂编译链。
  - 💻 **快速调用**: `bun install && bun test && bun run index.ts`
  </details>
- 🌿 **[Biome](https://github.com/biomejs/biome)** `🏛️ 官方出品 · Biome` · `★ 26.4k` · `cli` · `🔀 跨领域: +web-av` — Rust 编写的前端一体化 Linter 与格式化器（JS/TS/JSX/JSON/CSS），零配置冲突替代 ESLint + Prettier
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在前端或全栈 TS 仓库中让 Agent 快速通过统一格式与静态规则校验时使用。
  - 🚫 **禁止退化**: 不要在 Agent 自动修复阶段陷入 ESLint 与 Prettier 互相打架的死循环。
  - 💻 **快速调用**: `npx @biomejs/biome check --write .`
  </details>
- ⚡ **[ripgrep (rg)](https://github.com/BurntSushi/ripgrep)** `🏛️ 官方出品 · Andrew Gallant (BurntSushi)` · `★ 71.1k` · `cli` · `🔀 跨领域: +data-docs` — Rust 编写的超高速递归代码搜索工具，自动尊重 .gitignore 并跳过二进制文件（Coding Agent 搜索标配）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在大型代码库中毫秒级定位符号、报错文本或配置项且避免扫进 node_modules/.git 时首选使用。
  - 🚫 **禁止退化**: 不要使用不忽略 node_modules 和编译产物的裸 grep -rn 刷爆上下文输出。
  - 💻 **快速调用**: `rg -n --glob '*.ts' 'createRouter' src/`
  </details>
- 🌳 **[ast-grep (sg)](https://github.com/ast-grep/ast-grep)** `🏛️ 官方出品 · ast-grep` · `★ 17.1k` · `cli` · `🔀 跨领域: +agent-ops` — 基于 Tree-sitter 语法树的结构化代码搜索与安全批量重构工具，按 AST 节点精准匹配而非脆弱文本正则
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要跨数十个文件精准重命名 API 调用、迁移废弃语法或做结构化安全审计时使用。
  - 🚫 **禁止退化**: 不要用脆弱的 sed/正则跨文件暴力替换代码，极易误伤注释、字符串字面量与多行表达式。
  - 💻 **快速调用**: `ast-grep -p 'console.log($$$ARGS)' -r 'logger.debug($$$ARGS)' -l ts`
  </details>
- 📂 **[fd](https://github.com/sharkdp/fd)** `🏛️ 官方出品 · David Peter (sharkdp)` · `★ 45.4k` · `cli` — Rust 编写的现代快速文件查找工具，默认忽略 .gitignore 与隐藏目录，语法直观简洁
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要快速列出项目源码树、按扩展名筛选文件或配合 xargs/rg 批量处理文件时使用。
  - 🚫 **禁止退化**: 不要用冗长且默认遍历 .git/node_modules 的传统 find . 命令浪费时间与 Token。
  - 💻 **快速调用**: `fd -e tsx -e ts src/`
  </details>
- 🔧 **[jq](https://github.com/jqlang/jq)** `🏛️ 官方出品 · jqlang` · `★ 36.6k` · `cli` · `🔀 跨领域: +data-docs` — 轻量级命令行 JSON 查询、切片、过滤与结构重组处理器（Shell 与 API 调试必备）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在终端里从庞大的 API JSON 或日志文件里精准抽取关键字段，减少喂给 Agent 的冗余 Token 时使用。
  - 🚫 **禁止退化**: 不要用 awk/sed/grep 正则去硬切嵌套 JSON，也不要把未裁剪的数万行 JSON 全量打印进上下文。
  - 💻 **快速调用**: `jq '.items[] | {name: .full_name, stars: .stargazers_count}' resp.json`
  </details>
- ⏱️ **[hyperfine](https://github.com/sharkdp/hyperfine)** `🏛️ 官方出品 · David Peter (sharkdp)` · `★ 29.5k` · `cli` — 命令行统计学基准测试工具，自动热身、消除异常值并对比多个命令或优化前后的真实耗时差异
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要客观量化验证性能优化前后速度提升、对比不同工具/算法执行耗时并导出 Markdown 基准报告时使用。
  - 🚫 **禁止退化**: 不要仅凭单次 time 命令的偶然抖动就宣称优化生效。
  - 💻 **快速调用**: `hyperfine --warmup 3 'python old.py' 'python new.py'`
  </details>
- 🐙 **[GitHub CLI (gh)](https://github.com/cli/cli)** `🏛️ 官方出品 · GitHub` · `★ 47.6k` · `cli` · `🔀 跨领域: +agent-ops` — GitHub 官方命令行工具，支持免手拼认证头直接操作仓库、PR、Issue、Actions 工作流与 REST/GraphQL API
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Agent 创建 PR、查看 CI 失败日志、发布 Release 或调用 GitHub API 自动化运维时使用。
  - 🚫 **禁止退化**: 不要手写脆弱的 curl + 明文 Token 拼接脚本来重复实现 PR/Issue/Actions 状态查询。
  - 💻 **快速调用**: `gh pr create --fill && gh run watch`
  </details>

#### 🌱 社区创造（Community Skills / MCP / 原生引擎）

- 🌐 **[Moli](https://github.com/lexmount/moli)** `🌱 社区创造 · @lexmount` · `★ 25.2k` · `cli` · `🔀 跨领域: +agent-ops` — 专为 AI Agent 打造的纯 Rust 轻量高速高兼容性无头浏览器引擎
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在高并发 Agent 网页浏览、抓取或低内存容器环境替代笨重 Chrome 实例时使用。
  - 🚫 **禁止退化**: 不要在只需轻量并发网页阅读的 Agent 集群里拉起几十个吃满内存的完整桌面浏览器进程。
  - 💻 **快速调用**: `git clone https://github.com/lexmount/moli  # Rust headless browser for AI agents`
  </details>
- 🧭 **[Trail-Code](https://github.com/trailhq/Trail-Code)** `🌱 社区创造 · @trailhq` · `★ 11.8k` · `mcp` · `🔀 跨领域: +agent-ops, data-docs` — 面向团队所有 Coding Agent（Claude Code/Cursor/Codex）的共享持久化工程记忆 MCP
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让团队内不同成员与不同 Coding Agent 共享架构决策、踩坑记录与代码库上下文记忆时使用。
  - 🚫 **禁止退化**: 不要让团队成员每天在各自新会话里反复重新向 Agent 解释相同的业务约定与历史坑点。
  - 💻 **快速调用**: `git clone https://github.com/trailhq/Trail-Code  # shared coding-agent memory MCP`
  </details>
- 🛡️ **[BLA (Blue Defense MCP)](https://github.com/qybaihe/bla)** `🌱 社区创造 · @qybaihe` · `★ 8.9k` · `mcp` · `🔀 跨领域: +agent-ops` — 面向 JS/TS、Electron、WASM、Python 与原生二进制的开源蓝队防护 MCP Server 与 CLI
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要对客户端代码、Electron 包或发布产物做防逆向加固与对抗性 AI 静态分析防护时使用。
  - 🚫 **禁止退化**: 不要把未做完整性保护与敏感逻辑剥离的客户端源码/密钥直接打进明文 ASAR 或前端包发布。
  - 💻 **快速调用**: `git clone https://github.com/qybaihe/bla  # Blue Defense MCP & CLI`
  </details>
- 🏎️ **[fast-anything](https://github.com/EL4CTEO/fast-anything)** `🌱 社区创造 · @EL4CTEO` · `★ 7.7k` · `mcp` · `🔀 跨领域: +agent-ops` — 自动定位并优化慢命令/热点代码的 Rust 性能分析与隔离验证 MCP（“修掉最慢的那 5%”）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 遇到构建慢、测试慢或脚本耗时过长，需要 Agent 自动 Profile 热点并在沙箱副本里实测提速时使用。
  - 🚫 **禁止退化**: 不要在没有任何火焰图/Profile 数据的情况下凭直觉盲目重构“以为很慢”的非热点代码。
  - 💻 **快速调用**: `git clone https://github.com/EL4CTEO/fast-anything  # profile & prove speedups via MCP`
  </details>
- 🗺️ **[aoci-code](https://github.com/aoci-spec/aoci-code)** `🌱 社区创造 · @aoci-spec` · `★ 3.3k` · `mcp` · `🔀 跨领域: +agent-ops, data-docs` — 可随 Git 版本演进的代码库与数据库 Schema 持久地图 MCP，降低大型仓库上下文检索成本
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 在大型业务仓库中需要让 Agent 一眼看清模块依赖、表结构关系而无需反复全仓扫文件时使用。
  - 🚫 **禁止退化**: 不要在每次新对话开始时都让 Agent 重新 ls/grep 上千个文件去猜测表结构和模块边界。
  - 💻 **快速调用**: `git clone https://github.com/aoci-spec/aoci-code  # Git-versioned codebase & DB map MCP`
  </details>
- 🔬 **[zword](https://github.com/sai2fast/zword)** `🌱 社区创造 · @sai2fast` · `★ 3.2k` · `cli` · `🔀 跨领域: +agent-ops` — 专为 AI Agent 打造的纯 Rust 二进制逆向反编译引擎，秒级反编译且所有结论锚定原始字节
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让安全分析 Agent 快速反编译二进制、核验漏洞或逆向协议且杜绝大模型凭空幻觉时使用。
  - 🚫 **禁止退化**: 不要直接把裸 hexdump 或截断的 objdump 文本塞给 LLM 导致地址偏移幻觉。
  - 💻 **快速调用**: `git clone https://github.com/sai2fast/zword  # Rust binary reverse-engineering engine`
  </details>
- 🪟 **[fastsh](https://github.com/QwinkleTee/fastsh)** `🌱 社区创造 · @QwinkleTee` · `★ 2.5k` · `mcp` · `🔀 跨领域: +agent-ops` — 单文件纯 Rust Windows 10/11 原生命令执行器、智能网页提纯器与 MCP Server
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 在 Windows 环境下解决 PowerShell/CMD 编码乱码、进程挂起与慢启动，同时为 Agent 提供原生 MCP 时使用。
  - 🚫 **禁止退化**: 不要在 Windows Agent 中反复拼装易受转义和 GBK/UTF-8 编码破坏的嵌套 cmd /c 命令。
  - 💻 **快速调用**: `git clone https://github.com/QwinkleTee/fastsh  # standalone Rust Windows runner & MCP`
  </details>
- 🖥️ **[Navop](https://github.com/feigeCode/navop)** `🌱 社区创造 · @feigeCode` · `★ 2.4k` · `cli` · `🔀 跨领域: +data-docs, agent-ops` — 基于 Rust + GPUI 构建的原生极速数据库、服务器与 AI 一体化桌面工作台（零 Electron 负担）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要低内存、毫秒启动的一体化原生数据库/SSH 运维客户端并联动 AI 辅助查询时使用。
  - 🚫 **禁止退化**: 不要同时打开三四个各占 1GB 内存的 Electron 数据库/终端客户端拖慢开发机。
  - 💻 **快速调用**: `git clone https://github.com/feigeCode/navop  # Rust + GPUI DB & server workspace`
  </details>
- 🦉 **[Gufo](https://github.com/gufo-org/gufo)** `🌱 社区创造 · @gufo-org` · `★ 1.6k` · `model` · `🔀 跨领域: +web-av, agent-ops` — 面向 AMD Strix Halo 统一内存平台的开源单二进制全模态引擎（文本/向量/语音/图像/视频）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 在 AMD Ryzen AI / Strix Halo（gfx1151）大统一内存工作站上本地部署全模态模型与 OpenAI 兼容服务时使用。
  - 🚫 **禁止退化**: 不要在 AMD 统一内存主机上徒劳强行适配仅支持 NVIDIA CUDA 的推理脚本。
  - 💻 **快速调用**: `git clone https://github.com/gufo-org/gufo  # AMD Strix Halo multimodal AI engine`
  </details>
- 🧵 **[Weavon](https://github.com/weavon/weavon)** `🌱 社区创造 · @weavon` · `★ 1.3k` · `cli` · `🔀 跨领域: +data-docs` — 安全 Rust 编写的 Pandoc 3.14 无缝替代品（支持 56 种输入、83 种输出格式、Lua 5.4 与引文）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在 CI 或高频文档转换管线中获得比传统 Haskell 版 Pandoc 更小体积、更快冷启动的格式转换时使用。
  - 🚫 **禁止退化**: 不要在轻量容器镜像里为了常规 Markdown/DOCX/HTML 转换塞入庞大的多百 MB 传统排版依赖。
  - 💻 **快速调用**: `git clone https://github.com/weavon/weavon  # safe Rust drop-in Pandoc replacement`
  </details>
- 🔒 **[safe-anything](https://github.com/erkamyaman/safe-anything)** `🌱 社区创造 · @erkamyaman` · `★ 1.2k` · `mcp` · `🔀 跨领域: +agent-ops` — 面向代码仓库与 AI Agent 技能/配置的安全审计 MCP（在上线前主动揪出注入与越权漏洞）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 在合并 Agent 编写的代码或引入第三方社区 Skill/MCP 前，需要自动化执行安全漏洞与提示词注入审计时使用。
  - 🚫 **禁止退化**: 不要未经安全审计就直接给第三方社区 MCP 授予宿主机读写与外网访问权限。
  - 💻 **快速调用**: `git clone https://github.com/erkamyaman/safe-anything  # security reviewer MCP`
  </details>
- 🛡️ **[Strands Box](https://github.com/strands-agents/box)** `🌱 社区创造 · @strands-agents` · `★ 864` · `mcp` · `🔀 跨领域: +agent-ops` — 轻量级 AI Agent 执行沙箱，细粒度限制 Agent 可执行的命令、文件读写路径与外网访问白名单
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在本地或 CI 中运行自主 Agent 且严格限制其只能访问项目目录、禁止越权联网或删库时使用。
  - 🚫 **禁止退化**: 不要在宿主机无隔离权限下直接放任自主 Agent 执行未知命令或修改用户家目录。
  - 💻 **快速调用**: `git clone https://github.com/strands-agents/box  # policy-restricted agent sandbox`
  </details>
- 📱 **[agent-sim](https://github.com/Developing-Gamer/agent-sim)** `🌱 社区创造 · @Developing-Gamer` · `★ 734` · `mcp` · `🔀 跨领域: +agent-ops` — 在无 GPU 的 Linux VM 上为 AI Agent 提供 macOS 与 iOS 模拟器环境的 MCP 工具链
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在 Linux CI/云端 Agent 沙箱中自动化测试或交互验证 iOS/macOS 应用界面时使用。
  - 🚫 **禁止退化**: 不要在缺乏真机/模拟器运行环境时仅靠静态阅读 Swift 代码盲猜 iOS 界面布局与运行时行为。
  - 💻 **快速调用**: `git clone https://github.com/Developing-Gamer/agent-sim  # macOS/iOS simulators on Linux`
  </details>
- 🔧 **[Ratchet](https://github.com/itsthecsguy/ratchet)** `🌱 社区创造 · @itsthecsguy` · `★ 583` · `cli` · `🔀 跨领域: +agent-ops` — 纯 Rust 编写的 Skill 与 Agent 规则类型检查器，把 CLAUDE.md / AGENTS.md / SKILL.md 护栏转为确定性校验
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在 CI 中自动校验仓库内的 SKILL.md 与 AGENTS.md 规则是否一致、无失效路径与冲突约束时使用。
  - 🚫 **禁止退化**: 不要仅靠人工肉眼维护越写越长的 AGENTS.md/SKILL.md 导致规则陈旧或互相矛盾。
  - 💻 **快速调用**: `git clone https://github.com/itsthecsguy/ratchet  # typecheck AGENTS.md & SKILL.md`
  </details>
- 🧊 **[Kern](https://github.com/getkern/kern)** `🌱 社区创造 · @getkern` · `★ 502` · `infra` · `🔀 跨领域: +agent-ops` — 无 Root 权限、无常驻守护进程的容器、AI Agent 沙箱与隔离浏览器运行时
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在无 Docker Daemon 或受限非特权 Linux 环境安全拉起 Agent 沙箱与隔离浏览器时使用。
  - 🚫 **禁止退化**: 不要为了跑一个隔离 Agent 任务在宿主机强行开启高危 root 特权容器守护进程。
  - 💻 **快速调用**: `git clone https://github.com/getkern/kern  # rootless daemonless agent sandbox runtime`
  </details>
- 🛡️ **[BetterWright](https://github.com/BetterWright/betterwright)** `🌱 社区创造 · @BetterWright` · `★ 360` · `workflow` · `🔀 跨领域: +agent-ops` — 带网络策略白名单与加密状态持久化的 AI Agent 专用受控 Playwright 浏览器
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Agent 复用持久化浏览器会话同时通过网络白名单防止提示词注入导致敏感 Cookie 外泄时使用。
  - 🚫 **禁止退化**: 不要让 Agent 在无网络出口限制的浏览器里直接操作携带生产 Cookie 的个人账号。
  - 💻 **快速调用**: `git clone https://github.com/BetterWright/betterwright  # policy-guarded Playwright for agents`
  </details>
- 👁️ **[OpenLive](https://github.com/katipally/openlive)** `🌱 社区创造 · @katipally` · `★ 447` · `cli` · `🔀 跨领域: +web-av, agent-ops` — 开源端侧实时语音 + 视觉交互层，可接入任意模型或 Coding Agent 实现边看边聊协作
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要给本地 Coding Agent 或自定义模型叠加端侧实时看屏 + 语音对话交互层时使用。
  - 🚫 **禁止退化**: 不要靠反复手动截屏粘贴到聊天框来让模型理解动态界面变化。
  - 💻 **快速调用**: `git clone https://github.com/katipally/openlive.git`
  </details>
- 🖥️ **[agent-desktop-fleet](https://github.com/CodeGeek04/agent-desktop-fleet)** `🌱 社区创造 · @CodeGeek04` · `★ 277` · `mcp` · `🔀 跨领域: +agent-ops` — 在本地电脑并发运行多个轻量隔离 Linux MicroVM 桌面的 AI Agent 沙箱集群 MCP
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要并发运行多个 Computer-Use / 桌面操作 Agent 且每个 Agent 拥有独立隔离图形桌面时使用。
  - 🚫 **禁止退化**: 不要让多个桌面自动化 Agent 争抢宿主机唯一鼠标焦点或污染个人真实桌面环境。
  - 💻 **快速调用**: `curl -fsSL https://raw.githubusercontent.com/CodeGeek04/agent-desktop-fleet/main/install.sh | sh`
  </details>
- 🛡️ **[game-release-guard](https://github.com/huangzhuzhu75-bit/game-release-guard)** `🌱 社区创造 · @huangzhuzhu75-bit` · `★ 182` · `mcp` · `🔀 跨领域: +3d-game, agent-ops` — 面向 Unity / Godot / Unreal / Cocos / GameMaker 的游戏发布安全加固 MCP（去符号、防反编译、构筑校验）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 在打包发布商业游戏客户端前，需要自动化清理调试符号、检测敏感配置泄漏并做构建加固时使用。
  - 🚫 **禁止退化**: 不要把保留完整调试符号、明文测试密钥或未加固脚本的 Debug 风格构建包直接上架。
  - 💻 **快速调用**: `git clone https://github.com/huangzhuzhu75-bit/game-release-guard.git`
  </details>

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
