"""인공지능 트랙(분류·회귀 예측·군집·이미지) 스펙을 다룬다.

스펙: tools/ai_spec/<접두사><번호>_<주제>.py  (c=분류, r=회귀 예측, u=군집, i=이미지)
  다른 트랙과 같은 모양(SLUG, TITLE, INTRO, PROBLEMS, 선택 generate(outdir))이고,
  문제 dict에 `wrong`(그럴듯한 오답 코드 목록)을 더 둔다. 오답은 사이트에 싣지 않고 검사에만 쓴다.

build_notebooks.py · verify_solutions.py · build_site.py 가 이 모듈을 불러 쓴다.
  python tools/ai_tracks.py --wrong            오답이 모두 ❌(또는 오류)로 떨어지는지 확인
  python tools/ai_tracks.py --fill <스펙.py>    check(..., ...) 의 `...` 자리를 정답 코드 실행값으로 채움
  python tools/ai_tracks.py --dump <out.json>  브라우저 엔진(Pyodide) 검사용: 수업·오답·데이터를 한 파일로
"""
from __future__ import annotations

import argparse
import ast
import contextlib
import io
import json
import os
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_notebooks import CHECK_HELPER, ROOT, build, load, thunkify  # noqa: E402

for _s in (sys.stdout, sys.stderr):
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")

AI_SPEC_DIR = ROOT / "tools" / "ai_spec"
AI_DIR = ROOT / "ai"

ML_PACKAGES = ["numpy", "pandas", "scipy", "scikit-learn"]
IMAGE_PACKAGES = ["numpy", "scipy", "scikit-image"]

# 트랙 id는 daylang /code 의 계획 이름(ml-clf, ml-reg, ml-unsup)과 맞춘다.
TRACKS = [
    {
        "id": "ml-clf",
        "prefix": "c",
        "title": "분류",
        "desc": "로지스틱 회귀, 결정 트리와 앙상블, 평가지표, 불균형 데이터, ROC까지. scikit-learn으로 '어느 쪽인가'를 맞히는 모델.",
        "packages": ML_PACKAGES,
    },
    {
        "id": "ml-reg",
        "prefix": "r",
        "title": "회귀 예측",
        "desc": "선형회귀와 평가지표, 다항·범주형 특성, 릿지·라쏘 규제, 교차검증, 트리 앙상블, 파이프라인 종합까지. 숫자를 예측하는 모델.",
        "packages": ML_PACKAGES,
    },
    {
        "id": "ml-unsup",
        "prefix": "u",
        "title": "군집",
        "desc": "정답 없이 비슷한 것끼리 묶기: K-평균과 k 고르기, 계층 군집, DBSCAN, PCA 차원 축소.",
        "packages": ML_PACKAGES,
    },
    {
        "id": "image",
        "prefix": "i",
        "title": "이미지",
        "desc": "이미지는 숫자 배열: 색 채널, 필터와 합성곱, 가장자리, 임계값과 윤곽선, numpy로 손수 계산하는 CNN 한 층.",
        "packages": IMAGE_PACKAGES,
    },
]


def track_specs(track: dict) -> list:
    return [load(p) for p in sorted(AI_SPEC_DIR.glob(f"{track['prefix']}[0-9][0-9]_*.py"))]


def all_specs():
    for t in TRACKS:
        for spec in track_specs(t):
            yield t, spec


def spec_data(spec) -> dict[str, str]:
    if not hasattr(spec, "generate"):
        return {}
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp)
        spec.generate(out)
        return {p.name: p.read_text(encoding="utf-8") for p in sorted(out.glob("*.csv"))}


