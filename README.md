# Python·빅분기 Lab

🌐 **바로 풀어보기: https://dschloe.github.io/python-bigdata-lab/**

파이썬 기초와 **빅데이터 분석기사 실기**를 연습하는 무료 창작 문제 모음입니다.
설치 없이 **브라우저에서 바로 코딩**하는 웹사이트와, 로컬/Colab에서 푸는 Jupyter 노트북을 함께 제공합니다.

> 모든 문제와 데이터는 직접 만든 창작물입니다. 실제 시험 문제나 복원 문제는 포함하지 않으며, 출제 범위와 유형을 분석해 새로 설계했습니다.
> 시험 형식과 범위는 바뀔 수 있으니 주관기관의 최신 공지를 확인하세요.

## 푸는 방법
| 방법 | 설명 |
|---|---|
| 🌐 **웹사이트** (추천) | `docs/` 가 GitHub Pages로 배포됩니다. 개념 → 빈칸 채우기 → 제출·채점 → 힌트. 코드는 브라우저(Pyodide)에서만 실행됩니다. |
| 📓 노트북 | `exercises/`, `bigdata/exercises/` 의 `student.ipynb` 를 Colab이나 VS Code에서 열어 풉니다. |
| 💻 로컬 환경 | [setup/windows.md](setup/windows.md) 를 따라 설치한 뒤 `python setup/check_env.py` 로 확인합니다. |

## 구성
| 폴더 | 내용 |
|---|---|
| `docs/` | 웹사이트(정적 파일 + 생성된 `content.json`) |
| `setup/` | Windows 환경설정 가이드, 자주 나오는 오류, 자가진단 |
| `exercises/`, `solutions/` | 파이썬 기초 8회차 문제·정답 노트북 |
| `bigdata/exercises/`, `bigdata/solutions/` | 빅분기 작업형1·2·3 문제·정답 노트북과 `data/` |
| `bigdata/docs/` | 빅분기 문제 설계 메모 |
| `tools/` | 스펙(`exercises_spec/`, `bigdata_spec/`)과 노트북·사이트 생성 스크립트 |

## 문제 스타일 (DataCamp 방식)
1. 개념 설명과 예제를 읽습니다.
2. **Instructions** 목록을 따라 `____` 빈칸(상 난이도는 직접 작성)을 채웁니다.
3. 제출하면 값이 정답과 일치하는지 채점합니다.
4. 틀리면 💡 힌트가 나오고, 계속 틀리면 힌트가 더 구체적이 됩니다.

## 파이썬 기초
| 회차 | 주제 |
|---|---|
| 01 | 변수·자료형·입출력 |
| 02 | 문자열·f-string |
| 03 | 리스트·튜플·딕셔너리·집합 |
| 04 | 조건문·반복문 |
| 05 | 함수·람다 |
| 06 | 파일 입출력·예외 처리 |
| 07 | 모듈·클래스 기초 |
| 08 | 종합 미니과제 |

## 빅분기 실기
| 유형 | 내용 |
|---|---|
| 작업형1 | 결측치, groupby 집계, 이상치·스케일링 (pandas) |
| 작업형2 | 분류(F1/AUC), 회귀(RMSE) 예측 (scikit-learn) |
| 작업형3 | 가설검정, 분산분석, 상관·회귀 (scipy) |

문제 설계 원칙은 [bigdata/docs/design-notes.md](bigdata/docs/design-notes.md) 를 보세요.

## daylang 연동
[daylang](https://daylang.com/)의 `빅분기` 영역(`/bigdata/practice`)에도 이 문제 일부가 들어갑니다. 값을 답안 칸에 입력하는 실제 시험 방식으로 풀 수 있습니다.

```powershell
python tools/export_daylang.py C:\daily-english-10\web
```

- 작업형1·3 중 숫자 답이고 단독으로 실행되는 문제만 변환합니다 (참거짓·문자열 답, 앞 문제 변수에 기대는 문제, 작업형2는 제외하고 사유를 출력).
- daylang 파일은 덮어쓰지 않고 `practical-lab.json`과 `public/bigdata/data/lab/` 에만 씁니다.

## 후기·경향 정리
공개된 수험 후기와 안내를 요약한 [bigdata/docs/exam-reviews.md](bigdata/docs/exam-reviews.md)를 참고하세요 (광고성 글이 섞여 있어 참고용).

## 관리자용
문제는 스펙 파일에만 작성합니다. 노트북·웹사이트 데이터는 모두 스펙에서 생성됩니다.

```powershell
python tools/build_notebooks.py   # 노트북과 data/ 생성
python tools/build_site.py        # docs/content.json 생성
python tools/verify_solutions.py  # 정답 노트북 전부 통과하는지 검증
cd docs; python -m http.server 8765   # 사이트 로컬 확인
```

GitHub Pages 설정: Settings → Pages → Branch `main`, 폴더 `/docs`.
Colab에서 `data/` 를 자동으로 내려받는 주소는 `tools/build_notebooks.py` 의 `GITHUB_REPO` 를 실제 repo에 맞게 수정하세요.

## 라이선스
코드는 MIT([LICENSE](LICENSE)), 문제·해설 텍스트·가상 데이터는 CC BY 4.0입니다. 출처(dschloe/python-bigdata-lab)를 밝히면 자유롭게 사용할 수 있습니다.
