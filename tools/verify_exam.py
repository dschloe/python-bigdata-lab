"""docs/exam.json 의 모든 시험 문항을 검증한다 (빌드 직후 실행).

- 작업형1·3: 정답 코드를 단독 실행해 각 소문항 값(expr)이 기대값과 같고, 제출 형식 검사를 통과하는지 확인
- 작업형2: 정답 코드로 result.csv를 만들어 채점기에서 만점이 나오는지, 파일명·칼럼 위반 감점이 공식 예시와 같은지 확인
- 모의고사 구성(작업형1 3 + 작업형2 1 + 작업형3 2, 합계 100점) 확인
사용법:  python tools/verify_exam.py
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

for _s in (sys.stdout, sys.stderr):
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import exam_grader  # noqa: E402


def fmt_ok(sq, val) -> bool:
    if sq["kind"] == "int":
        return isinstance(val, int) and not isinstance(val, bool)
    if sq["kind"] == "float":
        s = f"{val:.{sq['decimals']}f}"
        return abs(float(s) - val) < 1e-9
    return True


def run(it, data, code, extra="") -> subprocess.CompletedProcess:
    with tempfile.TemporaryDirectory() as t:
        work = Path(t)
        (work / "data").mkdir()
        for f in it["files"]:
            (work / "data" / f).write_text(data[it["dataset"]][f], encoding="utf-8", newline="")
        (work / "m.py").write_text(code + extra, encoding="utf-8")
        r = subprocess.run([sys.executable, "-X", "utf8", "m.py"], cwd=work, capture_output=True, text=True, timeout=180)
        r.files = {p.name: p.read_text(encoding="utf-8") for p in work.glob("*.csv")}  # type: ignore[attr-defined]
        return r


def main() -> int:
    d = json.loads((ROOT / "docs" / "exam.json").read_text(encoding="utf-8"))
    bad = 0
    for id_, it in d["items"].items():
        if it["type"] in (1, 3):
            extra = "\n\ndef _p(v):\n    print('=>', repr(v.item() if hasattr(v, 'item') else v))\n" + "\n".join(f"_p({q['expr']})" for q in it["subqs"]) + "\n"
            r = run(it, d["datasets"], it["solution"], extra)
            vals = [eval(l.split("=>", 1)[1].strip()) for l in r.stdout.splitlines() if l.startswith("=>")]
            ok = r.returncode == 0 and len(vals) == len(it["subqs"])
            for q, v in zip(it["subqs"], vals):
                ok = ok and (abs(v - q["expected"]) < 1e-9 if isinstance(v, (int, float)) and not isinstance(v, bool) else v == q["expected"]) and fmt_ok(q, v)
            print(("OK  " if ok else "FAIL"), id_, [q["expected"] for q in it["subqs"]])
            bad += not ok
        else:
            t2 = it["t2"]
            r = run(it, d["datasets"], it["solution"])
            spec = {"column": t2["column"], "metric": t2["metric"], "higher_better": t2["higher_better"]}
            g = exam_grader.grade_t2(r.files.get(t2["filename"]), {}, t2["answer"], spec, t2["tiers"], t2["nrows"]) if r.returncode == 0 else {"score": -1}
            # 감점 시나리오: index 칼럼(-3), 칼럼명 pred 아님(-3), 파일명 다름(-3), 행 수 불일치(0점)
            csv = r.files.get(t2["filename"], "")
            lines = csv.strip().splitlines()
            idx = "\n".join([",pred"] + [f"{i},{l}" for i, l in enumerate(lines[1:])])
            g_idx = exam_grader.grade_t2(idx, {}, t2["answer"], spec, t2["tiers"], t2["nrows"])
            g_name = exam_grader.grade_t2(csv.replace("pred", "predict", 1), {}, t2["answer"], spec, t2["tiers"], t2["nrows"])
            g_file = exam_grader.grade_t2(None, {"answer.csv": csv}, t2["answer"], spec, t2["tiers"], t2["nrows"])
            g_rows = exam_grader.grade_t2("\n".join(lines[:-3]), {}, t2["answer"], spec, t2["tiers"], t2["nrows"])
            ok = (g["score"] == t2["tiers"][0][1] and g_idx["score"] == g["score"] - 3 and g_name["score"] == g["score"] - 3
                  and g_file["score"] == g["score"] - 3 and g_rows["score"] == 0)
            print(("OK  " if ok else "FAIL"), id_, f"만점 {g['score']}, 지표 {g.get('metric')}, 감점 {g_idx['score']}/{g_name['score']}/{g_file['score']}, 행불일치 {g_rows['score']}")
            bad += not ok
    for e in d["exams"]:
        pts = sum(d["items"][i]["points"] for i in e["items"])
        types = [d["items"][i]["type"] for i in e["items"]]
        ok = pts == 100 and types == [1, 1, 1, 2, 3, 3] and len({d["items"][i]["set"] for i in e["items"][:3]}) == 3
        print(("OK  " if ok else "FAIL"), e["title"], pts, "점", types)
        bad += not ok
    print("검증 실패" if bad else "모두 통과", bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
