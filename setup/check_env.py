"""개발환경 자가진단. 실행:  python setup/check_env.py"""
import importlib
import platform
import sys

for _s in (sys.stdout, sys.stderr):  # 한국어 Windows 콘솔(cp949)에서도 이모지가 출력되도록
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")

MIN_PY = (3, 10)
PACKAGES = ["jupyterlab", "numpy", "pandas", "matplotlib"]


def main() -> int:
    ok = True
    print(f"Python  : {sys.version.split()[0]} ({platform.system()})")
    if sys.version_info < MIN_PY:
        print(f"❌ Python {MIN_PY[0]}.{MIN_PY[1]} 이상이 필요합니다.")
        ok = False
    else:
        print("✅ Python 버전 OK")

    in_venv = sys.prefix != getattr(sys, "base_prefix", sys.prefix)
    print("✅ 가상환경 사용 중" if in_venv else "⚠️ 가상환경이 켜져 있지 않습니다 (권장)")

    for name in PACKAGES:
        try:
            mod = importlib.import_module(name)
            print(f"✅ {name} {getattr(mod, '__version__', '')}".rstrip())
        except ImportError:
            print(f"❌ {name} 설치 필요:  pip install {name}")
            ok = False

    print("\n🎉 준비 완료!" if ok else "\n위 ❌ 항목을 해결한 뒤 다시 실행하세요. (setup/faq.md 참고)")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