# ---------- 노트북 ----------
def build_notebooks() -> None:
    for _t, spec in all_specs():
        for solved, folder, name in ((False, "exercises", "student"), (True, "solutions", "solution")):
            base = AI_DIR / folder / spec.SLUG
            files: list[str] = []
            if hasattr(spec, "generate"):
                data_dir = base / "data"
                data_dir.mkdir(parents=True, exist_ok=True)
                spec.generate(data_dir)
                files = sorted(p.name for p in data_dir.glob("*.csv"))
            base.mkdir(parents=True, exist_ok=True)
            nb = build(spec, solved, files)
            text = json.dumps(nb, ensure_ascii=False, indent=1).replace("/bigdata/exercises/", "/ai/exercises/")
            out = base / f"{name}.ipynb"
            out.write_text(text + "\n", encoding="utf-8")
            print("wrote", out.relative_to(ROOT))


def solution_paths() -> list[Path]:
    return sorted((AI_DIR / "solutions").glob("*/solution.ipynb"))


# ---------- 사이트 ----------
def site_tracks(lesson_from) -> list[dict]:
    """build_site.lesson_from(spec, track, data)로 수업을 만들고 트랙 dict 목록을 돌려준다."""
    out = []
    for t in TRACKS:
        lessons = [lesson_from(spec, t["id"], spec_data(spec)) for spec in track_specs(t)]
        if lessons:
            out.append({"id": t["id"], "title": t["title"], "desc": t["desc"], "lessons": lessons})
    return out


def packages_for(track: str) -> list[str] | None:
    for t in TRACKS:
        if t["id"] == track:
            return t["packages"]
    return None


# ---------- 실행 도우미 ----------
def run_problem(spec, idx: int, code: str, workdir: Path) -> str:
    """도우미 + 앞 문제 정답(조용히) + code + 채점 코드를 실행하고 채점 출력을 돌려준다."""
    ns: dict = {"__name__": "__main__"}
    prev = os.getcwd()
    os.chdir(workdir)
    try:
        quiet = io.StringIO()
        with contextlib.redirect_stdout(quiet), contextlib.redirect_stderr(quiet):
            exec(CHECK_HELPER, ns)
            for p in spec.PROBLEMS[:idx]:
                exec(p["solution"], ns)
        try:
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                exec(code, ns)
        except Exception as e:  # noqa: BLE001
            return f"ERROR {type(e).__name__}: {e}"
        buf = io.StringIO()
        p = spec.PROBLEMS[idx]
        with contextlib.redirect_stdout(buf):
            exec(f"_hints = {p['hints']!r}\n{thunkify(p['check'])}", ns)
        return buf.getvalue()
    finally:
        os.chdir(prev)
        _close_figs()


def _close_figs() -> None:
    plt = sys.modules.get("matplotlib.pyplot")
    if plt is not None:
        plt.close("all")


@contextlib.contextmanager
def data_dir(spec):
    with tempfile.TemporaryDirectory() as tmp:
        d = Path(tmp)
        if hasattr(spec, "generate"):
            (d / "data").mkdir()
            spec.generate(d / "data")
        yield d


def check_wrong() -> int:
    """오답이 모두 떨어지는지: ✅만 나오면 실패."""
    import matplotlib

    matplotlib.use("Agg")
    bad = total = 0
    for _t, spec in all_specs():
        with data_dir(spec) as d:
            for i, p in enumerate(spec.PROBLEMS):
                wrongs = p.get("wrong") or []
                if not wrongs:
                    print(f"⚠ {spec.SLUG} 문제 {i + 1}: 오답 없음")
                    bad += 1
                for w in wrongs:
                    total += 1
                    out = run_problem(spec, i, w, d)
                    failed = out.startswith("ERROR") or "❌" in out
                    if not failed:
                        bad += 1
                        print(f"❌ {spec.SLUG} 문제 {i + 1}: 오답이 통과함\n{out}")
    print(f"오답 {total}개 검사, 통과해 버린 오답·빠진 오답 {bad}개")
    return 1 if bad else 0


