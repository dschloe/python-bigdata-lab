# Windows 개발환경 설정 (약 30~40분)

> 설치 없이 바로 풀고 싶다면 각 회차의 **Colab** 링크를 쓰세요. 로컬 환경은 이후 과정을 위한 준비입니다.

## 1. Python 설치
1. <https://www.python.org/downloads/> 에서 Python 3.12 이상을 내려받습니다.
2. 설치 첫 화면에서 **`Add python.exe to PATH`를 반드시 체크**한 뒤 Install Now를 누릅니다.
3. 새 PowerShell을 열어 확인합니다.
   ```powershell
   python --version
   ```

## 2. VS Code 설치
1. <https://code.visualstudio.com/> 설치
2. 확장 설치: **Python**, **Jupyter**

## 3. 작업 폴더와 가상환경
한글·공백이 없는 경로(예: `C:\work\python-basics`)를 권장합니다.

```powershell
mkdir C:\work\python-basics
cd C:\work\python-basics
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

프롬프트 앞에 `(.venv)`가 보이면 성공입니다.

> `Activate.ps1`이 보안 오류로 막히면 한 번만 실행하세요.
> ```powershell
> Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
> ```

## 4. 패키지 설치와 JupyterLab
```powershell
pip install jupyterlab numpy pandas matplotlib
jupyter lab
```

## 5. 자가진단
이 저장소를 내려받은 뒤(또는 `setup/check_env.py`만 저장해서) 실행합니다.

```powershell
python setup/check_env.py
```

모든 항목에 ✅가 나오면 준비 끝입니다. 막히면 [faq.md](faq.md)를 보세요.
