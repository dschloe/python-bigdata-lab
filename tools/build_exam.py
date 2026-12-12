"""시험 모드 데이터(docs/exam.json)를 만든다.

사용법:  python tools/build_exam.py
- 작업형1: 기존 `tools/bigdata_spec/bd*.py` 의 문항 중 **단독으로 실행되고 답이 값(숫자·참거짓·문자)인 것**을 시험 문항으로 바꾼다
  (정답 코드를 실제로 실행해 기대값과 같은지 확인하고, 다르거나 앞 문제 변수에 기대면 제외).
- 작업형2·3: `tools/exam_spec/x2_items.py`, `x3_items.py` 의 창작 문항. 기대값은 정답 코드를 실행해서 얻는다.
- 모의고사 한 회 = 작업형1 3(각 10점) + 작업형2 1(40점) + 작업형3 2(각 15점) = 100점, 180분, 60점 이상 합격.
  회차는 고정 시드로 뽑는다(서로 다른 세트에서 작업형1 3문항, 작업형3 2문항, 회차마다 작업형2 번갈아).
"""
from __future__ import annotations

import ast
import json
import random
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
from build_notebooks import BIGDATA_SPEC_DIR, ROOT, load  # noqa: E402

DOCS = ROOT / "docs"
EXAM_SPEC_DIR = ROOT / "tools" / "exam_spec"
CIRCLED = "①②③④⑤⑥⑦⑧"
NUM_WORDS = {"첫째": 1, "둘째": 2, "셋째": 3, "넷째": 4, "다섯째": 5}
N_EXAMS = 3
EXAM_MINUTES = 180
PASS_SCORE = 60
POINTS = {1: 10, 2: 40, 3: 15}
IMPORTS = [("pd.", "import pandas as pd"), ("np.", "import numpy as np"), ("stats.", "from scipy import stats")]

# 작업형2 구간 점수(5점 단위, 40점 만점). 기준값은 정답 코드 결과에서 여유를 두고 정한다.
T2_TIERS = {
    "X2-loan": [[0.68, 40], [0.65, 35], [0.62, 30], [0.59, 25], [0.56, 20], [0.53, 15], [0.50, 10], [0.45, 5]],
    "X2-car": [[92, 40], [98, 35], [106, 30], [116, 25], [130, 20], [150, 15], [175, 10], [210, 5]],
}


def ensure_imports(code: str) -> str:
    pre = [imp for tok, imp in IMPORTS if tok in code and imp not in code]
    return ("\n".join(pre) + "\n" if pre else "") + code


def run_py(code: str, data_dir: Path, timeout: int = 120) -> subprocess.CompletedProcess:
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        shutil.copytree(data_dir, work / "data")
        (work / "main.py").write_text(code, encoding="utf-8")
        r = subprocess.run([sys.executable, "-X", "utf8", "main.py"], cwd=work, capture_output=True, text=True, timeout=timeout)
        r.workdir_files = {p.name: p.read_text(encoding="utf-8") for p in work.glob("*.csv")}  # type: ignore[attr-defined]
        return r


def kind_decimals(expected, fmt_text: str):
    """제출 형식 문구와 기대값으로 (종류, 소수 자리)를 정한다."""
    if isinstance(expected, bool):
        return "bool", 0
    if isinstance(expected, str):
        return "str", 0
    m = re.search(r"소[수숫]점?\s*(첫째|둘째|셋째|넷째|다섯째)", fmt_text)
    if m:
        return "float", NUM_WORDS[m.group(1)]
    if "정수" in fmt_text or isinstance(expected, int):
        return "int", 0
    s = repr(expected)
    return "float", len(s.split(".")[1]) if "." in s else 0


def format_texts(prompt: str) -> dict[str, str]:
    """소문항 기호(①…)별 【제출 형식】 문구를 뽑는다."""
    out = {}
    for ch in CIRCLED:
        m = re.search(ch + r"[^\n]*?(?:\n[^\n①②③④⑤⑥⑦⑧]*)?【제출 형식】\*{0,2}\s*([^\n]+)", prompt)
        if m:
            out[ch] = m.group(1).strip()
    return out


def clean_prompt(prompt: str) -> str:
    p = re.sub(r"\s*\(빈칸 ?\d+개\)", "", prompt)
    p = p.replace("(상 난이도는 직접 작성)", "")
    return p.strip()


