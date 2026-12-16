---
name: redline-design
description: >
  Show, don't prompt — Redpen Teacher for AI 2D & 3D Design.
  Use when designing, refining, editing, or replacing 2D assets (sprites, textures,
  UI, concept art), 3D models (.glb, .gltf, .obj), characters, props, or game worlds
  where text prompts alone are not enough. Generates a single-file interactive HTML
  redline workbench pre-bound to the project's assets so the user can sketch or mark
  corrections directly over 2D images or auto-generated Three.js 4-view orthographic
  sheets, then send results to the AI agent or external APIs and export to major game engines.
license: MIT
---

# redline-design

> *"Show, don't prompt — Redpen Teacher for AI 2D & 3D Design."*

A visual feedback loop between the user and an AI agent. Instead of fighting text prompts to fix proportions, silhouettes, or layout, the agent generates a zero-server single-file HTML workbench from `templates/workbench.html` so the user can sketch or mark red-pen corrections directly on 2D art or auto-generated 3D 4-view sheets.

## When to Invoke

Invoke this skill whenever the user:
- Explicitly calls `redline-design`.
- Wants to **refine design**, **edit or replace** an existing character, prop, UI, texture, 3D model, or **design a game world/environment**.
- Needs visual red-pen markup over existing 2D/3D assets or auto-generated 4-view orthographic snapshots (Front / Back / Side / Top).
- Wants to export 2D/3D assets with engine-specific presets (Unity, Unreal Engine 5, Godot 4, Roblox Studio, WebGL/Three.js/Babylon.js, Blender/DCC, STL).

## Standard Project Workspace Layout

Use `.redline/` at the target project root as the single workspace for agent-HTML data exchange:

```text
<project-root>/
└── .redline/
    ├── workbench.html          # Single-file HTML workbench built from templates/workbench.html
    ├── manifest.json           # Lightweight source of truth: assets, status, Blender metadata, request queue
    ├── requests/
    │   └── <YYYYMMDD_HHMMSS>_<slug>/
    │       ├── composite.png   # Base image (or 4-view sheet) + red-pen markup
    │       ├── markup_only.png # Transparent red-pen layer only
    │       └── request.json    # User notes, target asset, engine & Blender metadata
    └── exports/                # Engine-ready exports (.glb, .gltf, .obj, .stl, .png, .webp)
```

## Workflow

```mermaid
flowchart LR
    A[1. User requests design/edit/replace] --> B{Intent}
    B -->|New from scratch| C1[mode: create<br/>Blank canvas workbench]
    B -->|Edit / Refine / Replace| C2[mode: edit<br/>Extract/scan existing assets<br/>Auto-bind into workbench.html]
    C1 --> D[2. User opens .redline/workbench.html & draws redline]
    C2 --> D
    D --> E{Delivery}
    E -->|Send to AI Agent| F1[3a. Save to .redline/requests/<br/>Agent reads & updates assets]
    E -->|Direct External API| F2[3b. Call Gemini / OpenAI / Meshy / Tripo / Custom]
    F1 --> G[4. Update manifest.json & export to Game Engine / Blender]
```

### Step 1: Determine Intent & Generate `.redline/workbench.html` (Mandatory Rules)

Always build `.redline/workbench.html` from this skill's `templates/workbench.html`.

#### Mode A — Create From Scratch (`mode: "create"`)
Use when creating a brand-new character, prop, UI, or world concept with no existing asset to revise:
1. Copy `templates/workbench.html` to `<project-root>/.redline/workbench.html`.
2. Inject `"mode": "create"` and `"projectRoot": "<absolute-project-path>"` into `<script id="redline-manifest" type="application/json">`.
3. Do not force-bind unrelated assets; the workbench opens directly on a blank 2D sketching canvas.

#### Mode B — Edit, Refine, or Replace (`mode: "edit"`)
Use when modifying, polishing, or replacing existing characters, props, textures, models, or world assets:
1. **Ensure existing assets exist as files**:
   - Scan `<project-root>` for 2D (`.png`, `.jpg`, `.jpeg`, `.webp`) and 3D (`.glb`, `.gltf`, `.obj`) assets (excluding `.git`, `node_modules`, `.redline`, `Library`, `Temp`).
   - If the target asset currently exists only inside code or procedural scripts (e.g., Three.js / Unity / Roblox procedural geometry) with no standalone file, **export or generate a snapshot file (`.obj`, `.glb`, or `.png`) first** so the user can visually inspect and mark it up.
