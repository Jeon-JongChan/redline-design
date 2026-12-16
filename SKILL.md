---
name: redline-design
description: >
  Show, don't prompt — Redpen Teacher for AI 2D & 3D Design.
  게임·디자인 프로젝트에서 2D 이미지(스프라이트·텍스처·UI·컨셉아트)나 3D 모델을
  프롬프트만으로 수정하기 어려울 때, 에이전트와 사용자가 함께 쓰는 단일 HTML 빨간펜 워크벤치를
  생성하고 마크업 결과를 읽어 2D/3D 에셋을 반복 개선할 때 사용한다.
license: MIT
---

# redline-design

> *"Show, don't prompt — Redpen Teacher for AI 2D & 3D Design."*

사용자가 캔버스에 직접 스케치하거나 기존 2D/3D 에셋(또는 Three.js 자동 4면도) 위에 빨간펜으로 수정 지시를 표기하면, AI 에이전트 또는 외부 API가 이를 반영해 에셋을 반복 개선하는 워크플로우 스킬입니다.

## 호출 조건

- 사용자가 `redline-design` 스킬을 명시적으로 호출할 때
- 사용자가 다음과 같은 디자인·에셋 작업을 요청할 때:
  - *"디자인 다듬고 싶어"*, *"형태 좀 고치고 싶어"*
  - *"캐릭터나 에셋 수정/교체하고 싶어"*
  - *"월드/맵/프랍 만들고 싶어"*
- 2D 에셋(스프라이트, 텍스처, UI, 컨셉아트) 또는 3D 모델(`.glb`, `.gltf`, `.obj`)을 텍스트 프롬프트만으로 설명하기 어렵고 시각적 피드백(빨간펜 마크업)이 필요할 때

## 프로젝트 내 표준 경로 규약

대상 프로젝트 루트에 `.redline/` 디렉터리를 단일 작업 공간으로 사용합니다.

```text
<project-root>/
└── .redline/
    ├── workbench.html          # 단일 HTML 워크벤치 (templates/workbench.html 복사본)
    ├── manifest.json           # 에셋 목록 · 작업 상태 · Blender 메타데이터 · 요청 큐
    ├── requests/
    │   └── <YYYYMMDD_HHMMSS>_<slug>/
    │       ├── composite.png   # 원본(또는 4면도) + 빨간펜 합성 이미지
    │       ├── markup_only.png # 투명 배경 빨간펜 레이어
    │       └── request.json    # 수정 메모 · 대상 에셋 · 엔진/Blender 메타데이터
    └── exports/                # Roblox/Unity 내보내기 파일 (.glb, .gltf, .obj, .png)
```

## 워크플로우

```mermaid
flowchart LR
    A[1. 스킬 호출] --> B[2. 에이전트가 .redline/workbench.html 및 manifest.json 생성]
    B --> C[3. 사용자가 브라우저에서 폴더 연결 후 빨간펜 마크업]
    C --> D{요청 방식 선택}
    D -->|에이전트 전달| E[4a. .redline/requests/ 저장 → 에이전트가 읽고 에셋 수정]
    D -->|외부 API 직접| F[4b. Gemini/OpenAI/Meshy/Tripo 호출]
    E --> G[5. manifest.json 상태 갱신 & 필요 시 Blender 고도화 / 엔진 내보내기]
```

### 1단계: 의도 판별 및 워크벤치 생성 (필수 규칙)

사용자의 요청이 **신규 생성**인지 **기존 에셋 수정/교체**인지 먼저 판별하고, 반드시 `templates/workbench.html`을 기반으로 대상 프로젝트의 `.redline/workbench.html`을 생성합니다.

#### A. 신규 생성 모드 (`mode: "create"`) — 새 캐릭터/프랍/월드 컨셉을 처음부터 만들 때
- 기존 에셋을 억지로 연결할 필요 없이 `templates/workbench.html`을 `.redline/workbench.html`로 복사하고, `redline-manifest`에 `"mode": "create"`와 `"projectRoot"`만 채워 빈 캔버스에서 바로 스케치할 수 있게 제공합니다.

