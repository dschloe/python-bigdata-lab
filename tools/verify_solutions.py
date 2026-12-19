"""solutions/*/solution.ipynb 의 코드 셀을 실행해 모든 채점이 ✅인지 검증한다."""
import contextlib
import io
import json
import os
import sys
from pathlib import Path

for _s in (sys.stdout, sys.stderr):
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parent.parent


def run(nb_path: Path) -> bool:
    nb = json.loads(nb_path.read_text(encoding="utf-8"))
    ns: dict = {}
    buf = io.StringIO()
    prev = os.getcwd()
    os.chdir(nb_path.parent)  # 빅분기 노트북은 같은 폴더의 data/ 를 상대경로로 읽는다
    try:
        with contextlib.redirect_stdout(buf):
            for cell in nb["cells"]:
                if cell["cell_type"] == "code":
                    exec("".join(cell["source"]), ns)
                    _plt = sys.modules.get("matplotlib.pyplot")
                    if _plt is not None and len(_plt.get_fignums()) > 20:
                        _plt.close("all")
    finally:
        os.chdir(prev)
    out = buf.getvalue()
    good = out.count("✅")
    bad = out.count("❌")
    print(f"{nb_path.relative_to(ROOT)}: ✅ {good} / ❌ {bad}")
    return bad == 0 and good > 0


def main() -> int:
    paths = sorted((ROOT / "solutions").glob("*/solution.ipynb")) + sorted(
        (ROOT / "numpy" / "solutions").glob("*/solution.ipynb")
    ) + sorted((ROOT / "pandas" / "solutions").glob("*/solution.ipynb")) + sorted(
        (ROOT / "textmining" / "solutions").glob("*/solution.ipynb")
    ) + sorted(
        (ROOT / "bigdata" / "solutions").glob("*/solution.ipynb")
    )
    for track in ("viz", "stats", "regression"):
        paths += sorted((ROOT / track / "solutions").glob("*/solution.ipynb"))
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import ai_tracks  # 인공지능 트랙 (ai/solutions)

    paths += ai_tracks.solution_paths()
    if len(sys.argv) > 1:  # 일부만: python tools/verify_solutions.py viz
        paths = [p for p in paths if any(a in str(p) for a in sys.argv[1:])]
    if not paths:
        print("검증할 정답 노트북이 없습니다.")
        return 1
    return 0 if all([run(p) for p in paths]) else 1


if __name__ == "__main__":
    sys.exit(main())