2. **Auto-bind into `.redline/workbench.html`**:
   - Copy `templates/workbench.html` to `<project-root>/.redline/workbench.html`.
   - Inject into `<script id="redline-manifest" type="application/json">`:
     - `"mode": "edit"`
     - `"projectRoot"`: absolute project path
     - `"initialAssetId"`: the exact `id` of the primary asset the user wants to edit/replace
     - `"assets"`: scanned asset list with matched `referencePath` and `blender` metadata
     - `"dataUrl"`: Base64 data URL per asset (recommended for files ≤ 5 MB) so the user can double-click `.redline/workbench.html` and **immediately view/edit 2D images, 3D models, and auto-generated 4-view sheets without picking a folder or hitting `file://` CORS limits**.
3. **Write lightweight `.redline/manifest.json`**:
   - Save the same manifest JSON to `<project-root>/.redline/manifest.json` **without** `dataUrl` fields to keep the disk manifest clean and small.
4. Direct the user to open `.redline/workbench.html` in Chrome or Edge. (Connecting the project folder via the top button is optional and only needed for direct disk writes to `.redline/requests/` or loading very large >5 MB assets.)

### Step 2: Process User Redline Requests

When the user points to `.redline/requests/<reqId>/request.json` (or asks to apply the latest saved redline request):

1. Read `.redline/requests/<reqId>/request.json` to inspect `kind` (`2d` | `3d`), `targetAsset`, `prompt`, and `blender` metadata.
2. Inspect `.redline/requests/<reqId>/composite.png` (and `markup_only.png` if helpful) to understand all red-pen arrows, regions, text notes, and 4-view proportion changes.
3. Apply the requested changes:
   - **2D**: Regenerate or edit the target image/sprite/texture.
   - **3D**: Update the procedural generator, call a 3D generation tool/API, or hand off to Blender (Python script / Blender MCP) using `blender.blend_path` and `target_engine`.
4. Update `.redline/manifest.json`: mark the request `status` as `"done"`, update the asset `status` (`draft` | `blender_ready` | `approved`), append a short entry to `blender.revision_history`, and refresh `.redline/workbench.html` if another iteration is needed.

## Data Schemas

### `manifest.json`

```json
{
  "version": "1.0.0",
  "mode": "edit",
  "initialAssetId": "assets/models/hero.glb",
  "projectName": "my-game",
  "projectRoot": "/abs/path/to/my-game",
  "updatedAt": "2026-12-16T13:40:00.000Z",
  "assets": [
    {
      "id": "assets/models/hero.glb",
      "name": "hero.glb",
      "path": "assets/models/hero.glb",
      "type": "3d",
      "referencePath": "assets/models/hero_ref.png",
      "status": "review",
      "blender": {
        "blend_path": "assets/blender/hero.blend",
        "target_engine": "unity",
        "revision_history": []
      }
    }
  ],
  "pendingRequests": [
    {
      "id": "20261216_224000_hero",
      "path": ".redline/requests/20261216_224000_hero/request.json",
      "status": "pending"
    }
  ]
}
```

### Supported Export Presets (Built into `templates/workbench.html`)
- **3D**: `.glb`, `.gltf`, `.obj`, `.stl` with presets for **Unity**, **Unreal Engine 5 (1m = 100cm)**, **Godot 4**, **Roblox Studio (incl. 3.57 Studs)**, **Three.js / Babylon.js / WebGL**, **Blender / DCC handoff**, and **3D Print / CAD** (scale, pivot normalization, Flip Z, Y-Up → Z-Up).
- **2D**: `.png` and `.webp` with Power-of-Two texture sizes (`64`–`4096` or original) and layer selection (composite, background only, or transparent redline mask).

## Security & Constraints

- External API keys are stored strictly in browser `localStorage`; never write API keys into `manifest.json`, `request.json`, or `workbench.html`.
- File System Access API (`showDirectoryPicker`) direct disk writes require Chromium-based browsers (Chrome / Edge); Firefox and Safari automatically fall back to drag-and-drop and file download.
