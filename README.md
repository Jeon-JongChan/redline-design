<p align="center">
  <strong>English</strong> | <a href="README.ko.md">한국어</a> | <a href="README.ja.md">日本語</a> | <a href="README.zh.md">简体中文</a>
</p>

# redline-design

> *"Show, don't prompt — Redpen Teacher for AI 2D & 3D Design."*

A **zero-server, single-file HTML redline workbench & AI Agent Skill** for iterative 2D and 3D game asset design. When text prompts alone cannot express the silhouette, proportions, or layout you want, invoke `redline-design` so your AI agent generates a pre-bound HTML workbench where you draw red-pen corrections directly on 2D art or auto-generated Three.js 4-view 3D sheets.

---

## Key Features

1. **Zero-Server Single-HTML Workbench (`templates/workbench.html`)**
   - No local backend or npm build required.
   - In **Edit / Refine / Replace mode**, the AI agent scans (or extracts) your existing 2D/3D assets and embeds them into `.redline/workbench.html` so opening the file works immediately—no folder setup required.
   - In **Create mode**, opens directly on a blank sketching canvas.
   - Supports Chrome/Edge File System Access API (`showDirectoryPicker`) for live folder scanning and direct saves to `.redline/`, plus drag-and-drop & download fallback on Firefox/Safari.
2. **Three.js 3D Viewer & Auto 4-View Orthographic Sheet**
   - Loads `.glb`, `.gltf`, and `.obj` models with orbit controls and wireframe toggle.
   - Automatically renders a **Front / Back / Side / Top 2×2 orthographic sheet** whenever a 3D model lacks a reference photo, and sends it to the 2D red-pen canvas in one click.
3. **Layered 2D Red-Pen Canvas**
   - Separate background and markup layers (erasing/clearing never damages the base image).
   - Freehand brush (`B`), arrows (`A`), rectangles (`R`), ellipses (`C`), text notes (`T`), eraser (`E`), color swatches, thickness slider, markup visibility toggle, and 30-step Undo/Redo (`Ctrl+Z` / `Ctrl+Y`).
4. **Two Request Delivery Modes**
   - **Send to AI Agent**: Exports `composite.png`, `markup_only.png`, and `request.json` into `.redline/requests/<id>/` and copies a ready-to-paste agent prompt.
   - **Direct External API**: Built-in presets for **Gemini Image**, **OpenAI Images Edits**, **Meshy Image-to-3D**, **Tripo3D**, and **Custom REST** endpoints (API keys stay in browser `localStorage` only).
5. **Multi-Engine & DCC Export + Blender Handoff**
   - **3D Presets (`.glb`, `.gltf`, `.obj`, `.stl`)**:
     - **Unity** (1m scale, Z-Flip)
     - **Unreal Engine 5** (1m = 100cm scale, glTF Interchange / Z-Up option)
     - **Godot 4** (native `.glb`, 1m, Y-Up)
     - **Roblox Studio** (`.glb` + one-click `3.57` Studs scale)
     - **Three.js / Babylon.js / WebGL** (binary `.glb`)
     - **Blender / DCC Handoff** (preserves pivot & metadata in `manifest.json` for `.blend`/`.fbx`/retopology workflows)
     - **3D Print / CAD** (Z-Up Binary `.stl`)
   - **2D Presets (`.png`, `.webp`)**: Original or Power-of-Two texture sizes (`64`–`4096`), composite / background-only / transparent redline mask.

---

## Architecture & Workflow

```mermaid
flowchart LR
    U[User] -->|Red-pen sketch / markup| WB[Single HTML Workbench<br/>.redline/workbench.html]
    WB <-->|Auto-bound manifest /<br/>File System Access API| FS[(Project .redline/<br/>manifest.json · requests/ · exports/)]
    AI[AI Agent<br/>SKILL.md] <-->|Extract assets / Read requests| FS
    WB -->|Direct API mode| API[External 2D/3D APIs<br/>Gemini · OpenAI · Meshy · Tripo]
    AI -.->|Refinement| BL[Blender / MCP]
    WB -->|Engine Export| ENG[Unity · Unreal · Godot · Roblox<br/>WebGL · Blender · STL]
```

---

## Installation & Usage

### 1. Register as an AI Agent Skill
Clone or symlink this repository into your agent's skills directory (for example `~/.gemini/config/skills/redline-design`). Then ask your agent to use `redline-design` whenever you want to create, refine, edit, or replace 2D/3D game assets.

### 2. Standalone Use
Open [`templates/workbench.html`](templates/workbench.html) in **Chrome or Edge**, click **Open Project Folder** (or drag-and-drop 2D/3D files), mark your red-pen edits, and export or send to your AI agent.

---

## Project Structure

```text
redline-design/
├── SKILL.md                  # Global English AI Agent skill specification
├── README.md                 # English documentation (default)
├── README.ko.md              # Korean documentation
├── README.ja.md              # Japanese documentation
├── README.zh.md              # Simplified Chinese documentation
└── templates/
    └── workbench.html        # Zero-server single-file HTML workbench
```

## Notes
- Direct project-folder writes use Chromium's File System Access API (Chrome / Edge); Firefox and Safari use download fallback.
- Three.js modules are loaded via `cdn.jsdelivr.net` ESM import map.
- External 3D/2D APIs that block browser CORS can be used via a Custom REST proxy or the **Send to AI Agent** mode.
