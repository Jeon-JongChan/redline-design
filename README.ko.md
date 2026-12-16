<p align="center">
  <a href="README.md">English</a> | <strong>한국어</strong> | <a href="README.ja.md">日本語</a> | <a href="README.zh.md">简体中文</a>
</p>

# redline-design

> *"Show, don't prompt — Redpen Teacher for AI 2D & 3D Design."*

게임·디자인 제작 시 텍스트 프롬프트만으로 2D 그림(스프라이트·텍스처·UI·컨셉아트)이나 3D 모델의 형태를 맞추기 어려울 때 사용하는 **무설치 단일 HTML 빨간펜 워크벤치 & AI 에이전트 스킬**입니다.

---

## 주요 기능

1. **무설치 단일 HTML 워크벤치 (`templates/workbench.html`)**
   - 로컬 서버나 빌드 과정이 필요 없습니다.
   - **수정·다듬기·교체 모드(`edit`)**: AI 에이전트가 기존 2D/3D 에셋을 스캔(또는 코드 기반 모델을 파일로 추출)해 `.redline/workbench.html`에 자동 연결·내장하므로 열자마자 바로 작업할 수 있습니다.
   - **신규 생성 모드(`create`)**: 빈 캔버스에서 바로 스케치할 수 있도록 열립니다.
   - Chrome/Edge File System Access API(`showDirectoryPicker`)로 프로젝트 폴더 직접 스캔·저장을 지원하며, Firefox/Safari에서는 드래그&드롭 및 다운로드 폴백으로 동작합니다.
2. **Three.js 3D 뷰어 & 자동 4면도(Front · Back · Side · Top) 생성**
   - `.glb`, `.gltf`, `.obj` 모델을 로드하고 와이어프레임/카메라 회전을 지원합니다.
   - 레퍼런스 사진이 없는 3D 모델은 **정면·후면·우측면·윗면 2×2 직교 4면도 시트**를 자동 생성해 클릭 한 번으로 2D 빨간펜 캔버스에 올립니다.
3. **레이어 분리 2D 빨간펜 캔버스**
   - 배경 레이어와 주석 레이어가 분리되어 지우개/초기화 시 원본이 손상되지 않습니다.
   - 브러시(`B`), 화살표(`A`), 사각형(`R`), 원(`C`), 텍스트 메모(`T`), 지우개(`E`), 색상/굵기, 주석 토글, 30스텝 실행취소/다시실행(`Ctrl+Z`/`Ctrl+Y`).
4. **2가지 요청 전달 방식**
   - **AI 에이전트 전달**: `.redline/requests/<id>/`에 `composite.png`, `markup_only.png`, `request.json`을 저장하고 에이전트 지시문을 클립보드에 복사합니다.
   - **외부 API 직접 호출**: Gemini Image, OpenAI Images Edits, Meshy, Tripo3D, Custom REST 프리셋 지원 (API 키는 브라우저 `localStorage`에만 보관).
5. **멀티 게임 엔진 & DCC 내보내기 + Blender 연계**
   - **3D 프리셋 (`.glb`, `.gltf`, `.obj`, `.stl`)**:
     - **Unity** (1m 스케일, Z축 반전)
     - **Unreal Engine 5** (1m = 100cm 스케일, glTF / Z-Up 옵션)
     - **Godot 4** (네이티브 `.glb`, 1m, Y-Up)
     - **Roblox Studio** (`.glb` + 원클릭 `3.57` Studs 배율)
     - **Three.js / Babylon.js / WebGL** (바이너리 `.glb`)
     - **Blender / DCC 연계** (원본 피벗 유지, `manifest.json`에 `.blend`/엔진/수정 이력 관리)
     - **3D 프린트 / CAD** (Z-Up Binary `.stl`)
   - **2D 프리셋 (`.png`, `.webp`)**: 원본 또는 게임 텍스처용 PoT 해상도(`64`~`4096`), 합성본/원본만/투명 빨간펜 마스크 선택.

---

## 설치 및 사용법

1. 이 저장소를 AI 에이전트의 스킬 디렉터리(예: `~/.gemini/config/skills/redline-design`)에 복제하거나 심볼릭 링크로 등록합니다.
2. 디자인 생성·수정·교체가 필요할 때 에이전트에게 `redline-design` 스킬을 요청하면 `.redline/workbench.html`이 자동 생성됩니다.
3. 단독 테스트 시 [`templates/workbench.html`](templates/workbench.html)을 Chrome/Edge로 바로 열어 사용할 수 있습니다.
