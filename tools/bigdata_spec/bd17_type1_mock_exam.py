"""작업형1: 실전 모의 3문항 — 결측·그룹·정렬·파생 섞기 (창작 문제)"""
import numpy as np
import pandas as pd

SLUG = "t1_07_mock_exam"
TITLE = "작업형1 · 7세트. 실전 모의 3문항"
INTRO = """\
**유형:** 작업형1 (데이터 전처리·집계) · **도구:** pandas
**진행 방식:** 실제 시험처럼 **한 문항 안에서 결측 처리, 그룹 집계, 정렬, 파생변수를 섞어** 풉니다. 문항마다 데이터가 다르고 서로 이어지지 않습니다. 첫 문항은 빈칸이 있고, 나머지 두 문항은 직접 작성합니다.
1. 문제의 **제공된 데이터**를 읽고 **Instructions**(소문항)를 따라 합니다.
2. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 실제 시험은 구한 값을 답안 제출 페이지에 입력합니다.

> 모든 데이터는 직접 만든 **가상 자료**이며 실제 시험 문제가 아닙니다. **예상 시간:** 30분 (문항당 10분을 목표로)"""


def generate(outdir):
    rng = np.random.default_rng(1700)
    # 1) 직원 자료
    n = 300
    dept = rng.choice(["영업", "개발", "인사", "재무", "마케팅"], n)
    rank = rng.choice(["사원", "대리", "과장", "차장"], n, p=[0.35, 0.3, 0.2, 0.15])
    tenure = np.round(rng.gamma(3.0, 2.0, n).clip(0.5, 25), 1)
    dept_eff = {"영업": 0.0, "개발": 400.0, "인사": -150.0, "재무": 150.0, "마케팅": 100.0}
    pay = np.round(3200 + 140 * tenure + np.array([dept_eff[d] for d in dept]) + rng.normal(0, 350, n)).astype(int)
    sat = np.round((6.0 + 0.04 * tenure + np.array([0.6 if d == "개발" else (-0.4 if d == "영업" else 0.0) for d in dept])
                    + rng.normal(0, 1.2, n)).clip(1, 10), 1)
    staff = pd.DataFrame({"사번": [f"E{i + 1:04d}" for i in range(n)], "부서": dept, "직급": rank,
                          "연봉": pay, "근속연수": tenure, "만족도": sat})
    staff.loc[rng.choice(n, 24, replace=False), "만족도"] = np.nan    # 8%
    staff.to_csv(outdir / "staff.csv", index=False, encoding="utf-8")
    # 2) 대여 기록
    n = 500
    gu = rng.choice(["가구", "나구", "다구", "라구", "마구"], n)
    minutes = np.round(rng.gamma(2.5, 12.0, n).clip(3, 240) + np.array([{"가구": 0, "나구": 5, "다구": 12, "라구": -3, "마구": 8}[g] for g in gu]))
    minutes = np.clip(minutes, 3, None)
    fee = np.round(1000 + minutes * rng.uniform(70, 110, n), -2).astype(int)
    rent = pd.DataFrame({"대여번호": [f"R{i + 1:05d}" for i in range(n)], "구": gu, "이용분": minutes, "요금": fee})
    rent.loc[rng.choice(n, 25, replace=False), "이용분"] = np.nan    # 5%
    rent.to_csv(outdir / "rentals.csv", index=False, encoding="utf-8")
    # 3) 시험 기록(long 형태)
    stu = 150
    cls = rng.integers(1, 5, stu)
    ability = rng.normal(0, 1, stu)
    rows = []
    for i in range(stu):
        for sub, base, sd in (("국어", 72, 9), ("수학", 66, 14), ("영어", 70, 11)):
            rows.append((f"S{i + 1:03d}", int(cls[i]), sub, round(float(np.clip(base + 8 * ability[i] + rng.normal(0, sd), 0, 100)), 1)))
    exam = pd.DataFrame(rows, columns=["학생", "반", "과목", "점수"])
    exam.loc[rng.choice(len(exam), 18, replace=False), "점수"] = np.nan    # 4%
    exam.to_csv(outdir / "exam_log.csv", index=False, encoding="utf-8")


STAFF_DESC = "제공된 데이터(staff.csv)는 가상의 회사 직원 300명의 부서, 직급, 연봉(만원), 근속연수, 직무만족도(1~10점)에 관한 자료이다. 만족도에는 결측치가 있다."
RENT_DESC = "제공된 데이터(rentals.csv)는 가상의 공유 자전거 대여 500건의 구, 이용시간(분), 요금(원)에 관한 자료이다. 이용분에는 결측치가 있다."
EXAM_DESC = "제공된 데이터(exam_log.csv)는 가상의 학생 150명의 국어·수학·영어 점수를 한 행에 한 과목씩 기록한 자료이다(반 1~4). 점수에는 결측치가 있다."

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 실전 1문항: 결측 → 그룹 → 분위수
시험 문항은 보통 이렇게 흐릅니다. ① 결측 확인·처리 → ② 그룹별 집계 → ③ 조건(분위수 등)으로 행 고르기.

