"""pandas 입문 4: 그룹 집계·피벗·병합·날짜 (창작 문제)"""
import re

import numpy as np
import pandas as pd

SLUG = "p0_04_groupby_merge"
TITLE = "pandas 입문 · 4. 그룹 집계와 병합"
INTRO = """\
**유형:** pandas 입문(작업형 준비) · **도구:** pandas
**진행 방식:**
1. 개념 설명을 읽고 **Instructions**(소문항)를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 사용자 코딩` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 문제마다 데이터를 새로 읽으므로 순서와 상관없이 풀 수 있습니다.

> 모든 데이터는 직접 만든 **가상 자료**입니다. **예상 시간:** 35분"""


def _mk(t):
    return {"solution": re.sub(r"«(.*?)»", r"\1", t), "stub": re.sub(r"«(.*?)»", "____", t)}


def generate(outdir):
    rng = np.random.default_rng(2004)
    regions = ["북부", "남부", "동부", "서부"]
    stores = pd.DataFrame(
        {
            "매장ID": [f"M{i:02d}" for i in range(1, 13)],
            "지역": [regions[i % 4] for i in range(12)],
            "면적": rng.integers(40, 160, 12),
        }
    )
    stores.to_csv(outdir / "stores.csv", index=False, encoding="utf-8")
    n = 360
    dates = pd.to_datetime("2024-01-01") + pd.to_timedelta(rng.integers(0, 366, n), unit="D")
    sales = pd.DataFrame(
        {
            "일자": dates.strftime("%Y-%m-%d"),
            "매장ID": rng.choice(stores["매장ID"], n),
            "상품군": rng.choice(["음료", "과자", "생활", "간편식"], n),
            "매출": rng.integers(20, 400, n) * 1000,
        }
    )
    sales.to_csv(outdir / "daily_sales.csv", index=False, encoding="utf-8")


DATA_DESC = "제공된 데이터(daily_sales.csv)는 가상의 소매 체인 매출 기록 360건, (stores.csv)는 매장 12곳의 지역·면적에 관한 자료이다."
HEAD = 'import pandas as pd\n\nsales = pd.read_csv("data/daily_sales.csv")\nstores = pd.read_csv("data/stores.csv")\n'

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 `groupby` 기본
범주별로 묶어 집계합니다: `df.groupby("열")["값"].sum()`. 결과는 범주를 인덱스로 한 Series이므로 `["범주"]`나 `.max()`로 이어서 꺼냅니다.

```python
g = df.groupby("cat")["v"].sum()
g["A"]       # A의 합
g.max()      # 가장 큰 합
g.idxmax()   # 가장 큰 합의 범주
```""",
        "title": "그룹별 합계",
        "level": "하",
        "prompt": DATA_DESC + "\n- ① 상품군별 `매출` 합계 중 가장 큰 값을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 상품군별 `매출` 평균 중 '음료'의 평균을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림",
        **_mk(HEAD + 'by_sum = sales.groupby("상품군")["매출"].«sum»()\nans1_max = int(by_sum.max())\nby_mean = sales.groupby("상품군")["매출"].«mean»()\nans1_beverage = round(by_mean["음료"], 1)\n'),
        "check": 'check("① 상품군별 합계 최댓값", ans1_max, {a})\ncheck("② 음료 매출 평균", ans1_beverage, {b})\n',
        "explain": "`groupby(범주)[값].집계()` 형태입니다.",
        "hints": ["합계를 구하는 집계 함수와 평균을 구하는 집계 함수를 각각 넣으세요.", "첫 번째 빈칸은 `sum`, 두 번째 빈칸은 `mean`입니다."],
    },
    {
        "concept": """\
---
## 🔹 `value_counts`와 `agg`
- `value_counts()`는 범주별 **개수**를 큰 순서로 세어줍니다. `normalize=True`면 비율입니다.
- `agg`로 여러 집계를 한 번에: `df.groupby("c")["v"].agg(["count", "mean", "max"])`

