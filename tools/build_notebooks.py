"""문제 스펙(exercises_spec/*.py)에서 학생용/정답 노트북을 생성한다.

사용법:  python tools/build_notebooks.py
- exercises/NN_주제/student.ipynb    (학생용: 풀이 칸이 비어 있음)
- solutions/NN_주제/solution.ipynb   (정답 포함)
"""
from __future__ import annotations

import ast
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC_DIR = ROOT / "tools" / "exercises_spec"
BIGDATA_SPEC_DIR = ROOT / "tools" / "bigdata_spec"
NUMPY_SPEC_DIR = ROOT / "tools" / "numpy_spec"
PANDAS_SPEC_DIR = ROOT / "tools" / "pandas_spec"
TEXTMINING_SPEC_DIR = ROOT / "tools" / "textmining_spec"
# 데이터 분석 트랙 (daylang 데이터 분석 탭): (트랙 id, 스펙 폴더, 파일 접두어). 노트북은 <트랙 id>/exercises|solutions/<slug>/
DATA_TRACKS = [
    ("viz", ROOT / "tools" / "viz_spec", "vz"),
    ("stats", ROOT / "tools" / "stats_spec", "st"),
    ("regression", ROOT / "tools" / "regression_spec", "rg"),
]

# 공개 repo 주소 (Colab에서 data/ 폴더를 자동으로 내려받을 때 사용). repo를 만든 뒤 맞게 수정하세요.
GITHUB_REPO = "dschloe/python-bigdata-lab"
BRANCH = "main"

CHECK_HELPER = '''# ✅ 채점 도우미 (수정하지 마세요)
_hints = []
_tries = {}


def _show_hint(label):
    n = _tries[label] = _tries.get(label, 0) + 1
    if _hints:
        i = min(n, len(_hints)) - 1
        print(f"   💡 힌트 {i + 1}: {_hints[i]}")


def check(label, get, expected):
    # get: 내 답을 돌려주는 함수(lambda). 아직 안 풀어서 변수가 없어도 오류 없이 안내합니다.
    try:
        got = get()
    except NameError:
        got = None
    except Exception as e:
        # None을 그대로 두면 None.shape, None + 1 같은 오류가 납니다. 이것은 '아직 안 씀'으로 안내합니다.
        if "'NoneType'" not in str(e):
            print(f"❌ {label}: 실행 중 오류({type(e).__name__}) → 코드를 다시 확인해 보세요.")
            return _show_hint(label)
        got = None
    if got == expected:
        print(f"✅ {label}: 정답")
        return
    if got is None:
        print(f"❌ {label}: 아직 작성하지 않았어요. (____ 빈칸이나 None을 채우세요)")
    else:
        print(f"❌ {label}: 내 결과 {got!r} → 다시 확인해 보세요.")
    _show_hint(label)
'''


def md(text: str) -> dict:
    return {"cell_type": "markdown", "metadata": {}, "source": text.strip("\n").splitlines(True)}


def code(text: str) -> dict:
    return {
        "cell_type": "code",
        "metadata": {},
        "execution_count": None,
        "outputs": [],
        "source": text.strip("\n").splitlines(True),
    }


def notebook(cells: list[dict]) -> dict:
    return {
        "cells": cells,
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }


def thunkify(check_src: str) -> str:
    """`check("라벨", 값, 기대값)` 의 두 번째 인자를 `lambda: 값` 으로 바꾼다."""
    out = []
    for line in check_src.strip().splitlines():
        call = ast.parse(line).body[0].value
        call.args[1] = ast.Lambda(
            args=ast.arguments(posonlyargs=[], args=[], kwonlyargs=[], kw_defaults=[], defaults=[]),
            body=call.args[1],
        )
        out.append(ast.unparse(ast.fix_missing_locations(call)))
    return "\n".join(out)


def data_setup_cell(slug: str, files: list[str], folder: str = "bigdata") -> str:
    """Colab 등에서 data/ 가 없을 때 GitHub에서 내려받는 셀."""
    base = f"https://raw.githubusercontent.com/{GITHUB_REPO}/{BRANCH}/{folder}/exercises/{slug}/data/"
    return (
        "# 📦 데이터 준비 (data 폴더가 없으면 내려받습니다)\n"
        "import os\n"
        "import urllib.request\n\n"
        f"_BASE = {base!r}\n"
        f"_FILES = {files!r}\n"
        'os.makedirs("data", exist_ok=True)\n'
        "for _f in _FILES:\n"
        '    if not os.path.exists(f"data/{_f}"):\n'
        '        urllib.request.urlretrieve(_BASE + _f, f"data/{_f}")\n'
        'print("데이터 준비 완료:", _FILES)\n'
    )


