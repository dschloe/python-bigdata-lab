# 자주 나오는 오류

| 증상 | 원인 | 해결 |
|---|---|---|
| `python`이 인식되지 않음 | 설치 때 PATH 체크 누락 | Python을 다시 설치하며 `Add python.exe to PATH` 체크, 새 PowerShell로 재시도 |
| `python`을 치면 Microsoft Store가 열림 | 별칭이 우선 잡힘 | 설정 → 앱 → 앱 실행 별칭에서 `python.exe` 별칭 끄기 |
| `Activate.ps1`을 실행할 수 없음 | PowerShell 실행 정책 | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` 후 재시도 |
| `pip`이 인식되지 않음 | 가상환경 미활성화 | `python -m pip install ...` 형태로 실행 |
| 설치가 `Permission denied` | 관리자 권한 경로에 설치 시도 | 가상환경(.venv)을 켠 상태에서 설치 |
| 한글 경로에서 오류 | 일부 도구가 비ASCII 경로를 못 다룸 | `C:\work\...` 같은 영문 경로 사용 |
| VS Code에서 커널이 안 보임 | 인터프리터 미선택 | `Ctrl+Shift+P` → `Python: Select Interpreter` → `.venv` 선택 |