def convert_t1_problem(spec, idx: int, p: dict, data_dir: Path):
    """기존 스펙 문항 하나를 시험 문항으로. 못 쓰면 (None, 사유)."""
    prompt = p["prompt"]
    if re.search(r"앞(?:에서| 문제)|이어서|이전 문제", prompt):
        return None, "앞 문제에 이어짐"
    try:
        calls = [ast.parse(l).body[0].value for l in p["check"].strip().splitlines()]
        checks = [(ast.literal_eval(c.args[0]), ast.unparse(c.args[1]), ast.literal_eval(c.args[2])) for c in calls]
    except Exception as e:  # noqa: BLE001
        return None, f"check 해석 실패 {type(e).__name__}"
    if any(isinstance(e, (list, tuple, dict, type(None))) for *_, e in checks):
        return None, "값이 아닌 정답(리스트 등)"
    files = sorted(set(re.findall(r"data/([\w\-]+\.csv)", p["solution"])))
    if not files:
        return None, "데이터 파일 없음"
    prints = "def _p(v):\n    print('=>', repr(v.item() if hasattr(v, 'item') else v))\n" + "\n".join(f"_p({expr})" for _, expr, _ in checks)
    code = ensure_imports(p["solution"]).rstrip("\n") + "\n\n" + prints + "\n"
    r = run_py(code, data_dir)
    if r.returncode != 0:
        return None, "단독 실행 불가(앞 문제 변수에 의존)"
    got = [ln.split("=>", 1)[1].strip() for ln in r.stdout.splitlines() if "=>" in ln]
    fmts = format_texts(prompt)
    subqs = []
    for i, (label, expr, exp) in enumerate(checks):
        try:
            val = ast.literal_eval(got[i])
        except Exception:  # noqa: BLE001
            return None, "값 해석 실패"
        ok = (abs(val - exp) < 1e-9) if isinstance(exp, (int, float)) and not isinstance(exp, bool) else val == exp
        if not ok:
            return None, f"단독 실행 값 불일치 {val!r} != {exp!r}"
        circled = label.strip()[:1]
        fmt = fmts.get(circled, "")
        kind, dec = kind_decimals(exp, fmt)
        if not fmt:
            fmt = {"int": "정수(integer)", "bool": "True 또는 False", "str": "문자열(글자 그대로)"}.get(kind, f"소수 {dec}자리까지")
        subqs.append({"label": re.sub(r"^[①-⑧]\s*", circled + " ", label), "kind": kind, "decimals": dec, "format": fmt, "expected": exp, "expr": expr})
    if len(files) == 1:
        starter = f'import pandas as pd\n\ndf = pd.read_csv("data/{files[0]}")\n\n# 사용자 코딩\n'
    else:
        starter = "import pandas as pd\n\n" + "".join(f'df{i + 1} = pd.read_csv("data/{f}")\n' for i, f in enumerate(files)) + "\n# 사용자 코딩\n"
    return {
        "id": f"X1-{spec.SLUG}-{idx}", "type": 1, "set": spec.SLUG, "title": re.sub(r"^모의 ?\d문항: ?", "", p["title"]),
        "points": POINTS[1], "statement": clean_prompt(prompt), "files": files, "starter": starter,
        "solution": ensure_imports(p["solution"]), "explain": p.get("explain", ""), "subqs": subqs,
    }, ""


def convert_authored(it: dict, tmp: Path):
    """창작 작업형3 문항: 정답 코드를 실행해 ans1.. 값을 기대값으로."""
    data_dir = tmp / it["id"]
    data_dir.mkdir()
    it["gen"](data_dir)
    n = len(it["subqs"])
    code = it["solution"].rstrip("\n") + "\n\n" + "def _p(v):\n    print('=>', repr(v.item() if hasattr(v, 'item') else v))\n" + "\n".join(f"_p(ans{i + 1})" for i in range(n)) + "\n"
    r = run_py(code, data_dir)
    if r.returncode != 0:
        raise RuntimeError(f"{it['id']} 정답 코드 실패:\n{r.stderr}")
    vals = [ast.literal_eval(ln.split("=>", 1)[1].strip()) for ln in r.stdout.splitlines() if ln.startswith("=>")]
    subqs = []
    for i, ((label, kind, dec, fmt), v) in enumerate(zip(it["subqs"], vals), 1):
        if kind == "float":
            v = round(float(v), dec)
        subqs.append({"label": label, "kind": kind, "decimals": dec, "format": fmt, "expected": v, "expr": f"ans{i}"})
    return {
        "id": it["id"], "type": 3, "set": it["id"], "title": it["title"], "points": POINTS[3], "statement": it["statement"],
        "files": it["files"], "starter": it["starter"], "solution": it["solution"], "explain": it["explain"], "subqs": subqs,
    }, data_dir