```python
df["c"].value_counts()["A"]
t = df.groupby("c")["v"].agg(["count", "mean"])
t.loc["A", "mean"]
```""",
        "title": "value_counts와 agg",
        "level": "하",
        "prompt": DATA_DESC + "\n- ① 매출 건수가 가장 많은 `매장ID`의 건수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)\n- ② `상품군`별로 `매출`의 건수·평균·최댓값을 구한 표에서 '생활'의 최댓값을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)",
        **_mk(HEAD + 'ans2_top = int(sales["매장ID"].«value_counts»().max())\ntbl = sales.groupby("상품군")["매출"].«agg»(["count", "mean", "max"])\nans2_max = int(tbl.loc["생활", "max"])\n'),
        "check": 'check("① 최다 매장 건수", ans2_top, {a})\ncheck("② 생활 최대 매출", ans2_max, {b})\n',
        "explain": "`value_counts().max()`는 가장 많은 개수, `agg`는 여러 집계를 한 번에 하는 메서드입니다.",
        "hints": ["범주별 개수를 세는 메서드와 여러 집계를 한꺼번에 적용하는 메서드입니다.", "첫 번째 빈칸은 `value_counts`, 두 번째 빈칸은 `agg`입니다."],
    },
    {
        "concept": """\
---
## 🔹 `pivot_table`
행·열 두 기준으로 값을 집계해 표로 만듭니다.

```python
pt = pd.pivot_table(df, index="a", columns="b", values="v", aggfunc="sum")
pt.loc["x", "y"]
```
조합이 없으면 NaN이므로 필요하면 `fill_value=0`을 줍니다.""",
        "title": "피벗 테이블",
        "level": "중",
        "prompt": DATA_DESC + "\n- 행은 `매장ID`, 열은 `상품군`, 값은 `매출`의 합계로 피벗 테이블을 만드시오. (조합이 없으면 0)\n- ① 'M03' 매장의 '간편식' 매출 합계를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 모든 매장·상품군 칸의 합계가 가장 큰 칸의 값을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)",
        **_mk(HEAD + 'pt = pd.«pivot_table»(sales, index="매장ID", columns="상품군", values="매출", aggfunc="sum", fill_value=0)\nans3_cell = int(pt.loc["M03", "간편식"])\nans3_max = int(pt.«max»().max())\n'),
        "check": 'check("① M03 간편식 합계", ans3_cell, {a})\ncheck("② 칸 최댓값", ans3_max, {b})\n',
        "explain": "`pt.max()`는 열별 최댓값이므로 한 번 더 `max()`를 해야 표 전체의 최댓값입니다.",
        "hints": ["피벗 표를 만드는 함수 이름, 그리고 열별 최댓값을 구하는 메서드를 쓰세요.", "첫 번째 빈칸은 `pivot_table`, 두 번째 빈칸은 `max`입니다."],
    },
    {
        "concept": """\
---
## 🔹 `merge`: 표 합치기
공통 키 열로 두 표를 붙입니다. `how="left"`는 왼쪽 표의 행을 모두 유지합니다.

```python
m = pd.merge(a, b, on="key", how="left")
```
키가 같은 행이 여러 개면 행이 늘어날 수 있으니 합친 후 행 수를 확인하세요.""",
        "title": "매장 정보 합치기",
        "level": "중",
        "prompt": DATA_DESC + "\n- `sales`에 `stores`를 `매장ID`로 합치시오(왼쪽 기준).\n- ① 합친 표의 행 수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 지역별 `매출` 합계 중 '동부'의 값을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)",
        **_mk(HEAD + 'm = pd.«merge»(sales, stores, on="매장ID", how="«left»")\nans4_rows = len(m)\nans4_east = int(m.groupby("지역")["매출"].sum()["동부"])\n'),
        "check": 'check("① 합친 행 수", ans4_rows, {a})\ncheck("② 동부 매출 합계", ans4_east, {b})\n',
        "explain": "`merge(..., on=키, how=\"left\")`로 왼쪽(매출) 행을 모두 유지하며 지역 정보를 붙입니다.",
        "hints": ["두 표를 합치는 함수 이름과, 왼쪽 표를 기준으로 하는 `how` 옵션 값을 넣으세요.", "첫 번째 빈칸은 `merge`, 두 번째 빈칸은 `left`입니다."],
    },
    {
        "concept": """\
---
## 🔹 날짜로 묶기
`pd.to_datetime(s)` 후 `.dt.month`로 월을 뽑아 `groupby`에 쓰거나, 새 열로 저장해 필터링합니다.