# ---------- 기대값 채우기 ----------
def fill(spec_path: Path) -> None:
    """check('라벨', 식, ...) 의 ... 를 정답 실행값으로 바꿔 스펙 파일을 다시 쓴다."""
    import matplotlib

    matplotlib.use("Agg")
    spec = load(spec_path)
    src = spec_path.read_text(encoding="utf-8")
    with data_dir(spec) as d:
        for i, p in enumerate(spec.PROBLEMS):
            ns: dict = {"__name__": "__main__"}
            prev = os.getcwd()
            os.chdir(d)
            try:
                with contextlib.redirect_stdout(io.StringIO()):
                    exec(CHECK_HELPER, ns)
                    for q in spec.PROBLEMS[: i + 1]:
                        exec(q["solution"], ns)
                for line in p["check"].strip().splitlines():
                    call = ast.parse(line).body[0].value
                    if not (isinstance(call.args[2], ast.Constant) and call.args[2].value is Ellipsis):
                        continue
                    val = eval(ast.unparse(call.args[1]), ns)
                    old = line.strip()
                    new = old[: old.rfind("...")] + repr(val) + old[old.rfind("...") + 3 :]
                    if src.count(old) != 1:
                        raise SystemExit(f"채점 줄이 스펙에 한 번만 있어야 합니다: {old}")
                    src = src.replace(old, new)
                    print(f"{spec.SLUG} 문제 {i + 1}: {new}")
            finally:
                os.chdir(prev)
                _close_figs()
    spec_path.write_text(src, encoding="utf-8")


def _second_comma(s: str) -> int:
    """`check(라벨, 식, 기대값)`에서 식 뒤의 쉼표 위치 (괄호·따옴표 밖의 두 번째 쉼표)."""
    depth, quote, commas = 0, "", 0
    for i, ch in enumerate(s):
        if quote:
            if ch == quote and s[i - 1] != "\\":
                quote = ""
        elif ch in "\"'":
            quote = ch
        elif ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth -= 1
        elif ch == "," and depth == 1:
            commas += 1
            if commas == 2:
                return i
    return -1


def unfill(spec_path: Path) -> None:
    """채점 줄의 기대값을 다시 `...`로 되돌린다 (데이터를 바꾼 뒤 --fill 로 다시 채울 때)."""
    out = []
    for line in spec_path.read_text(encoding="utf-8").splitlines(keepends=True):
        s = line.strip()
        tail = ""
        for t in ('""",', '"""'):
            if s.endswith(")" + t):
                s, tail = s[: -len(t)], t
                break
        if s.startswith("check(") and s.endswith(")"):
            k = _second_comma(s)
            if k > 0:
                lead = line[: len(line) - len(line.lstrip())]
                line = lead + s[:k] + ", ...)" + tail + line[len(line.rstrip()) :]
        out.append(line)
    spec_path.write_text("".join(out), encoding="utf-8")


# ---------- Pyodide 검사용 덤프 ----------
def dump(out: Path) -> None:
    lessons = []
    for t, spec in all_specs():
        lessons.append(
            {
                "track": t["id"],
                "slug": spec.SLUG,
                "data": spec_data(spec),
                "problems": [
                    {
                        "solution": p["solution"],
                        "stub": p["stub"],
                        "check": f"_hints = {p['hints']!r}\n{thunkify(p['check'])}",
                        "wrong": p.get("wrong") or [],
                    }
                    for p in spec.PROBLEMS
                ],
            }
        )
    out.write_text(json.dumps({"helper": CHECK_HELPER, "lessons": lessons}, ensure_ascii=False), encoding="utf-8")
    print(f"wrote {out}: {len(lessons)} lessons, {sum(len(le['problems']) for le in lessons)} problems")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--wrong", action="store_true")
    ap.add_argument("--fill", nargs="+", type=Path)
    ap.add_argument("--dump", type=Path)
    ap.add_argument("--unfill", nargs="+", type=Path)
    a = ap.parse_args()
    if a.unfill:
        for p in a.unfill:
            unfill(p)
    if a.fill:
        for p in a.fill:
            fill(p)
    if a.dump:
        dump(a.dump)
    if a.wrong:
        return check_wrong()
    return 0


if __name__ == "__main__":
    sys.exit(main())
