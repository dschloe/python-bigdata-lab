# Python·빅분기 Lab

🌐 **바로 풀어보기: https://dschloe.github.io/python-bigdata-lab/**

파이썬 기초와 **빅데이터 분석기사 실기**를 연습하는 무료 창작 문제 모음입니다.
설치 없이 **브라우저에서 바로 코딩**하는 웹사이트와, 로컬/Colab에서 푸는 Jupyter 노트북을 함께 제공합니다.

> 모든 문제와 데이터는 직접 만든 창작물입니다. 실제 시험 문제나 복원 문제는 포함하지 않으며, 출제 범위와 유형을 분석해 새로 설계했습니다.
> 시험 형식과 범위는 바뀔 수 있으니 주관기관의 최신 공지를 확인하세요.

## 푸는 방법
| 방법 | 설명 |
|---|---|
| 🌐 **웹사이트 · 학습 모드** (추천) | `docs/` 가 GitHub Pages로 배포됩니다. 개념 → 빈칸 채우기 → 제출·채점 → 힌트. 코드는 브라우저(Pyodide)에서만 실행됩니다. |
| 🎯 **웹사이트 · 시험 모드** | 같은 사이트의 `exam.html`. 실제 실기 시험환경을 모방한 모의고사(아래 참고). |
| 📓 노트북 | `exercises/`, `bigdata/exercises/` 의 `student.ipynb` 를 Colab이나 VS Code에서 열어 풉니다. |
| 💻 로컬 환경 | [setup/windows.md](setup/windows.md) 를 따라 설치한 뒤 `python setup/check_env.py` 로 확인합니다. |

## 구성
| 폴더 | 내용 |
|---|---|
| `docs/` | 웹사이트(정적 파일 + 생성된 `content.json`, 시험 모드 `exam.html`·`exam.js`·`exam-worker.js`·`exam.json`) |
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

## 🎯 시험 모드 (실기 시험환경 모방)

**https://dschloe.github.io/python-bigdata-lab/exam.html** — 학습 모드(개념·힌트)와 별개로, 한국데이터산업진흥원 응시 가이드·공식 체험환경의 구조를 따라 만든 모의고사입니다.

| 항목 | 내용 |
|---|---|
| 구성 | 작업형1 3문항(각 10점) + 작업형2 1문항(40점) + 작업형3 2문항(각 15점) = 100점, **180분**, 60점 이상 합격 |
| 화면 | 문제영역 · 코딩영역 · 실행결과 영역, 문제 목록(미제출/제출 완료), 이전·다음 문제, 시험 끝내기, 데이터 세트 확인, 메모장(문제탭 자동 이동) |
| 편집창 | 자동완성·단축키·자동 괄호 없는 단순 입력창 (Tab 들여쓰기, 이전 줄 들여쓰기 유지만) |
| 실행 | 코드 **전체 실행**, 실행 **1분 제한**(넘으면 워커를 종료해 강제 취소), 그래프 없음, `help()`/`dir()` 가능, 패키지는 numpy·pandas·scipy·scikit-learn |
| 작업형1·3 | 풀이 화면과 분리된 **답안 제출 화면**에 소문항 순서대로 값 입력, 입력 형식 오류 안내, 여러 번 제출 시 마지막 답안 채점. 제출 형식 위반(0.120처럼 자릿수 다름)·복수 답안은 그 소문항 0점 |
| 작업형2 | `result.csv`(칼럼 `pred` 1개, index 없음, 행 수 = 평가 데이터)를 만드는 코드를 제출. **마지막 제출 코드를 새로 실행**해 지표(F1/RMSE) 구간별 5점 단위 채점. 파일명·칼럼명·칼럼 수 위반 각 -3점(누적), 행 수 불일치·최저 구간 미만은 0점 |
| 힌트·정답 | 없음. 시험이 끝나야 정답·정답 코드·해설이 열립니다 |
| 진행 저장 | 브라우저 localStorage (새로고침해도 이어서 응시). 주소 뒤 `?min=30` 처럼 붙이면 시험 시간을 바꿀 수 있음 |

**실제 시험과 다른 점:** 파이썬만 지원(R 없음) · 브라우저(Pyodide)에서 실행해 속도·라이브러리 버전이 다름 · 작업형2 채점용 정답이 사이트 파일에 들어 있음 · 문제는 전부 창작이라 실제 경향과 다를 수 있음 · 실제 시험의 "11:30 전 퇴실 0점"은 결과 화면에 경고만 표시.

### 시험 모드 문제 만들기·검증 (관리자)
```powershell
python tools/build_exam.py    # docs/exam.json 생성 (모의고사 3회 + 랜덤 출제용 문제 은행)
python tools/verify_exam.py   # 정답 코드로 모든 문항·채점기·감점 규칙 검증
```
- **작업형1**: `tools/bigdata_spec/bd*.py` 의 문항 중 단독 실행되고 답이 값(숫자·참거짓·문자)인 것을 자동으로 변환합니다(정답 코드를 실행해 기대값 재확인). 앞 문제 변수에 기대는 문항은 제외됩니다.
- **작업형3**: `tools/exam_spec/x3_items.py` — 정답 코드의 `ans1, ans2, …` 변수에서 기대값을 얻습니다(손으로 쓰지 않음).
- **작업형2**: `tools/exam_spec/x2_items.py` + 구간 기준표(`tools/build_exam.py` 의 `T2_TIERS`). 채점기는 `tools/exam_grader.py` 하나를 로컬 검증과 브라우저(워커)가 함께 씁니다.
- 새 문항은 오리지널로만 만드세요(기출·복원 문제 금지). 회차 구성 규칙: 작업형1은 서로 다른 데이터 세트에서 3문항(소문항 2개 이상 우선), 작업형2는 회차마다 번갈아, 작업형3은 2문항씩.
- 의존: 검증은 pandas, numpy, scipy, scikit-learn이 설치된 파이썬에서 실행합니다.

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
python tools/build_exam.py        # 시험 모드 데이터(docs/exam.json) 생성
python tools/verify_exam.py       # 시험 모드 문항·채점기 검증
cd docs; python -m http.server 8765   # 사이트 로컬 확인
```

GitHub Pages 설정: Settings → Pages → Branch `main`, 폴더 `/docs`.
Colab에서 `data/` 를 자동으로 내려받는 주소는 `tools/build_notebooks.py` 의 `GITHUB_REPO` 를 실제 repo에 맞게 수정하세요.

## 라이선스
코드는 MIT([LICENSE](LICENSE)), 문제·해설 텍스트·가상 데이터는 CC BY 4.0입니다. 출처(dschloe/python-bigdata-lab)를 밝히면 자유롭게 사용할 수 있습니다.
