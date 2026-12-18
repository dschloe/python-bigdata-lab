"""스펙(tools/exercises_spec, tools/bigdata_spec)에서 웹사이트용 docs/content.json 을 만든다.

사용법:  python tools/build_site.py
- 정적 파일(index.html, app.js, style.css)은 docs/ 에 직접 들어 있다.
- 이 스크립트는 문제 데이터(docs/content.json)만 생성한다. GitHub Pages: main 브랜치 /docs.
"""
from __future__ import annotations

import json
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_notebooks import (  # noqa: E402
    BIGDATA_SPEC_DIR,
    CHECK_HELPER,
    NUMPY_SPEC_DIR,
    ROOT,
    SPEC_DIR,
    load,
    thunkify,
)

for _s in (sys.stdout, sys.stderr):  # 한국어 Windows 콘솔(cp949) 대응
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")

DOCS = ROOT / "docs"
BIGDATA_PACKAGES = ["numpy", "pandas", "scipy", "scikit-learn"]


def short_intro(intro: str) -> str:
    """INTRO 중 '목표'와 '예상 시간' 줄만 뽑는다 (노트북 전용 안내문 제외)."""
    keep = [ln.strip() for ln in intro.splitlines() if ln.strip().startswith(("**목표", "**예상"))]
    return "  \n".join(keep)


def lesson_from(spec, track: str, data: dict[str, str] | None = None) -> dict:
    problems = []
    for p in spec.PROBLEMS:
        problems.append(
            {
                "title": p["title"],
                "level": p["level"],
                "concept": p.get("concept", ""),
                "prompt": p["prompt"],
                "stub": p["stub"],
                "solution": p["solution"],
                "check": f"_hints = {p['hints']!r}\n{thunkify(p['check'])}",
                "hints": p["hints"],
                "explain": p.get("explain", ""),
            }
        )
    return {
        "id": f"{track}-{spec.SLUG}",
        "slug": spec.SLUG,
        "title": spec.TITLE,
        "intro": short_intro(spec.INTRO),
        "packages": BIGDATA_PACKAGES if track == "bigdata" else ["numpy"] if track == "numpy" else [],
        "data": data or {},
        "problems": problems,
    }


def bigdata_data(spec) -> dict[str, str]:
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp)
        spec.generate(out)
        return {p.name: p.read_text(encoding="utf-8") for p in sorted(out.glob("*.csv"))}


def main() -> int:
    py = [lesson_from(load(p), "python") for p in sorted(SPEC_DIR.glob("ex*.py"))]
    npy = [lesson_from(load(p), "numpy") for p in sorted(NUMPY_SPEC_DIR.glob("np*.py"))]
    bd = []
    for p in sorted(BIGDATA_SPEC_DIR.glob("bd*.py")):
        spec = load(p)
        bd.append(lesson_from(spec, "bigdata", bigdata_data(spec)))

    content = {
        "helper": CHECK_HELPER,
        "tracks": [
            {
                "id": "python",
                "title": "파이썬 기초",
                "desc": "환경설정 걱정 없이 브라우저에서 바로 코딩하며 익히는 기초문법.",
                "lessons": py,
            },
            {
                "id": "numpy",
                "title": "numpy",
                "desc": "배열 만들기부터 브로드캐스팅, 선형대수, 난수와 기술통계까지. pandas와 머신러닝의 바탕.",
                "lessons": npy,
            },
            {
                "id": "bigdata",
                "title": "빅데이터 분석기사 실기",
                "desc": "작업형 1·2·3 유형을 직접 만든 가상 데이터로 연습하는 창작 모의문제.",
                "lessons": bd,
            },
        ],
    }
    DOCS.mkdir(exist_ok=True)
    out = DOCS / "content.json"
    out.write_text(json.dumps(content, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    n_prob = sum(len(le["problems"]) for t in content["tracks"] for le in t["lessons"])
    print(f"wrote {out.relative_to(ROOT)}: 파이썬 {len(py)}회차, numpy {len(npy)}수업, 빅분기 {len(bd)}세트, 문제 {n_prob}개, {out.stat().st_size // 1024} KB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