#### B. 수정 · 다듬기 · 교체 모드 (`mode: "edit"`) — 기존 캐릭터/에셋/월드를 수정·교체할 때
1. **기존 에셋 확보(필수)**: 대상 프로젝트에서 수정/교체할 기존 2D(`.png`, `.jpg`, `.webp`) 및 3D(`.glb`, `.gltf`, `.obj`) 에셋을 먼저 찾습니다.
   - 만약 기존 에셋이 아직 코드(예: Three.js/Roblox/Unity 스크립트 절차적 모델)나 엔진 내부에만 존재해 독립 파일이 없다면, **에이전트가 먼저 현재 상태를 `.obj`/`.glb`/`.png` 파일로 추출·생성**해 두어야 합니다.
2. **템플릿 기반 자동 연결(필수)**: `templates/workbench.html`을 기반으로 `.redline/workbench.html`을 생성하고, `<script id="redline-manifest" type="application/json">` 블록에 아래 항목을 **모두 자동으로 주입**합니다:
   - `"mode": "edit"`, `"projectRoot"`(프로젝트 절대 경로), `"initialAssetId"`(사용자가 수정하려는 핵심 대상 에셋 ID)
   - 스캔·확보한 에셋 목록(`assets[]`)과 레퍼런스 매칭(`referencePath`)
   - 사용자가 폴더를 따로 열지 않고 HTML만 열어도 즉시 2D/3D 뷰어와 자동 4면도가 동작하도록 각 에셋(권장 5MB 이하)의 Base64 `dataUrl`
3. **경량 매니페스트 저장**: `dataUrl`을 제외한 메타데이터를 `.redline/manifest.json`에 저장합니다.
4. 사용자에게 `.redline/workbench.html` 경로를 안내해 **열자마자 기존 에셋 위에 바로 빨간펜을 그을 수 있도록** 합니다.

### 2단계: 사용자 마크업 요청 처리

사용자가 `.redline/requests/<reqId>/request.json` 경로를 알려주거나 "방금 저장한 빨간펜 요청 처리해줘"라고 지시하면:

1. `.redline/requests/<reqId>/request.json`을 읽어 `kind`(`2d`/`3d`), `targetAsset`, `prompt`, `blender` 메타데이터를 확인합니다.
2. `.redline/requests/<reqId>/composite.png`(필요 시 `markup_only.png`)를 열어 빨간펜 표시(화살표, 영역, 텍스트 메모, 4면도 기준 비율)를 시각적으로 분석합니다.
3. 요청 유형에 따라 후속 작업을 수행합니다:
   - **2D**: 이미지 생성/편집 도구 또는 스크립트로 대상 에셋을 수정/생성
   - **3D**: Three.js/절차적 생성 스크립트, 3D API, 또는 Blender(스크립트/MCP)로 모델을 수정
4. 작업 완료 후 `.redline/manifest.json`에서 해당 `pendingRequests` 항목의 `status`를 `"done"`으로, 대상 에셋의 `status`를 `"draft"` 또는 `"blender_ready"`로 갱신하고 `blender.revision_history`에 변경 요약을 추가합니다.

## 데이터 스키마

### `manifest.json`

```json
{
  "version": "1.0.0",
  "projectName": "my-game",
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
        "target_engine": "roblox",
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

### `request.json`

```json
{
  "id": "20261216_224000_hero",
  "createdAt": "2026-12-16T13:40:00.000Z",
  "kind": "3d",
  "targetAsset": "assets/models/hero.glb",
  "prompt": "빨간 화살표 위치의 어깨 갑옷을 더 크게 키워줘",
  "files": {
    "composite": ".redline/requests/20261216_224000_hero/composite.png",
    "markupOnly": ".redline/requests/20261216_224000_hero/markup_only.png"
  },
  "blender": {
    "blend_path": "assets/blender/hero.blend",
    "target_engine": "roblox"
  }
}
```

## 주의사항

- 외부 API 키는 워크벤치 브라우저 `localStorage`에만 보관하며, `manifest.json`이나 `request.json`에 절대 기록하지 않습니다.
- File System Access API(`showDirectoryPicker`)를 지원하지 않는 브라우저(Firefox/Safari)에서는 사용자가 다운로드한 `composite.png`와 `request.json`을 `.redline/requests/`에 수동 배치한 뒤 에이전트에게 전달합니다.
