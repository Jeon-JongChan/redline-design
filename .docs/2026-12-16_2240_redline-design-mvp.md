# 2026-12-16 22:40 — `redline-design` MVP 구현 보고서

## 1. 작업 개요
- 대상 저장소: `e:\projects\redline-design` (`main` 브랜치 초기 생성)
- 구현 목표: 로컬 서버 없이 단일 HTML 파일로 동작하는 2D/3D 빨간펜 워크벤치, AI 에이전트 스킬 정의(`SKILL.md`), 사용자 문서(`README.md`), 정합성 검증 스크립트 구축.

## 2. 생성 파일 및 코드 구조

| 파일 | 역할 |
|---|---|
| `templates/workbench.html` | 단일 HTML 워크벤치 (에셋 스캔/목록, 2D 빨간펜 캔버스, Three.js 3D 뷰어 및 자동 4면도, AI 에이전트/외부 API 연동, Roblox·Unity 내보내기) |
| `SKILL.md` | `redline-design` 스킬 호출 조건, `.redline/` 디렉터리 규약, `manifest.json`/`request.json` 스키마 및 에이전트 워크플로우 |
| `README.md` | 프로젝트 소개, 아키텍처 다이어그램, 설치/사용법 및 제약사항 문서 |
| `.gitignore` | OS/에디터 임시 파일 및 런타임 산출물(`.redline/requests/`, `.redline/exports/`) 제외 규칙 |
| `.tools/.test/verify_workbench.py` | HTML 내장 JSON, `importmap`, JS `getElementById` 참조 정합성(67개 ID), 핵심 심볼 및 `SKILL.md` 프론트매터 자동 검증 |

## 3. 핵심 구현 메커니즘

### 3.1 중앙 상태 관리 (`WorkbenchStore`)
- `<script id="redline-manifest" type="application/json">` 블록과 프로젝트 폴더의 `.redline/manifest.json`을 단일 진실 공급원으로 통합 관리.
- File System Access API(`window.showDirectoryPicker`)로 프로젝트 폴더 내 2D(`.png`, `.jpg`, `.jpeg`, `.webp`) 및 3D(`.glb`, `.gltf`, `.obj`) 파일을 재귀 스캔(숨김 폴더, `.git`, `node_modules`, `.redline`, `Library`, `Temp` 제외)하고 `Blob URL`로 매핑.
- 3D 모델과 동일 베이스명 또는 `_ref` 접미사 이미지를 레퍼런스로 자동 연결.

### 3.2 2D 빨간펜 캔버스 (`RedlineCanvas`)
- `bgCanvas`(배경)와 `drawCanvas`(주석) 듀얼 캔버스 구조로 지우개/초기화 시 원본 보호.
- 지원 도구: 자유 브러시(`B`), 화살표(`A`), 사각형(`R`), 원(`C`), 텍스트 메모(`T`), 지우개(`E`), 색상/굵기, 주석 토글, 30스텝 Undo/Redo(`Ctrl+Z`/`Ctrl+Y`).

### 3.3 Three.js 3D 뷰어 · 자동 4면도 · 엔진 내보내기 (`ThreeViewport`)
- `cdn.jsdelivr.net` Three.js `0.170.0` ESM import map 사용 (`OrbitControls`, `GLTFLoader`, `OBJLoader`, `GLTFExporter`, `OBJExporter`).
- `renderFourViewSheet()`: 별도 오프스크린 `WebGLRenderer`와 `OrthographicCamera`로 정면(Front)·후면(Back)·우측면(Side)·윗면(Top) 2×2 시트를 렌더링해 2D 캔버스 배경으로 즉시 전송.
- `exportModel()`: 로드된 모델을 복제(`clone(true)`)한 뒤 스케일 배율(Roblox Stud `3.57` 프리셋 포함), 피벗 정규화(`bottom-center`/`center`/`keep`), Unity Z축 반전을 적용해 `.glb`/`.gltf`/`.obj` Blob 생성.

### 3.4 요청 전달 및 Blender 연계 대비
- **AI 에이전트 전달**: `.redline/requests/<YYYYMMDD_HHMMSS>_<slug>/`에 `composite.png`, `markup_only.png`, `request.json` 저장 및 `.redline/manifest.json` 갱신(폴더 미연결 시 브라우저 다운로드 폴백).
- **외부 API 직접 호출**: Gemini Image, OpenAI Images Edits, Meshy, Tripo3D, Custom REST 프리셋 지원. API 키는 브라우저 `localStorage`에만 보관.
- **Blender 메타데이터**: 에셋별 `blender.blend_path`, `blender.target_engine`, `blender.revision_history`, `status` 필드를 `manifest.json`과 `request.json`에 일관 유지.

## 4. 검증 결과
- 실행 명령: `python .tools/.test/verify_workbench.py`
- 결과: 종료 코드 `0` (`67 DOM IDs matched`, `manifest`/`importmap` JSON 파싱 통과, `SKILL.md` 프론트매터 검증 통과).
