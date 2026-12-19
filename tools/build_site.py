"""스펙(tools/*_spec)에서 웹사이트용 docs/content.json 을 만든다.

사용법:  python tools/build_site.py
- 정적 파일(index.html, app.js, style.css)은 docs/ 에 직접 들어 있다.
- 이 스크립트는 문제 데이터(docs/content.json)만 생성한다. GitHub Pages: main 브랜치 /docs.
"""
from __future__ import annotations

import json
import os
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_notebooks import (  # noqa: E402
    BIGDATA_SPEC_DIR,
    CHECK_HELPER,
    DATA_TRACKS,
    NUMPY_SPEC_DIR,
    PANDAS_SPEC_DIR,
    ROOT,
    SPEC_DIR,
    TEXTMINING_SPEC_DIR,
    load,
    thunkify,
)

for _s in (sys.stdout, sys.stderr):  # 한국어 Windows 콘솔(cp949) 대응
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")

DOCS = ROOT / "docs"
BIGDATA_PACKAGES = ["numpy", "pandas", "scipy", "scikit-learn"]
PANDAS_PACKAGES = ["numpy", "pandas"]
# pandas 트랙에 함께 싣는 빅분기 입문 수업 (같은 id를 써서 기록·링크가 한 곳으로 모인다)
PANDAS_INTRO = ["p0_01_series_dataframe", "p0_02_select_filter", "p0_03_clean_transform", "p0_04_groupby_merge"]


DATA_TRACK_INFO = {
    "viz": {
        "title": "시각화",
        "desc": "matplotlib의 Figure·Axes부터 선·막대·히스토그램·산점도, 여러 칸, 꾸미기, seaborn까지. 채점은 그림 객체(제목·축·선과 막대 개수·그린 값)로.",
    },
    "stats": {
        "title": "통계 실습",
        "desc": "확률·분포·표본분포·추정·검정을 numpy 시뮬레이션과 scipy로 직접 계산해 이론 글의 숫자를 다시 확인한다.",
    },
    "regression": {
        "title": "회귀 실습",
        "desc": "최소제곱에서 다중회귀, 로지스틱·포아송, 릿지·라쏘·엘라스틱넷까지 numpy로 직접 계산하며 이론 글과 짝을 맞춘다.",
    },
}


def packages_for(track: str, slug: str) -> list[str]:
    import ai_tracks

    if ai_tracks.packages_for(track):
        return ai_tracks.packages_for(track)
    if track == "pandas" or (track == "bigdata" and slug.startswith("p0_")):
        return PANDAS_PACKAGES  # 입문 수업은 scipy·scikit-learn(약 15MB)을 받지 않는다
    if track == "bigdata":
        return BIGDATA_PACKAGES
    return ["numpy"] if track == "numpy" else []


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
                # 그럴듯한 오답 코드: tools/pyodide_check 가 채점에서 ❌로 떨어지는지 본다 (daylang 가져오기에서는 뺀다).
                **({"wrong": p["wrong"]} if p.get("wrong") else {}),
            }
        )
    return {
        "id": f"{track}-{spec.SLUG}",
        "slug": spec.SLUG,
        "title": spec.TITLE,
        "intro": short_intro(spec.INTRO),
        # 스펙이 PACKAGES를 적으면 그대로 쓴다 (데이터 분석 트랙: scipy·seaborn은 그 수업에서만).
        "packages": list(spec.PACKAGES)
        if hasattr(spec, "PACKAGES")
        else packages_for(track, spec.SLUG)
        + (["matplotlib"] if any("matplotlib" in p["solution"] or ".plot(" in p["solution"] for p in spec.PROBLEMS) else []),
        "data": data or {},
        # 짝이 되는 이론 글 (daylang /data/papers/<slug>). 사이트는 date가 지난 뒤에만 링크를 건다.
        **({"paper": spec.PAPER} if hasattr(spec, "PAPER") else {}),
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

    pd_new = []
    for p in sorted(PANDAS_SPEC_DIR.glob("pd*.py")):
        spec = load(p)
        pd_new.append(lesson_from(spec, "pandas", bigdata_data(spec)))
    by_slug = {le["slug"]: le for le in bd}
    pandas_lessons = [by_slug[s] for s in PANDAS_INTRO] + pd_new

    tm = [lesson_from(load(p), "textmining") for p in sorted(TEXTMINING_SPEC_DIR.glob("tm*.py"))]
    data_tracks = []
    for track, spec_dir, prefix in DATA_TRACKS:
        lessons = []
        for p in sorted(spec_dir.glob(f"{prefix}*.py")):
            spec = load(p)
            lessons.append(lesson_from(spec, track, bigdata_data(spec) if hasattr(spec, "generate") else {}))
        if lessons:
            data_tracks.append({"id": track, **DATA_TRACK_INFO[track], "lessons": lessons})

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
                "id": "pandas",
                "title": "pandas",
                "desc": "표 데이터 다루기: 읽기·선택·정리·집계에서 문자열·날짜, 재구조화, 시계열, 그래프, 종합 과제까지.",
                "lessons": pandas_lessons,
            },
            {
                "id": "textmining",
                "title": "텍스트 마이닝",
                "desc": "정제와 정규식, 한국어 어절·음절·자모, 형태소 표와 응집 점수, BPE 하위 단어까지. 표준 라이브러리로 직접 구현.",
                "lessons": tm,
            },
            {
                "id": "bigdata",
                "title": "빅데이터 분석기사 실기",
                "desc": "작업형 1·2·3 유형을 직접 만든 가상 데이터로 연습하는 창작 모의문제.",
                "lessons": bd,
            },
            *data_tracks,
        ],
    }
    # 인공지능 트랙은 따로 docs/content-ai.json 에도 쓴다 (daylang이 lab-ai.json 으로 가져감).
    import ai_tracks

    ai = ai_tracks.site_tracks(lesson_from)
    content["tracks"] += ai
    DOCS.mkdir(exist_ok=True)
    (DOCS / "content-ai.json").write_text(
        json.dumps({"helper": CHECK_HELPER, "tracks": ai}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8"
    )
    # LAB_CONTENT_OUT: 여러 작업이 동시에 돌 때 docs/content.json 대신 다른 파일에 쓴다.
    out = Path(os.environ["LAB_CONTENT_OUT"]).resolve() if os.environ.get("LAB_CONTENT_OUT") else DOCS / "content.json"
    out.write_text(json.dumps(content, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    n_prob = len({(le["id"], i) for t in content["tracks"] for le in t["lessons"] for i in range(len(le["problems"]))})
    for t in data_tracks:
        print(f"  {t['title']}: {len(t['lessons'])}수업 {sum(len(le['problems']) for le in t['lessons'])}문제")
    print(f"wrote {out}: 파이썬 {len(py)}회차, numpy {len(npy)}수업, pandas {len(pandas_lessons)}수업(입문 {len(PANDAS_INTRO)} 공유), 텍스트 마이닝 {len(tm)}수업, 빅분기 {len(bd)}세트, 문제 {n_prob}개, {out.stat().st_size // 1024} KB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
