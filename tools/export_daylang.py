"""작업형1·3 문제를 daylang(/bigdata/practice)의 practical 형식으로 내보낸다.

사용법:  python tools/export_daylang.py <daylang web 폴더>
  예)  python tools/export_daylang.py C:\\daily-english-10\\web

만드는 것 (모두 daylang 쪽 파일을 덮어쓰지 않고 새 파일로만 쓴다):
- <web>/src/data/bigdata/practical-lab.json   {"items": [...]}  (PracticalItem 형식)
- <web>/public/bigdata/data/lab/*.csv         문제에 쓰이는 데이터

변환 규칙
- daylang 방식(값을 답안 칸에 입력하거나 마지막 줄에 print)에 맞추려고, 정답 코드 끝에 답 변수를 print 한다.
- 숫자 답(int/float)만 변환한다. 불리언·문자열·모형 학습(작업형2)은 건너뛰고 사유를 보고한다.
- 문제마다 단독으로 실행해 print 한 값이 기대값과 같은지 확인한다(앞 문제 변수에 기대는 문제는 제외).
"""
from __future__ import annotations

import ast
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

for _s in (sys.stdout, sys.stderr):
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_exam import format_texts, kind_decimals  # noqa: E402
from build_notebooks import BIGDATA_SPEC_DIR, load  # noqa: E402

LEVEL = {"하": "기본", "중": "표준", "상": "심화"}
IMPORTS = [("pd.", "import pandas as pd"), ("np.", "import numpy as np"), ("stats.", "from scipy import stats")]
TYPE_OF = {"t1": 1, "t3": 3}  # 작업형2(t2)는 csv_metric 형식이라 다음 단계


def ensure_imports(code: str) -> str:
    pre = [imp for tok, imp in IMPORTS if tok in code and imp not in code]
    return ("\n".join(pre) + "\n" if pre else "") + code


def parse_checks(check_src: str):
    """check("라벨", 식, 기대값) 줄들에서 (라벨, 식 소스, 기대값)을 뽑는다. 숫자가 아니면 ValueError."""
    out = []
    for line in check_src.strip().splitlines():
        call = ast.parse(line).body[0].value
        label = ast.literal_eval(call.args[0])
        expr = ast.unparse(call.args[1])
        exp = ast.literal_eval(call.args[2])
        if isinstance(exp, bool) or not isinstance(exp, (int, float)):
            raise ValueError(f"숫자가 아닌 기대값({type(exp).__name__})")
        out.append((label, expr, exp))
    return out


def tolerance(value) -> float:
    if isinstance(value, int):
        return 1e-9
    decimals = len(repr(value).split(".")[1]) if "." in repr(value) else 0
    return 0.5 * 10 ** -decimals


def run_standalone(code: str, data_dir: Path, n: int) -> list[float] | None:
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        shutil.copytree(data_dir, work / "data")
        (work / "main.py").write_text(code, encoding="utf-8")
        r = subprocess.run([sys.executable, "-X", "utf8", "main.py"], cwd=work, capture_output=True, text=True, timeout=60)
        if r.returncode != 0:
            return None
        lines = [ln.strip() for ln in r.stdout.splitlines() if ln.strip()]
        try:
            return [float(x.replace(",", "")) for x in lines[-n:]]
        except ValueError:
            return None


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    web = Path(sys.argv[1])
    if not (web / "src" / "data" / "bigdata").is_dir():
        print(f"daylang web 폴더가 아닙니다: {web}")
        return 2

    items, skipped, counters = [], [], {1: 0, 3: 0}
    needed_files: set[tuple[Path, str]] = set()
    with tempfile.TemporaryDirectory() as tmp:
        for path in sorted(BIGDATA_SPEC_DIR.glob("bd*.py")):
            spec = load(path)
            ptype = TYPE_OF.get(spec.SLUG.split("_")[0])
            if ptype is None:
                skipped.append((spec.SLUG, "*", "작업형2는 다음 단계(csv_metric)"))
                continue
            data_dir = Path(tmp) / spec.SLUG
            data_dir.mkdir()
            spec.generate(data_dir)

            for i, p in enumerate(spec.PROBLEMS, 1):
                tag = (spec.SLUG, i)
                try:
                    checks = parse_checks(p["check"])
                except ValueError as e:
                    skipped.append((*tag, str(e)))
                    continue
                files = sorted(set(re.findall(r"data/([\w\-]+\.csv)", p["solution"])))
                if not files:
                    skipped.append((*tag, "데이터 파일을 찾지 못함"))
                    continue
                prints = "\n".join(f"print({expr})" for _, expr, _ in checks)
                solution = ensure_imports(p["solution"]).rstrip("\n") + "\n\n" + prints + "\n"
                got = run_standalone(solution, data_dir, len(checks))
                want = [v for *_, v in checks]
                if got is None or len(got) != len(want) or any(abs(g - w) > max(tolerance(w), 1e-9) for g, w in zip(got, want)):
                    skipped.append((*tag, "단독 실행 불가(앞 문제 변수에 의존)" if got is None else f"단독 실행 값 불일치 {got} != {want}"))
                    continue

                counters[ptype] += 1
                tol = min(tolerance(v) for v in want)  # 가장 엄격한 자릿수에 맞춘다(제출 형식 위반 방지)
                # 소문항별 제출 형식(정수 / 소수 n자리). daylang 시험 모드가 입력 형식 검사에 쓴다.
                fmt_txt = format_texts(p["prompt"])
                formats = []
                for lab, _expr, exp in checks:
                    kind, dec = kind_decimals(exp, fmt_txt.get(lab.strip()[:1], ""))
                    formats.append({"kind": "int" if kind == "int" else "float", "decimals": dec})
                if len(checks) == 1:
                    check = {"kind": "number", "value": want[0], "tol": tol, "formats": formats}
                else:
                    check = {"kind": "multi", "values": want, "tol": tol, "labels": [c[0] for c in checks], "formats": formats}
                starter = (
                    ensure_imports(p["stub"]).rstrip("\n")
                    + "\n\n# 구한 값을 답안 칸에 입력하거나, 마지막 줄들에 하나씩 print 하세요.\n"
                    + "\n".join(f"# print({expr})" for _, expr, _ in checks)
                    + "\n"
                )
                for f in files:
                    needed_files.add((data_dir, f))
                items.append(
                    {
                        "id": f"P{ptype}-L{counters[ptype]:02d}",
                        "type": ptype,
                        "title": p["title"],
                        "prompt": p["prompt"]
                        + f"\n\n> 구한 값 {len(checks)}개를 소문항 순서대로 **답안 칸에 입력**하거나, 마지막 {len(checks)}줄에 하나씩 print 하세요.",
                        "datasets": [{"path": f"data/{f}", "url": f"/bigdata/data/lab/{f}"} for f in files],
                        "starter": starter,
                        "check": check,
                        "solution": solution,
                        "explanation": p.get("explain", ""),
                        "difficulty": LEVEL[p["level"]],
                    }
                )

        out_data = web / "public" / "bigdata" / "data" / "lab"
        out_data.mkdir(parents=True, exist_ok=True)
        for data_dir, f in sorted(needed_files, key=lambda x: x[1]):
            shutil.copyfile(data_dir / f, out_data / f)

    out_json = web / "src" / "data" / "bigdata" / "practical-lab.json"
    out_json.write_text(json.dumps({"items": items}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"변환 {len(items)}개 (작업형1 {counters[1]}, 작업형3 {counters[3]}), 데이터 {len({f for _, f in needed_files})}개")
    for s in skipped:
        print("  건너뜀:", *s)
    print("쓴 파일:", out_json, "/", out_data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
