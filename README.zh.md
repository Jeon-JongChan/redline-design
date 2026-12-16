<p align="center">
  <a href="README.md">English</a> | <a href="README.ko.md">한국어</a> | <a href="README.ja.md">日本語</a> | <strong>简体中文</strong>
</p>

# redline-design

> *"Show, don't prompt — Redpen Teacher for AI 2D & 3D Design."*

一款**零服务器、单文件 HTML 红笔工作台与 AI Agent 技能**，用于解决游戏开发中仅靠文本提示词难以精确修改 2D 美术（精灵、贴图、UI、概念图）和 3D 模型轮廓与比例的问题。

---

## 核心功能

1. **零服务器单文件 HTML 工作台 (`templates/workbench.html`)**
   - 无需启动本地服务或安装依赖。
   - **修改 / 优化 / 替换模式 (`edit`)**：AI Agent 自动扫描（或将代码生成的模型导出为文件）并将现有 2D/3D 资产内嵌到 `.redline/workbench.html`，双击打开即可直接批注。
   - **新建模式 (`create`)**：直接打开空白画布进行自由草图创作。
2. **Three.js 3D 预览与自动四视图 (Front / Back / Side / Top)**
   - 支持 `.glb` / `.gltf` / `.obj` 加载；若 3D 模型缺少参考图，自动渲染**正面、背面、侧面、顶面 2×2 正交四视图**，一键发送到 2D 红笔画布。
3. **分层 2D 红笔画布**
   - 背景层与批注层分离，擦除或清空不会破坏原图。支持画笔(`B`)、箭头(`A`)、矩形(`R`)、椭圆(`C`)、文字批注(`T`)、橡皮擦(`E`)及 30 步撤销/重做(`Ctrl+Z`/`Ctrl+Y`)。
4. **两种请求提交方式**
   - **发送给 AI Agent**：将 `composite.png`、`markup_only.png` 和 `request.json` 保存到 `.redline/requests/<id>/` 并复制 Agent 指令。
   - **直接调用外部 API**：内置 Gemini Image、OpenAI Images Edits、Meshy、Tripo3D 和 Custom REST 预设（API Key 仅保存在浏览器 `localStorage`）。
5. **多游戏引擎 / DCC 导出与 Blender 衔接**
   - **3D (`.glb`, `.gltf`, `.obj`, `.stl`)**：支持 **Unity**（1m、Z轴翻转）、**Unreal Engine 5**（1m=100cm）、**Godot 4**（原生 `.glb`）、**Roblox Studio**（一键 `3.57` Studs 缩放）、**Three.js / Babylon.js / WebGL**、**Blender / DCC 衔接**（保留枢轴与 `manifest.json` 元数据）、**3D 打印 / CAD**（Z-Up 二进制 `.stl`）。
   - **2D (`.png`, `.webp`)**：原尺寸或 2 的幂次贴图尺寸（`64`–`4096`），支持合成图、仅背景或透明红笔遮罩导出。

---

## 安装与使用

1. 将本仓库克隆或软链接到你的 AI Agent 技能目录（例如 `~/.gemini/config/skills/redline-design`）。
2. 当需要新建、优化、修改或替换 2D/3D 游戏资产时调用 `redline-design` 技能，Agent 会自动生成 `.redline/workbench.html`。
3. 也可直接用 Chrome 或 Edge 打开 [`templates/workbench.html`](templates/workbench.html) 独立体验。
