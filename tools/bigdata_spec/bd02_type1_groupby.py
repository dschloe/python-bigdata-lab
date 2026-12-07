"""작업형1: groupby 집계·정렬·파생변수·날짜 (창작 문제)"""
import numpy as np
import pandas as pd

SLUG = "t1_02_groupby"
TITLE = "작업형1 · 2세트. 그룹 집계와 파생변수"
INTRO = """\
**유형:** 작업형1 (데이터 전처리·집계) · **도구:** pandas  
**진행 방식:**
1. 문제의 **제공된 데이터**를 읽고 **Instructions**(소문항)를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 사용자 코딩` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 실제 시험은 구한 값을 답안 제출 페이지에 입력합니다.

> 모든 데이터는 직접 만든 **가상 자료**이며 실제 시험 문제가 아닙니다. **예상 시간:** 35분"""


def generate(outdir):
    rng = np.random.default_rng(202)
    n = 500
    start = pd.Timestamp("2025-01-01")
    days = rng.integers(0, 365, n)
    # 12월 주문이 더 많도록 가중
    boost = rng.random(n) < 0.12
    days[boost] = rng.integers(335, 365, boost.sum())
    dates = (start + pd.to_timedelta(days, unit="D")).strftime("%Y-%m-%d")
    cat = rng.choice(["가전", "의류", "식품", "도서", "뷰티"], n, p=[0.15, 0.3, 0.3, 0.1, 0.15])
    region = rng.choice(["수도권", "영남", "호남", "충청"], n, p=[0.45, 0.2, 0.15, 0.2])
    qty = rng.integers(1, 6, n)
    price_map = {"가전": 180000, "의류": 45000, "식품": 12000, "도서": 15000, "뷰티": 30000}
    price = np.array([price_map[c] for c in cat]) + rng.integers(-3, 4, n) * 1000
    coupon = rng.choice(["Y", "N"], n, p=[0.35, 0.65])
    df = pd.DataFrame({"주문일": dates, "카테고리": cat, "지역": region, "수량": qty, "단가": price, "쿠폰사용": coupon})
    df.to_csv(outdir / "online_orders.csv", index=False, encoding="utf-8")


DATA_DESC = "제공된 데이터(online_orders.csv)는 가상의 온라인 쇼핑몰 주문 500건에 관한 자료이다."

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 그룹별 집계와 최댓값 위치
`groupby(기준)[컬럼].sum()`은 그룹별 합계를 **Series**(인덱스=그룹 이름)로 돌려줍니다. `idxmax()`는 가장 큰 값의 **인덱스(이름)**를 알려줍니다.

```python
s = df.groupby("g")["v"].sum()
s.idxmax()    # 합이 가장 큰 그룹의 이름
```""",
        "title": "수량이 가장 많은 카테고리",
        "level": "하",
        "prompt": DATA_DESC + "\n- ① 카테고리별 `수량`의 합이 가장 큰 카테고리의 이름을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 문자열(string)",
        "stub": 'import pandas as pd\n\ndf = pd.read_csv("data/online_orders.csv")\nans1_cat = df.groupby("카테고리")["수량"].sum().____()\n',
        "solution": 'import pandas as pd\n\ndf = pd.read_csv("data/online_orders.csv")\nans1_cat = df.groupby("카테고리")["수량"].sum().idxmax()\n',
        "check": 'check("① 수량 합이 가장 큰 카테고리", ans1_cat, {a})\n',
        "explain": "`max()`는 최댓값 자체, `idxmax()`는 최댓값이 있는 인덱스(여기서는 카테고리 이름)입니다.",
        "hints": [
            "값이 아니라 '이름'을 묻고 있습니다. 최댓값의 인덱스를 돌려주는 메서드는?",
            "빈칸에는 `idxmax`를 쓰세요.",
        ],
    },
    {
        "concept": """\
---
## 🔹 파생변수와 정렬
새 컬럼은 `df["새이름"] = 식`으로 만듭니다. `sort_values(ascending=False)`는 큰 순서, `iloc[n]`은 n번째(0부터) 값입니다.

