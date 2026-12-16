# redline-design

> *"Show, don't prompt — Redpen Teacher for AI 2D & 3D Design."*

게임 제작 시 AI 에이전트에게 2D 그림(스프라이트·텍스처·UI·컨셉아트)이나 3D 모델을 텍스트 프롬프트만으로 설명하기 어려울 때 사용하는 **단일 HTML 빨간펜 워크벤치 & AI 에이전트 스킬**입니다.

로컬 서버나 별도 패키지 설치 없이, 단일 HTML 파일(`templates/workbench.html`)만으로 프로젝트 에셋 탐색, Three.js 자동 4면도 생성, 2D 빨간펜 마크업, AI 에이전트/외부 API 연동, Roblox·Unity 내보내기까지 처리합니다.

---

## 주요 기능

1. **프로젝트 에셋 목록 & 레퍼런스 뷰어**
   - Chrome/Edge의 File System Access API(`showDirectoryPicker`)로 프로젝트 폴더를 직접 스캔해 2D(`.png`, `.jpg`, `.webp`) 및 3D(`.glb`, `.gltf`, `.obj`) 에셋을 목록화합니다.
   - `model.glb`와 같은 이름 또는 `_ref` 접미사 이미지를 레퍼런스 사진으로 자동 매칭합니다.
   - 폴더 연결이 없는 환경에서도 드래그&드롭 / 파일 선택 폴백으로 동작합니다.
2. **Three.js 3D 뷰어 & 자동 4면도(Front · Back · Side · Top) 생성**
   - 3D 모델에 별도 레퍼런스 사진이 없으면 OrthographicCamera 기반 **정면·후면·측면·윗면 4면도 시트**를 자동 렌더링합니다.
   - 생성된 4면도를 클릭 한 번으로 2D 빨간펜 캔버스에 올려 비율·실루엣 수정 지시를 바로 표기할 수 있습니다.
3. **2D 빨간펜 드로잉 & 마크업 캔버스**
   - 배경 레이어와 주석 레이어가 분리되어 지우개·초기화 시 원본이 손상되지 않습니다.
   - 브러시(`B`), 화살표(`A`), 사각형(`R`), 원(`C`), 텍스트 메모(`T`), 지우개(`E`), 색상/굵기, 주석 토글, 실행취소(`Ctrl+Z`)/다시실행(`Ctrl+Y`) 지원.
4. **생성/수정 요청 2가지 방식**
   - **① AI 에이전트 전달**: `composite.png`, `markup_only.png`, `request.json`을 프로젝트 `.redline/requests/<id>/`에 자동 저장하고 에이전트 지시문을 클립보드에 복사합니다.
   - **② 외부 API 직접 호출**: Gemini Image, OpenAI Images Edits, Meshy, Tripo3D, Custom REST 엔드포인트 지원 (API 키는 브라우저 `localStorage`에만 보관).
5. **Blender 고도화 연계 & 게임 엔진 내보내기**
   - `manifest.json`에 에셋별 `blender.blend_path`, `target_engine`, `status`, `revision_history`를 구조화해 추후 Blender 스크립트/MCP 연계에 바로 활용할 수 있습니다.
   - **Roblox / Unity 내보내기**: `.glb`, `.gltf`, `.obj` (스케일 배율, Roblox Stud `3.57` 원클릭, 피벗 정규화, Unity Z축 반전) 및 2D `.png`(원본 / 256~2048 리사이즈, 레이어 선택).

---

## 아키텍처 및 데이터 흐름

```mermaid
flowchart LR
    U[사용자] -->|빨간펜 스케치/마크업| WB[단일 HTML 워크벤치<br/>.redline/workbench.html]
    WB <-->|File System Access API<br/>또는 다운로드 폴백| FS[(프로젝트 .redline/<br/>manifest.json · requests/ · exports/)]
    AI[AI 에이전트<br/>SKILL.md] <-->|에셋 스캔 / 요청 읽기| FS
    WB -->|직접 요청 시| API[외부 2D/3D API<br/>Gemini · OpenAI · Meshy · Tripo]
    AI -.->|고도화 단계| BL[Blender / MCP]
    WB -->|내보내기| ENG[Roblox / Unity<br/>.glb · .gltf · .obj · .png]
```

---

## 프로젝트 구조

```text
redline-design/
├── SKILL.md                  # AI 에이전트 스킬 정의 및 데이터 교환 규약
├── README.md                 # 사용법 및 아키텍처 문서
├── templates/
│   └── workbench.html        # 무설치 단일 HTML 워크벤치
├── .tools/
│   └── .test/                # 워크벤치 구문·구조 자동 검증 스크립트
└── .docs/                    # 작업 기록 리포트
```

---

## 설치 및 사용법

### 1. AI 에이전트 스킬로 등록
이 저장소를 사용하는 AI 에이전트의 스킬 디렉터리(예: `~/.gemini/config/skills/redline-design` 등)에 복사하거나 심볼릭 링크로 연결한 뒤, 대화에서 `redline-design` 스킬을 호출합니다.

### 2. 단독 실행 (바로 써보기)
1. `templates/workbench.html`을 **Chrome 또는 Edge**로 엽니다. (인터넷 연결 시 Three.js CDN을 자동 로드)
2. 상단 **프로젝트 폴더 열기**를 눌러 게임 프로젝트 폴더를 선택하거나, 2D/3D 파일을 창에 드래그&드롭합니다.
3. 에셋을 선택(3D는 자동 4면도 생성) → 2D 캔버스에 빨간펜으로 수정 지시 → **AI 에이전트 전달** 또는 **외부 API 직접 호출**을 실행합니다.

---

## 참고 및 제약사항

- **브라우저**: 프로젝트 폴더 자동 스캔 및 `.redline/` 직접 저장은 Chromium 계열(Chrome / Edge)의 File System Access API가 필요합니다. Firefox/Safari에서는 드래그&드롭 및 브라우저 다운로드 폴백으로 동작합니다.
- **CORS**: 일부 외부 3D/2D API가 브라우저 직접 호출(CORS)을 허용하지 않는 경우, Custom REST 프록시를 사용하거나 **AI 에이전트 전달** 모드를 사용하세요.
- **Three.js 로드**: 단일 HTML 무설치를 위해 `cdn.jsdelivr.net` ESM 임포트를 사용합니다.
