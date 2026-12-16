---
name: redline-design
description: >
  Show, don't prompt — Redpen Teacher for AI 2D & 3D Design.
  Use when creating, refining, editing, or replacing 2D assets (sprites, textures,
  UI, concept art), 3D models (.glb, .gltf, .obj), characters, props, or game worlds.
  Generates a single-file HTML redline workbench from templates/workbench.html so the
  user can sketch or mark red-pen corrections on 2D art or auto-generated 3D 4-view sheets.
license: MIT
---

# redline-design

Visual red-pen feedback loop between user and AI agent using a zero-server single-file HTML workbench (`templates/workbench.html`).

## Triggers
- Explicit `redline-design` call.
- Requests to create, refine, edit, or replace 2D/3D assets, characters, props, UI, textures, or game worlds where visual feedback beats text prompts.

## Workspace Layout (`<project-root>/.redline/`)
- `workbench.html`: Built from `templates/workbench.html` with injected manifest.
- `manifest.json`: Lightweight state (`mode`, `initialAssetId`, `projectRoot`, `assets[]`, `pendingRequests[]`) — **no `dataUrl`**.
- `requests/<YYYYMMDD_HHMMSS>_<slug>/`: `composite.png`, `markup_only.png`, `request.json`.
- `exports/`: Engine-ready outputs (`.glb`, `.gltf`, `.obj`, `.stl`, `.png`, `.webp`).

## Step 1: Build `.redline/workbench.html` from `templates/workbench.html`

### Mode A — Create From Scratch (`mode: "create"`)
For brand-new concepts/characters/worlds with no existing target asset:
1. Copy `templates/workbench.html` -> `<project-root>/.redline/workbench.html`.
2. Set `lang: "<user-lang>"` (`"en"`, `"ko"`, `"ja"`, `"zh"`), `mode: "create"`, and `projectRoot: "<abs-path>"` in `<script id="redline-manifest" type="application/json">`.
3. Do not force-bind unrelated assets; opens directly on a blank 2D canvas.

### Mode B — Edit / Refine / Replace (`mode: "edit"`)
For modifying, polishing, or replacing existing assets:
1. Scan `<project-root>` for 2D (`.png`, `.jpg`, `.jpeg`, `.webp`) and 3D (`.glb`, `.gltf`, `.obj`), skipping `.git`, `node_modules`, `.redline`, `Library`, `Temp`.
2. **If the target asset exists only in code/procedural scripts with no standalone file, export/generate a `.obj`, `.glb`, or `.png` snapshot first.**
3. Copy `templates/workbench.html` -> `<project-root>/.redline/workbench.html` and inject into `<script id="redline-manifest" type="application/json">`:
   - `lang: "<user-lang>"` (`"en"`, `"ko"`, `"ja"`, `"zh"`), `mode: "edit"`, `projectRoot`, `initialAssetId` (primary target asset `id`).
   - `assets[]` with `id`, `name`, `path`, `type` (`"2d"` | `"3d"`), `referencePath`, `status`, `blender: { blend_path, target_engine, revision_history }`.
   - `dataUrl` (Base64 data URL) per asset <= 5 MB so opening `.redline/workbench.html` directly loads 2D images, 3D models, and auto 4-view sheets with zero folder picking or `file://` CORS errors.
4. Write the same manifest **without `dataUrl`** to `<project-root>/.redline/manifest.json`.
5. Tell the user to open `.redline/workbench.html` in Chrome/Edge (folder connect button is optional for direct disk writes or >5 MB files).

## Step 2: Process Redline Requests
When the user references `.redline/requests/<reqId>/request.json`:
1. Read `request.json` (`kind`, `targetAsset`, `prompt`, `blender`) and visually inspect `composite.png` (and `markup_only.png` if needed).
2. Apply the requested 2D or 3D changes (image generation/edit, procedural script update, 3D API, or Blender script/MCP using `blender.blend_path` & `target_engine`).
3. Update `.redline/manifest.json` (`pendingRequests[].status = "done"`, asset `status`, `blender.revision_history`) and refresh `.redline/workbench.html` if further iteration is needed.

## Built-in Export Presets
- **3D**: `.glb`, `.gltf`, `.obj`, `.stl` — Unity (1m, Flip Z), Unreal Engine 5 (100cm), Godot 4 (native `.glb`), Roblox Studio (`.glb` / `3.57` Studs), Three.js/Babylon.js/WebGL, Blender/DCC (keep pivot), 3D Print/CAD (Z-Up `.stl`).
- **2D**: `.png`, `.webp` — Original or PoT (`64`–`4096`), composite / background-only / transparent markup mask.

## Rules
- Never write external API keys into `manifest.json`, `request.json`, or `workbench.html` (keys stay in browser `localStorage` only).
- Non-Chromium browsers (Firefox/Safari) fall back to drag-and-drop and file downloads.