```python
df["월"] = pd.to_datetime(df["date"]).dt.month
df.groupby("월")["v"].sum()
```""",
        "title": "월별 매출",
        "level": "상",
        "prompt": DATA_DESC + "\n- ① `일자`에서 월을 뽑아 월별 `매출` 합계를 구했을 때, 합계가 가장 큰 달의 값을 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 합계가 가장 큰 달의 월(1~12 정수)을 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ③ `일자`의 요일이 토요일(`dayofweek` 5) 또는 일요일(6)인 주말 매출 건수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)",
        "stub": HEAD + "\n# 사용자 코딩\n",
        "solution": HEAD + '\nsales["일자"] = pd.to_datetime(sales["일자"])\nmonthly = sales.groupby(sales["일자"].dt.month)["매출"].sum()\nans5_best = int(monthly.max())\nans5_month = int(monthly.idxmax())\nans5_weekend = int((sales["일자"].dt.dayofweek >= 5).sum())\n',
        "check": 'check("① 최대 월 매출 합계", ans5_best, {a})\ncheck("② 최대 매출 월", ans5_month, {b})\ncheck("③ 주말 매출 건수", ans5_weekend, {c})\n',
        "explain": "`groupby(sales[\"일자\"].dt.month)`로 월 단위 집계를 하고, `idxmax()`는 최댓값의 인덱스(월)를 줍니다.",
        "hints": ["일자를 `to_datetime`으로 바꾸고 `.dt.month`로 월을 얻어 `groupby`하세요. 최댓값의 위치(인덱스)는 `idxmax()`입니다. 요일은 `.dt.dayofweek`입니다.", "`monthly = sales.groupby(sales[\"일자\"].dt.month)[\"매출\"].sum()` 후 `monthly.max()`, `monthly.idxmax()`, `(sales[\"일자\"].dt.dayofweek >= 5).sum()`"],
    },
    {
        "concept": """\
---
## 🔹 합치고 집계하고 비율 구하기
`merge` → `groupby` → 파생 계산을 이어서 씁니다. 매출을 면적으로 나누면 단위 면적당 매출 같은 지표가 됩니다.

```python
m = pd.merge(a, b, on="key", how="left")
g = m.groupby("g")["v"].sum()
```""",
        "title": "지역 단위 지표 만들기",
        "level": "상",
        "prompt": DATA_DESC + "\n- ① 매출을 `stores`와 합쳐 지역별 `매출` 합계를 구하고, 합계가 가장 큰 지역의 전체 매출 대비 비율(%)을 구하시오.  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림\n- ② `stores`의 지역별 `면적` 합계를 구하고, 지역별 (매출 합계 ÷ 면적 합계)가 가장 큰 지역의 그 값을 구하시오.  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림",
        "stub": HEAD + "\n# 사용자 코딩\n",
        "solution": HEAD + '\nm = pd.merge(sales, stores, on="매장ID", how="left")\nreg = m.groupby("지역")["매출"].sum()\nans6_share = round(reg.max() / reg.sum() * 100, 1)\n\narea = stores.groupby("지역")["면적"].sum()\nans6_density = round((reg / area).max(), 1)\n',
        "check": 'check("① 최대 지역 매출 비율(%)", ans6_share, {a})\ncheck("② 면적당 매출 최댓값", ans6_density, {b})\n',
        "explain": "인덱스(지역)가 같은 두 Series를 나누면 지역별로 짝지어 계산됩니다.",
        "hints": ["① 합친 표를 지역별로 합계한 뒤 최댓값을 전체 합으로 나눠 100을 곱합니다. ② 지역별 매출 합계 Series를 지역별 면적 합계 Series로 나누세요.", "`reg = m.groupby(\"지역\")[\"매출\"].sum()`, `area = stores.groupby(\"지역\")[\"면적\"].sum()` → `(reg / area).max()`"],
    },
]

# <EXP> (정답 코드를 실행해 자동으로 채우는 기대값)
_EXP = [
    {'a': 20828000, 'b': 214721.6},
    {'a': 39, 'b': 392000},
    {'a': 601000, 'b': 2606000},
    {'a': 360, 'b': 17142000},
    {'a': 8630000, 'b': 12, 'c': 113},
    {'a': 27.9, 'b': 69853.6},
]
# </EXP>
for _p, _e in zip(PROBLEMS, _EXP):
    _p["check"] = _p["check"].format(**{k: repr(v) for k, v in _e.items()})