def build(spec, solved: bool, data_files: list[str] | None = None, folder: str = "bigdata") -> dict:
    kind = "정답·해설" if solved else "문제"
    cells = [
        md(f"# {spec.TITLE} — {kind}\n\n{spec.INTRO}"),
        code(CHECK_HELPER),
    ]
    if data_files:
        cells.append(code(data_setup_cell(spec.SLUG, data_files, folder)))
    for i, p in enumerate(spec.PROBLEMS, 1):
        assert len(p["hints"]) == 2, f"{spec.SLUG} 문제 {i}: 힌트는 2단계여야 합니다"
        if p.get("concept"):
            cells.append(md(p["concept"]))
        cells.append(md(f"## 문제 {i}. {p['title']}  `{p['level']}`\n\n**Instructions**\n\n{p['prompt']}"))
        cells.append(code(p["solution"] if solved else p["stub"]))
        cells.append(code(f"_hints = {p['hints']!r}\n{thunkify(p['check'])}"))
        if solved and p.get("explain"):
            cells.append(md(f"**해설**  \n{p['explain']}"))
    return notebook(cells)


def load(path: Path):
    mod_spec = importlib.util.spec_from_file_location(path.stem, path)
    mod = importlib.util.module_from_spec(mod_spec)
    mod_spec.loader.exec_module(mod)
    return mod


def main() -> int:
    for path in sorted(SPEC_DIR.glob("ex*.py")):
        spec = load(path)
        for solved, folder, name in ((False, "exercises", "student"), (True, "solutions", "solution")):
            out = ROOT / folder / spec.SLUG / f"{name}.ipynb"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(json.dumps(build(spec, solved), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            print("wrote", out.relative_to(ROOT))

    # numpy 트랙: 데이터 파일 없이 numpy/exercises|solutions/<slug>/ 에 노트북만 만든다.
    for path in sorted(NUMPY_SPEC_DIR.glob("np*.py")):
        spec = load(path)
        for solved, folder, name in ((False, "exercises", "student"), (True, "solutions", "solution")):
            out = ROOT / "numpy" / folder / spec.SLUG / f"{name}.ipynb"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(json.dumps(build(spec, solved), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            print("wrote", out.relative_to(ROOT))

    # 텍스트 마이닝 트랙: 표준 라이브러리만 쓰고 데이터는 코드 안에 있어 textmining/<folder>/<slug>/ 에 노트북만 만든다.
    for path in sorted(TEXTMINING_SPEC_DIR.glob("tm*.py")):
        spec = load(path)
        for solved, folder, name in ((False, "exercises", "student"), (True, "solutions", "solution")):
            out = ROOT / "textmining" / folder / spec.SLUG / f"{name}.ipynb"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(json.dumps(build(spec, solved), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            print("wrote", out.relative_to(ROOT))

    # pandas 트랙: 빅분기와 같이 합성 데이터(csv)를 pandas/<folder>/<slug>/data/ 에 둔다.
    for path in sorted(PANDAS_SPEC_DIR.glob("pd*.py")):
        spec = load(path)
        for solved, folder, name in ((False, "exercises", "student"), (True, "solutions", "solution")):
            base = ROOT / "pandas" / folder / spec.SLUG
            data_dir = base / "data"
            data_dir.mkdir(parents=True, exist_ok=True)
            spec.generate(data_dir)
            files = sorted(p.name for p in data_dir.glob("*.csv"))
            out = base / f"{name}.ipynb"
            out.write_text(json.dumps(build(spec, solved, files), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            print("wrote", out.relative_to(ROOT))

    # 데이터 분석 트랙(시각화·통계·회귀): pandas 트랙과 같이 data/ 에 합성 데이터(csv)를 둔다 (없으면 생략).
    for track, spec_dir, prefix in DATA_TRACKS:
        for path in sorted(spec_dir.glob(f"{prefix}*.py")):
            spec = load(path)
            for solved, folder, name in ((False, "exercises", "student"), (True, "solutions", "solution")):
                base = ROOT / track / folder / spec.SLUG
                base.mkdir(parents=True, exist_ok=True)
                files = []
                if hasattr(spec, "generate"):
                    data_dir = base / "data"
                    data_dir.mkdir(exist_ok=True)
                    spec.generate(data_dir)
                    files = sorted(p.name for p in data_dir.glob("*.csv"))
                out = base / f"{name}.ipynb"
                out.write_text(json.dumps(build(spec, solved, files, track), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
                print("wrote", out.relative_to(ROOT))

    # 빅분기 트랙: 스펙에 generate(outdir) 가 있으면 합성 데이터(csv)를 생성해 각 폴더의 data/ 에 둔다.
    for path in sorted(BIGDATA_SPEC_DIR.glob("bd*.py")):
        spec = load(path)
        for solved, folder, name in ((False, "exercises", "student"), (True, "solutions", "solution")):
            base = ROOT / "bigdata" / folder / spec.SLUG
            data_dir = base / "data"
            data_dir.mkdir(parents=True, exist_ok=True)
            spec.generate(data_dir)
            files = sorted(p.name for p in data_dir.glob("*.csv"))
            out = base / f"{name}.ipynb"
            out.write_text(json.dumps(build(spec, solved, files), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            print("wrote", out.relative_to(ROOT))

    # 인공지능 트랙(분류·회귀 예측·군집·이미지): tools/ai_tracks.py 가 ai/ 아래에 만든다.
    import ai_tracks

    ai_tracks.build_notebooks()
    return 0


if __name__ == "__main__":
    sys.exit(main())