```python
df["매출"] = df["수량"] * df["단가"]
s = df.groupby("g")["매출"].sum().sort_values(ascending=False)
s.iloc[0]    # 가장 큰 값
```""",
        "title": "두 번째로 큰 지역 매출",
        "level": "중",
        "prompt": DATA_DESC + "\n- ① `수량 × 단가`를 `매출` 컬럼으로 만든 뒤, 지역별 매출 합계 중 **두 번째로 큰 값**을 구하시오. (빈칸 2개)  \n  ☞ **【제출 형식】** 정수(integer)",
        "stub": 'df = pd.read_csv("data/online_orders.csv")\ndf["매출"] = df["수량"] * df["단가"]\nsales = df.groupby("지역")["매출"].sum().sort_values(ascending=____)\nans2_second = int(sales.iloc[____])\n',
        "solution": 'df = pd.read_csv("data/online_orders.csv")\ndf["매출"] = df["수량"] * df["단가"]\nsales = df.groupby("지역")["매출"].sum().sort_values(ascending=False)\nans2_second = int(sales.iloc[1])\n',
        "check": 'check("① 두 번째로 큰 지역 매출", ans2_second, {a})\n',
        "explain": "큰 순서(`ascending=False`)로 정렬하면 0번째가 가장 크고 1번째가 두 번째로 큽니다.",
        "hints": [
            "'큰 순서'로 정렬하려면 오름차순을 끄면 됩니다. 두 번째 값의 위치는 0부터 셉니다.",
            "첫 번째 빈칸은 `False`, 두 번째 빈칸은 `1`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 그룹 평균의 차이
`groupby(기준)[컬럼].mean()`의 결과는 그룹 이름으로 값을 꺼낼 수 있습니다.

```python
m = df.groupby("g")["v"].mean()
m["A"] - m["B"]
```""",
        "title": "쿠폰 사용 여부별 평균 매출 차이",
        "level": "중",
        "prompt": DATA_DESC + "\n- ① `매출`(수량 × 단가)의 평균을 쿠폰 사용(`Y`)과 미사용(`N`)으로 나눠 구한 뒤, `Y`의 평균에서 `N`의 평균을 뺀 값을 구하시오. (빈칸 2개)  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림",
        "stub": 'df = pd.read_csv("data/online_orders.csv")\ndf["매출"] = df["수량"] * df["단가"]\nmeans = df.groupby("____")["매출"].mean()\nans3_diff = round(means["Y"] - means["____"], 2)\n',
        "solution": 'df = pd.read_csv("data/online_orders.csv")\ndf["매출"] = df["수량"] * df["단가"]\nmeans = df.groupby("쿠폰사용")["매출"].mean()\nans3_diff = round(means["Y"] - means["N"], 2)\n',
        "check": 'check("① Y 평균 − N 평균", ans3_diff, {a})\n',
        "explain": "그룹 기준 컬럼은 `쿠폰사용`, 결과 Series의 인덱스는 `Y`와 `N`입니다.",
        "hints": [
            "첫 빈칸은 나눠서 볼 기준 컬럼 이름, 둘째 빈칸은 '미사용'을 뜻하는 값입니다.",
            "첫 번째 빈칸은 `쿠폰사용`, 두 번째 빈칸은 `N`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 날짜에서 월 뽑기
문자열 날짜는 `pd.to_datetime()`으로 바꾼 뒤 `.dt.month`로 월(1~12)을 얻습니다.

```python
m = pd.to_datetime(df["날짜"]).dt.month
```""",
        "title": "매출이 가장 큰 달",
        "level": "상",
        "prompt": DATA_DESC + "\n- ① `주문일`로 월(1~12)을 만들고, `매출`(수량 × 단가)의 합이 가장 큰 **월 번호**를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 그 월의 **주문 건수**를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)",
        "stub": 'df = pd.read_csv("data/online_orders.csv")\n# 사용자 코딩\nans4_month = None   # ① 여기에 작성\nans4_orders = None  # ② 여기에 작성\n',
        "solution": 'df = pd.read_csv("data/online_orders.csv")\ndf["매출"] = df["수량"] * df["단가"]\ndf["월"] = pd.to_datetime(df["주문일"]).dt.month\nby_month = df.groupby("월")["매출"].sum()\nans4_month = int(by_month.idxmax())\nans4_orders = int((df["월"] == ans4_month).sum())\n',
        "check": 'check("① 매출 합이 가장 큰 월", ans4_month, {a})\ncheck("② 그 월의 주문 건수", ans4_orders, {b})\n',
        "explain": "12월 주문이 많도록 데이터를 만들었습니다. 월별 합계에서 `idxmax()`로 월을 찾고, 같은 월인 행의 수를 세면 건수입니다.",
        "hints": [
            "`pd.to_datetime(df['주문일']).dt.month`로 월 컬럼을 만들고, 월별 `groupby` 합계의 최댓값 위치(`idxmax`)를 구하세요.",
            "`df['월'] == ans4_month`인 행을 `sum()`하면 그 달의 주문 건수입니다. 매출은 `수량 * 단가`로 먼저 만드세요.",
        ],
    },
]

# <EXP> (tools 스크립트가 정답 코드를 실행해 자동으로 채우는 기대값)
_EXP = [
    {'a': '의류'},
    {'a': 19451000},
    {'a': -5697.39},
    {'a': 12, 'b': 98},
]
# </EXP>
for _p, _e in zip(PROBLEMS, _EXP):
    _p["check"] = _p["check"].format(**{k: repr(v) for k, v in _e.items()})
