"""
redline-design 단일 HTML 워크벤치 및 SKILL.md 구조/정합성 자동 검증 스크립트
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WORKBENCH = ROOT / "templates" / "workbench.html"
SKILL_MD = ROOT / "SKILL.md"


def verify_workbench() -> None:
    """workbench.html의 JSON 블록, DOM ID 참조 정합성, 핵심 심볼 존재 여부를 검증한다."""
    html = WORKBENCH.read_text(encoding="utf-8")

    # 1. Manifest JSON 블록 파싱 검증
    mf_match = re.search(
        r'<script\s+id="redline-manifest"\s+type="application/json">\s*(.*?)\s*</script>',
        html,
        re.DOTALL,
    )
    assert mf_match, "redline-manifest JSON 블록을 찾을 수 없습니다."
    mf = json.loads(mf_match.group(1))
    for key in ("version", "projectName", "assets", "pendingRequests"):
        assert key in mf, f"manifest 필수 키 누락: {key}"

    # 2. Import map JSON 파싱 검증
    im_match = re.search(
        r'<script\s+type="importmap">\s*(.*?)\s*</script>',
        html,
        re.DOTALL,
    )
    assert im_match, "importmap JSON 블록을 찾을 수 없습니다."
    im = json.loads(im_match.group(1))
    assert "three" in im.get("imports", {}), "importmap에 three 항목이 없습니다."
    assert "three/addons/" in im.get("imports", {}), "importmap에 three/addons/ 항목이 없습니다."

    # 3. JS에서 참조하는 모든 getElementById가 실제 HTML id로 존재하는지 검증
    declared_ids = set(re.findall(r'\bid="([^"]+)"', html))
    referenced_ids = set(re.findall(r"getElementById\(['\"]([^'\"]+)['\"]\)", html))
    missing_ids = sorted(referenced_ids - declared_ids)
    assert not missing_ids, f"HTML에 정의되지 않은 DOM ID 참조 발견: {missing_ids}"

    # 4. 핵심 기능 심볼 존재 여부 검증
    for symbol in (
        "showDirectoryPicker",
        "WorkbenchStore",
        "RedlineCanvas",
        "ThreeViewport",
        "renderFourViewSheet",
        "exportModel",
        "callExternalApi",
        "GLTFExporter",
        "OBJExporter",
    ):
        assert symbol in html, f"핵심 심볼 누락: {symbol}"

    print(f"OK: workbench.html verified ({len(referenced_ids)} DOM IDs matched)")


def verify_skill() -> None:
    """SKILL.md의 YAML 프론트매터 필수 필드를 검증한다."""
    text = SKILL_MD.read_text(encoding="utf-8")
    assert text.startswith("---\n"), "SKILL.md 프론트매터 시작 구분자가 없습니다."
    fm_end = text.find("\n---\n", 4)
    assert fm_end > 0, "SKILL.md 프론트매터 종료 구분자가 없습니다."
    fm = text[4:fm_end]
    assert "name: redline-design" in fm, "SKILL.md name 필드가 redline-design이 아닙니다."
    assert "description:" in fm, "SKILL.md description 필드가 누락되었습니다."
    print("OK: SKILL.md frontmatter verified")


if __name__ == "__main__":
    verify_workbench()
    verify_skill()