```python
df["x"].isna().sum()                     # 결측 개수
df["x"] = df["x"].fillna(df["x"].mean()) # 평균으로 채우기
df.groupby("g")["x"].mean()              # 그룹별 평균
cut = df["y"].quantile(0.9)              # 상위 10% 경계
```""",
        "title": "모의 1문항: 직원 자료",
        "level": "중",
        "prompt": STAFF_DESC + "\n- ① `만족도`의 결측치 개수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)\n- ② `만족도`의 결측치를 **전체 평균**으로 채운 뒤, 부서별 평균 만족도가 **가장 높은 부서**의 평균 만족도를 구하시오. (빈칸 2개)  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림\n- ③ `연봉`이 상위 10%(0.9 분위수)를 **초과**하는 직원들의 근속연수 평균을 구하시오. (결측 채우기와 무관) (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림",
        "stub": 'import pandas as pd\n\ndf = pd.read_csv("data/staff.csv")\nans1_na = int(df["만족도"].____().sum())\nfilled = df["만족도"].fillna(df["만족도"].____())\ndept_mean = filled.groupby(df["부서"]).____()\nans1_top_dept = round(float(dept_mean.max()), 2)\ncut = df["연봉"].quantile(____)\nans1_tenure = round(float(df.loc[df["연봉"] > cut, "근속연수"].mean()), 2)\n',
        "solution": 'import pandas as pd\n\ndf = pd.read_csv("data/staff.csv")\nans1_na = int(df["만족도"].isna().sum())\nfilled = df["만족도"].fillna(df["만족도"].mean())\ndept_mean = filled.groupby(df["부서"]).mean()\nans1_top_dept = round(float(dept_mean.max()), 2)\ncut = df["연봉"].quantile(0.9)\nans1_tenure = round(float(df.loc[df["연봉"] > cut, "근속연수"].mean()), 2)\n',
        "check": 'check("① 만족도 결측 개수", ans1_na, {a})\ncheck("② 최고 부서 평균 만족도", ans1_top_dept, {b})\ncheck("③ 상위 10% 연봉 근속연수 평균", ans1_tenure, {c})\n',
        "explain": "`isna().sum()`으로 결측을 세고(24개, 8%), 평균으로 채운 뒤 부서별 평균을 내면 개발 부서가 가장 높습니다. 상위 10%는 `quantile(0.9)`보다 **큰** 행입니다(같은 값은 제외).",
        "hints": [
            "① 결측 여부를 True/False로 바꾸는 메서드에 `sum()`이 이어집니다. ② 결측을 채울 평균은 `mean`이고, 부서별 평균도 같은 이름의 집계 메서드입니다. ③ 상위 10%의 경계는 몇 분위수일까요? (0~1 사이 값)",
            "빈칸은 순서대로 `isna`, `mean`, `mean`, `0.9`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 실전 2문항: 그룹별 결측 대체 → 파생변수 → 상위 n
- 그룹별 값으로 채우기: `df["x"].fillna(df.groupby("g")["x"].transform("median"))`
- 파생변수: `df["단가"] = df["요금"] / df["이용분"]`
- 큰 값 n개: `df.nlargest(5, "요금")`

```python
df["x"] = df["x"].fillna(df.groupby("g")["x"].transform("median"))
df.nlargest(3, "y")["x"].sum()
```""",
        "title": "모의 2문항: 대여 기록",
        "level": "상",
        "prompt": RENT_DESC + "\n- `이용분`의 결측치는 **같은 구의 중앙값**으로 채웁니다.\n- ① 결측치를 채운 뒤 `이용분`의 전체 평균을 구하시오.  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림\n- ② `분당요금 = 요금 / 이용분`을 만들고, 구별 평균 분당요금이 가장 큰 구의 값을 구하시오.  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림\n- ③ `요금`이 가장 큰 5건의 `이용분` 합계를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)",
        "stub": 'import pandas as pd\n\ndf = pd.read_csv("data/rentals.csv")\n# 사용자 코딩\nans2_mean_min = None     # ① 여기에 작성\nans2_best_rate = None    # ② 여기에 작성\nans2_top5_min = None     # ③ 여기에 작성\n',
        "solution": 'import pandas as pd\n\ndf = pd.read_csv("data/rentals.csv")\ndf["이용분"] = df["이용분"].fillna(df.groupby("구")["이용분"].transform("median"))\nans2_mean_min = round(float(df["이용분"].mean()), 2)\ndf["분당요금"] = df["요금"] / df["이용분"]\nans2_best_rate = round(float(df.groupby("구")["분당요금"].mean().max()), 2)\nans2_top5_min = int(df.nlargest(5, "요금")["이용분"].sum())\n',
        "check": 'check("① 채운 뒤 이용분 평균", ans2_mean_min, {a})\ncheck("② 최대 구 평균 분당요금", ans2_best_rate, {b})\ncheck("③ 요금 상위 5건 이용분 합", ans2_top5_min, {c})\n',
        "explain": "그룹별 대체는 `groupby(...).transform(\"median\")`이 원래 행 수와 같은 길이의 Series를 돌려줘서 `fillna`에 바로 넣을 수 있습니다. 파생변수는 채운 뒤에 만들어야 NaN이 섞이지 않습니다.",
        "hints": [
            "먼저 `df.groupby('구')['이용분'].transform('median')`으로 구별 중앙값 열을 만들어 `fillna`에 넣으세요. ②는 채운 뒤 `df['요금'] / df['이용분']`으로 파생열을 만들고 구별 평균의 최댓값, ③은 `nlargest(5, '요금')`입니다.",
            "`df['이용분'] = df['이용분'].fillna(df.groupby('구')['이용분'].transform('median'))`, `df.groupby('구')['분당요금'].mean().max()`, `df.nlargest(5, '요금')['이용분'].sum()`",
        ],
    },
    {
        "concept": """\
---
## 🔹 실전 3문항: long 자료 → 결측 제거 → 피벗·집계
- 결측 행 제거: `df.dropna(subset=["점수"])`
- 학생별 평균: `df.groupby("학생")["점수"].mean()`
- 반×과목 평균표: `df.pivot_table(index="반", columns="과목", values="점수", aggfunc="mean")`

```python
tbl = df.pivot_table(index="g", columns="c", values="v", aggfunc="mean")
tbl.max().max()          # 표 전체의 최댓값
```""",
        "title": "모의 3문항: 시험 기록",
        "level": "상",
        "prompt": EXAM_DESC + "\n- 결측치가 있는 행은 **모두 제거**하고 푸시오.\n- ① 학생별 평균 점수가 80점 이상인 학생 수를 구하시오. (남은 점수가 있는 학생 기준)  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 반×과목 평균 점수표를 만들었을 때 표 전체의 **최댓값**을 구하시오.  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림\n- ③ 과목별 점수의 표준편차(표본, pandas 기본값) 중 **가장 큰 값**을 구하시오.  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림",
        "stub": 'import pandas as pd\n\ndf = pd.read_csv("data/exam_log.csv")\n# 사용자 코딩\nans3_count80 = None     # ① 여기에 작성\nans3_max_cell = None    # ② 여기에 작성\nans3_max_std = None     # ③ 여기에 작성\n',
        "solution": 'import pandas as pd\n\ndf = pd.read_csv("data/exam_log.csv")\nd = df.dropna(subset=["점수"])\nans3_count80 = int((d.groupby("학생")["점수"].mean() >= 80).sum())\ntbl = d.pivot_table(index="반", columns="과목", values="점수", aggfunc="mean")\nans3_max_cell = round(float(tbl.max().max()), 2)\nans3_max_std = round(float(d.groupby("과목")["점수"].std().max()), 2)\n',
        "check": 'check("① 평균 80점 이상 학생 수", ans3_count80, {a})\ncheck("② 반×과목 평균 최댓값", ans3_max_cell, {b})\ncheck("③ 과목별 표준편차 최댓값", ans3_max_std, {c})\n',
        "explain": "`dropna(subset=[\"점수\"])`로 점수 결측 행을 지우고(18행, 4%) 집계합니다. `pivot_table` 결과에서 `max().max()`는 열별 최댓값 중 다시 최댓값입니다. pandas `std()`는 표본 표준편차(ddof=1)입니다.",
        "hints": [
            "먼저 `df.dropna(subset=['점수'])`. ①은 학생별 평균을 구해 `>= 80`을 `sum()`, ②는 `pivot_table(index='반', columns='과목', values='점수', aggfunc='mean')` 후 `max().max()`, ③은 과목별 `std()`의 `max()`입니다.",
            "`(d.groupby('학생')['점수'].mean() >= 80).sum()`, `tbl.max().max()`, `d.groupby('과목')['점수'].std().max()`",
        ],
    },
]

# <EXP> (tools 스크립트가 정답 코드를 실행해 자동으로 채우는 기대값)
_EXP = [
    {'a': 24, 'b': 6.93, 'c': 10.71},
    {'a': 34.19, 'b': 169.29, 'c': 613},
    {'a': 26, 'b': 74.06, 'c': 15.43},
]
# </EXP>
for _p, _e in zip(PROBLEMS, _EXP):
    _p["check"] = _p["check"].format(**{k: repr(v) for k, v in _e.items()})
