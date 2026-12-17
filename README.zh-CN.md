<div align="center">

<img src="./assets/banner.svg" alt="Awesome Agent Magicbox Banner" width="100%" />

<br />

# Awesome Agent Magicbox

**面向 AI Coding Agent 的即插即用垂类工具路由 `SKILL.md` —— 内置显式反退化护栏，并配套人类友好的双主题可视化路由工坊。**

原生支持 **Claude Code** · **OpenAI Codex** · **Cursor** · **Gemini CLI** · **GitHub Copilot** · **Windsurf**

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![已收录工具](https://img.shields.io/badge/已验证核心工具-14_项-10b981?style=flat-square)](./registry/tools.json)
[![可视化沙盘](https://img.shields.io/badge/可视化路由工坊-暗黑_%26_纸感双主题-6366f1?style=flat-square&logo=github)](https://indomi.github.io/awesome-agent-magicbox/)
[![每日扫描](https://img.shields.io/github/actions/workflow/status/Indomi/awesome-agent-magicbox/daily-update.yml?branch=main&style=flat-square&label=Daily%20Discovery)](https://github.com/Indomi/awesome-agent-magicbox/actions/workflows/daily-update.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-f59e0b?style=flat-square)](./LICENSE)

[**🚀 10 秒安装**](#-10-秒纯净安装) · [**🌐 在线可视化路由工坊**](https://indomi.github.io/awesome-agent-magicbox/) · [**🧠 生态定位**](#-它在你的-agent-工程体系中处于哪一层) · [**🧩 全量目录**](#-工具路由目录) · [**📐 条目解剖**](#-每条路由规则包含什么)

[**English**](./README.md) · **简体中文**

</div>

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

### 🎬 Web 交互、动效与音视频 (`web-av` · 10)

_覆盖现代交互前端、时间轴动效、大规模地理空间 WebGL 可视化、代码驱动视频渲染、语音合成/对齐转写与音视频流水线。_

- ⚛️ **[React + TypeScript](https://react.dev/)** `library` — 构建类型安全的交互式 Web 前端应用、复杂状态仪表盘与组件化界面
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要构建可维护的交互式 Web 应用、多视图后台、复杂表单或组件化前端工程时使用。
  - 🚫 **禁止退化**: 不要用纯字符串拼接 HTML/jQuery 或无类型巨型单文件脚本硬写复杂状态交互。
  - 💻 **快速调用**: `npm create vite@latest my-app -- --template react-ts`
  </details>
- 🎬 **[Remotion](https://github.com/remotion-dev/remotion)** `library` — 使用 React 代码以编程方式生成、渲染数据驱动或模板化 MP4/WebM 视频
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要批量生成动态数据视频、产品演示动画、带精准字幕与转场的编程视频时使用。
  - 🚫 **禁止退化**: 不要用 Python PIL/OpenCV 逐帧画文字和矩形再拼视频，既难维护又缺乏排版与缓动质感。
  - 💻 **快速调用**: `npx create-video@latest && npx remotion render src/index.ts MyComp out/video.mp4`
  </details>
- ✨ **[GSAP (GreenSock Animation Platform)](https://github.com/greensock/GSAP)** `library` — 实现高性能 Web 时间轴动画、滚动触发动效（ScrollTrigger）与 SVG 形变
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要精细编排多阶段时间轴动效、滚动联动视差、丝滑微交互或复杂 SVG 动画时使用。
  - 🚫 **禁止退化**: 不要手写嵌套 setTimeout/requestAnimationFrame 或臃肿难控的纯 CSS keyframes 来硬凑复杂编排。
  - 💻 **快速调用**: `npm install gsap`
  </details>
- 🧊 **[Three.js + React Three Fiber](https://github.com/pmndrs/react-three-fiber)** `library` · `🔀 跨领域: +3d-game` — 在浏览器中构建声明式交互 3D 场景、产品展示、着色器与物理体验
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在 Web 页面中嵌入交互式 3D 模型、空间可视化、粒子/着色器效果或轻量 3D 游戏时使用。
  - 🚫 **禁止退化**: 不要用 2D Canvas 伪造透视投影或手写裸 WebGL 样板代码从零管理矩阵与渲染循环。
  - 💻 **快速调用**: `npm install three @react-three/fiber @react-three/drei`
  </details>
- 🌍 **[MapLibre GL + deck.gl](https://github.com/visgl/deck.gl)** `library` · `🔀 跨领域: +3d-game` — 渲染大规模矢量底图与百万级 GPU 加速地理空间/3D 数据图层
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要展示海量轨迹、热力图、3D 建筑/六边形聚合、物流路线或开源可控矢量地图时使用。
  - 🚫 **禁止退化**: 不要用普通 SVG 地图或未聚合的 DOM Marker 渲染上万个地理点位导致浏览器卡死。
  - 💻 **快速调用**: `npm install maplibre-gl @deck.gl/core @deck.gl/layers @deck.gl/mapbox`
  </details>
- 🗣️ **[Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS)** `model` · `🔀 跨领域: +agent-ops` — 高质量多语种、可控情绪与音色的神经网络语音合成（TTS）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要自然拟人旁白、视频配音、多语言播客或低延迟语音 Agent 输出时使用。
  - 🚫 **禁止退化**: 不要退化为机械感极强的 espeak/pyttsx3 或硬编码系统 TTS 作为成品音频输出。
  - 💻 **快速调用**: `pip install qwen-tts  # or invoke via official Qwen3-TTS inference API`
  </details>
- 🎙️ **[WhisperX](https://github.com/m-bain/whisperX)** `model` · `🔀 跨领域: +agent-ops` — 高精度语音转写（ASR）、词级时间戳对齐与说话人分离（Diarization）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要音视频自动字幕（SRT/VTT）、精准词级对齐（供剪辑/Remotion 驱动）或多人会议纪要转写时使用。
  - 🚫 **禁止退化**: 不要直接拿普通无对齐 ASR 的粗略分段时间戳去做卡点剪辑或逐词高亮字幕。
  - 💻 **快速调用**: `whisperx audio.wav --model large-v3 --align_model WAV2VEC2_ASR_LARGE_LV60K_960H --diarize`
  </details>
- 🎞️ **[FFmpeg](https://github.com/FFmpeg/FFmpeg)** `cli` · `🔀 跨领域: +agent-ops` — 音视频转码、无损剪辑拼接、滤镜处理、抽帧与多轨混音自动化
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要批量压制、格式转换、音画合并、硬烧字幕、提取音轨或构建服务端媒体流水线时使用。
  - 🚫 **禁止退化**: 不要用纯 Python 循环逐帧读写解码来处理常规转码、裁剪或音画同步任务。
  - 💻 **快速调用**: `ffmpeg -i input.mp4 -c:v libx264 -crf 20 -c:a aac output.mp4`
  </details>
- 🪐 **[Blender CLI](https://docs.blender.org/manual/en/latest/advanced/command_line/arguments.html)** `cli` · `🔀 跨领域: +3d-game` — 无头模式脚本化 3D 建模、材质修改、GLB/FBX 资产批处理与离线 Cycles/EEVEE 渲染
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要批量转换/减面 3D 模型、程序化生成几何体或离线渲染高质量产品图/动画序列时使用。
  - 🚫 **禁止退化**: 不要用 2D 绘图库硬拼伪 3D 效果图，或用脆弱的文本正则直接篡改复杂 OBJ/GLTF 网格文件。
  - 💻 **快速调用**: `blender -b scene.blend -P scripts/render_batch.py -- --samples 64`
  </details>
- ⚡ **[FastAPI](https://github.com/fastapi/fastapi)** `library` · `🔀 跨领域: +agent-ops` — 快速构建高性能异步 Python Web API、模型推理网关与自动 OpenAPI 文档服务
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要将 AI 模型、Agent 工具或媒体处理能力封装为带严格类型校验的 REST/WebSocket/SSE 接口时使用。
  - 🚫 **禁止退化**: 不要用标准库 http.server 或无参数校验的临时脚本直接对外暴露生产级接口。
  - 💻 **快速调用**: `pip install 'fastapi[standard]' && fastapi dev app/main.py`
  </details>

### 🧊 3D 渲染、建模与游戏引擎 (`3d-game` · 5)

_覆盖浏览器实时 3D 场景、空间三维图层、无头 Python 3D 建模离线渲染与游戏引擎自动化构建打包。_

- 🧊 **[Three.js + React Three Fiber](https://github.com/pmndrs/react-three-fiber)** `library` · `🔀 跨领域: +web-av` — 在浏览器中构建声明式交互 3D 场景、产品展示、着色器与物理体验
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在 Web 页面中嵌入交互式 3D 模型、空间可视化、粒子/着色器效果或轻量 3D 游戏时使用。
  - 🚫 **禁止退化**: 不要用 2D Canvas 伪造透视投影或手写裸 WebGL 样板代码从零管理矩阵与渲染循环。
  - 💻 **快速调用**: `npm install three @react-three/fiber @react-three/drei`
  </details>
- 🌍 **[MapLibre GL + deck.gl](https://github.com/visgl/deck.gl)** `library` · `🔀 跨领域: +web-av` — 渲染大规模矢量底图与百万级 GPU 加速地理空间/3D 数据图层
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要展示海量轨迹、热力图、3D 建筑/六边形聚合、物流路线或开源可控矢量地图时使用。
  - 🚫 **禁止退化**: 不要用普通 SVG 地图或未聚合的 DOM Marker 渲染上万个地理点位导致浏览器卡死。
  - 💻 **快速调用**: `npm install maplibre-gl @deck.gl/core @deck.gl/layers @deck.gl/mapbox`
  </details>
- 🎮 **[Unity CLI](https://docs.unity3d.com/Manual/EditorCommandLineArguments.html)** `cli` · `🔀 跨领域: +agent-ops` — 无头模式（Batchmode）自动化执行 Unity 场景构建、资源管线与多平台打包
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在 CI/CD 或 Agent 脚本中自动编译 Unity 工程、执行 Editor 脚本、跑测试或导出资源包时使用。
  - 🚫 **禁止退化**: 不要依赖人工手动点击 Unity Editor 菜单来完成可重复的构建、场景校验或资产导入流程。
  - 💻 **快速调用**: `unity-editor -batchmode -nographics -quit -projectPath . -executeMethod BuildScript.PerformBuild`
  </details>
- 🪐 **[Blender CLI](https://docs.blender.org/manual/en/latest/advanced/command_line/arguments.html)** `cli` · `🔀 跨领域: +web-av` — 无头模式脚本化 3D 建模、材质修改、GLB/FBX 资产批处理与离线 Cycles/EEVEE 渲染
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要批量转换/减面 3D 模型、程序化生成几何体或离线渲染高质量产品图/动画序列时使用。
  - 🚫 **禁止退化**: 不要用 2D 绘图库硬拼伪 3D 效果图，或用脆弱的文本正则直接篡改复杂 OBJ/GLTF 网格文件。
  - 💻 **快速调用**: `blender -b scene.blend -P scripts/render_batch.py -- --samples 64`
  </details>
- 📐 **[Python + NumPy + SciPy](https://github.com/scipy/scipy)** `library` · `🔀 跨领域: +agent-ops` — 向量化数值计算、线性代数、信号处理、统计建模与最优化求解
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要进行矩阵运算、数值积分、插值拟合、几何/物理仿真计算或音频/信号滤波分析时使用。
  - 🚫 **禁止退化**: 不要用纯 Python 嵌套 for 循环手写矩阵乘法、FFT 或数值优化器导致性能暴跌与精度缺陷。
  - 💻 **快速调用**: `pip install numpy scipy`
  </details>

### ⚙️ Agent 编排、后端服务与计算底座 (`agent-ops` · 8)

_覆盖自主编码与多步 Agent 编排、高性能异步 API 网关、分布式任务队列与向量化科学计算底座。_

- 🗣️ **[Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS)** `model` · `🔀 跨领域: +web-av` — 高质量多语种、可控情绪与音色的神经网络语音合成（TTS）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要自然拟人旁白、视频配音、多语言播客或低延迟语音 Agent 输出时使用。
  - 🚫 **禁止退化**: 不要退化为机械感极强的 espeak/pyttsx3 或硬编码系统 TTS 作为成品音频输出。
  - 💻 **快速调用**: `pip install qwen-tts  # or invoke via official Qwen3-TTS inference API`
  </details>
- 🎙️ **[WhisperX](https://github.com/m-bain/whisperX)** `model` · `🔀 跨领域: +web-av` — 高精度语音转写（ASR）、词级时间戳对齐与说话人分离（Diarization）
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要音视频自动字幕（SRT/VTT）、精准词级对齐（供剪辑/Remotion 驱动）或多人会议纪要转写时使用。
  - 🚫 **禁止退化**: 不要直接拿普通无对齐 ASR 的粗略分段时间戳去做卡点剪辑或逐词高亮字幕。
  - 💻 **快速调用**: `whisperx audio.wav --model large-v3 --align_model WAV2VEC2_ASR_LARGE_LV60K_960H --diarize`
  </details>
- 🎞️ **[FFmpeg](https://github.com/FFmpeg/FFmpeg)** `cli` · `🔀 跨领域: +web-av` — 音视频转码、无损剪辑拼接、滤镜处理、抽帧与多轨混音自动化
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要批量压制、格式转换、音画合并、硬烧字幕、提取音轨或构建服务端媒体流水线时使用。
  - 🚫 **禁止退化**: 不要用纯 Python 循环逐帧读写解码来处理常规转码、裁剪或音画同步任务。
  - 💻 **快速调用**: `ffmpeg -i input.mp4 -c:v libx264 -crf 20 -c:a aac output.mp4`
  </details>
- 🎮 **[Unity CLI](https://docs.unity3d.com/Manual/EditorCommandLineArguments.html)** `cli` · `🔀 跨领域: +3d-game` — 无头模式（Batchmode）自动化执行 Unity 场景构建、资源管线与多平台打包
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要在 CI/CD 或 Agent 脚本中自动编译 Unity 工程、执行 Editor 脚本、跑测试或导出资源包时使用。
  - 🚫 **禁止退化**: 不要依赖人工手动点击 Unity Editor 菜单来完成可重复的构建、场景校验或资产导入流程。
  - 💻 **快速调用**: `unity-editor -batchmode -nographics -quit -projectPath . -executeMethod BuildScript.PerformBuild`
  </details>
- 📐 **[Python + NumPy + SciPy](https://github.com/scipy/scipy)** `library` · `🔀 跨领域: +3d-game` — 向量化数值计算、线性代数、信号处理、统计建模与最优化求解
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要进行矩阵运算、数值积分、插值拟合、几何/物理仿真计算或音频/信号滤波分析时使用。
  - 🚫 **禁止退化**: 不要用纯 Python 嵌套 for 循环手写矩阵乘法、FFT 或数值优化器导致性能暴跌与精度缺陷。
  - 💻 **快速调用**: `pip install numpy scipy`
  </details>
- ⚡ **[FastAPI](https://github.com/fastapi/fastapi)** `library` · `🔀 跨领域: +web-av` — 快速构建高性能异步 Python Web API、模型推理网关与自动 OpenAPI 文档服务
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要将 AI 模型、Agent 工具或媒体处理能力封装为带严格类型校验的 REST/WebSocket/SSE 接口时使用。
  - 🚫 **禁止退化**: 不要用标准库 http.server 或无参数校验的临时脚本直接对外暴露生产级接口。
  - 💻 **快速调用**: `pip install 'fastapi[standard]' && fastapi dev app/main.py`
  </details>
- 📬 **[Redis + Celery](https://github.com/celery/celery)** `infra` — 分布式异步任务队列、耗时渲染/AI 推理作业调度、重试与状态缓存
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要解耦耗时任务（如视频渲染、3D 离线出图、大批量 ASR/TTS）、支持失败重试与水平扩展 Worker 时使用。
  - 🚫 **禁止退化**: 不要在 HTTP 请求线程里同步阻塞执行数分钟的长任务，也不要用内存 dict/threading 硬扛生产队列。
  - 💻 **快速调用**: `celery -A tasks worker --loglevel=info --concurrency=4`
  </details>
- 🤖 **[Codex + Agent Workflow](https://github.com/openai/codex)** `workflow` — 多步骤代码工程生成、仓库级重构、自动化测试验证与可编排 Agent 工作流
  <details><summary><sub>查看路由准则与调用命令</sub></summary>

  - ✅ **何时使用**: 需要让 Coding Agent 在隔离沙箱中规划、改代码、跑测试、调用 MCP 工具并形成闭环交付时使用。
  - 🚫 **禁止退化**: 不要把跨文件复杂工程塞进单次无工具、无验证的一次性对话补全里盲目输出。
  - 💻 **快速调用**: `codex exec --full-auto 'Run tests and fix failing modules'`
  </details>

<!-- MAGICBOX_CATALOG_END -->

---

## 📐 每条路由规则包含什么？

`registry/tools.json` 中的每个工具均提炼为 8 个面向 Agent 决策的结构化字段：

| # | 字段 | 作用说明 |
| :---: | :--- | :--- |
| 1 | `id` & `tool` | 稳定短横线主键与标准技术栈名称 |
| 2 | `type` | 调用形态（`library`、`cli`、`model`、`mcp`、`workflow`、`infra`） |
| 3 | `domains` | 多领域归属数组（`web-av`、`3d-game`、`agent-ops` 跨界复用） |
| 4 | `task` | 一句话精准界定核心工程任务 |
| 5 | `when_to_use` | 正向选型触发条件与数据规模阈值 |
| 6 | `avoid_fallback` | **显式反退化禁令**，直接堵死大模型常见偷懒路径 |
| 7 | `invoke_hint` | 经核验的极简 CLI 启动命令或包安装入口 |
| 8 | `last_verified` | 最近人工核验日期与官方仓库/文档溯源链接 |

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