def convert_t2(it: dict, tmp: Path):
    data_dir = tmp / it["id"]
    data_dir.mkdir()
    y = [float(v) for v in it["gen"](data_dir)]
    return {
        "id": it["id"], "type": 2, "set": it["id"], "title": it["title"], "points": POINTS[2], "statement": it["statement"],
        "files": it["files"], "starter": it["starter"], "solution": it["solution"], "explain": it["explain"],
        "t2": {**it["spec"], "tiers": T2_TIERS[it["id"]], "answer": y, "nrows": len(y)},
    }, data_dir


def read_csvs(d: Path) -> dict[str, str]:
    return {p.name: p.read_text(encoding="utf-8") for p in sorted(d.glob("*.csv"))}


def main() -> int:
    sys.path.insert(0, str(EXAM_SPEC_DIR))
    import x2_items, x3_items  # noqa: E402

    items: dict[str, dict] = {}
    datasets: dict[str, dict[str, str]] = {}
    skipped = []
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        for path in sorted(BIGDATA_SPEC_DIR.glob("bd*.py")):
            spec = load(path)
            if spec.SLUG.split("_")[0] != "t1":
                continue
            data_dir = tmp / spec.SLUG
            data_dir.mkdir()
            spec.generate(data_dir)
            for i, p in enumerate(spec.PROBLEMS, 1):
                item, why = convert_t1_problem(spec, i, p, data_dir)
                if item is None:
                    skipped.append((spec.SLUG, i, why))
                    continue
                items[item["id"]] = item
                datasets[spec.SLUG] = read_csvs(data_dir)
                item["dataset"] = spec.SLUG
        for it in x3_items.ITEMS:
            item, d = convert_authored(it, tmp)
            items[item["id"]] = item
            datasets[item["id"]] = read_csvs(d)
            item["dataset"] = item["id"]
        for it in x2_items.ITEMS:
            item, d = convert_t2(it, tmp)
            items[item["id"]] = item
            datasets[item["id"]] = read_csvs(d)
            item["dataset"] = item["id"]

    # 작업형1 문항: 세트마다 필요한 파일만
    for it in items.values():
        ds = datasets[it["dataset"]]
        it["data_files"] = list(it["files"])
    pool = {k: sorted(i for i, v in items.items() if v["type"] == k) for k in (1, 2, 3)}
    exams = []
    order = pool[1][:]
    random.Random(2026).shuffle(order)
    order.sort(key=lambda i: len(items[i]["subqs"]) < 2)  # 소문항 2개 이상인 문항을 먼저(시험처럼)
    taken: set[str] = set()
    for n in range(1, N_EXAMS + 1):
        t1_ids, used_sets = [], set()
        for i in order:
            if i in taken or items[i]["set"] in used_sets:
                continue
            used_sets.add(items[i]["set"])
            taken.add(i)
            t1_ids.append(i)
            if len(t1_ids) == 3:
                break
        t3_ids = pool[3][(n - 1) * 2: (n - 1) * 2 + 2]
        t2_id = pool[2][(n - 1) % len(pool[2])]
        exams.append({"id": n, "title": f"실기 모의고사 {n}회", "items": t1_ids + [t2_id] + t3_ids})
        assert len(exams[-1]["items"]) == 6, exams[-1]

    import exam_grader  # noqa: E402

    out = {
        "meta": {"minutes": EXAM_MINUTES, "pass": PASS_SCORE, "points": POINTS},
        "grader": Path(exam_grader.__file__).read_text(encoding="utf-8"),
        "datasets": datasets, "items": items, "pool": pool, "exams": exams,
    }
    DOCS.mkdir(exist_ok=True)
    f = DOCS / "exam.json"
    f.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"wrote {f.relative_to(ROOT)}: 작업형1 {len(pool[1])}문항, 작업형2 {len(pool[2])}, 작업형3 {len(pool[3])}, 모의고사 {len(exams)}회, {f.stat().st_size // 1024} KB")
    for e in exams:
        print("  ", e["title"], e["items"])
    for s in skipped:
        print("  제외:", *s)
    return 0


if __name__ == "__main__":
    sys.exit(main())
