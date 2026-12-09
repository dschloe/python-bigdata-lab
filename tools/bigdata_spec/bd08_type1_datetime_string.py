"""작업형1: 날짜·문자열 처리 (창작 문제)"""
import numpy as np
import pandas as pd

SLUG = "t1_04_datetime_string"
TITLE = "작업형1 · 4세트. 날짜와 문자열 처리"
INTRO = """\
**유형:** 작업형1 (데이터 전처리·집계) · **도구:** pandas
**진행 방식:**
1. 문제의 **제공된 데이터**를 읽고 **Instructions**(소문항)를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 사용자 코딩` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 실제 시험은 구한 값을 답안 제출 페이지에 입력합니다.

> 모든 데이터는 직접 만든 **가상 자료**이며 실제 시험 문제가 아닙니다.
> 데이터에는 결측치(금액 5%)와 일부러 지저분하게 만든 상품명이 들어 있습니다. **예상 시간:** 30분"""


def generate(outdir):
    rng = np.random.default_rng(808)
    n = 500
    start = np.datetime64("2026-01-01T00:00:00")
    secs = rng.integers(0, 181 * 24 * 3600, n)
    stamps = pd.to_datetime(start + secs.astype("timedelta64[s]"))
    order_dt = stamps.strftime("%Y-%m-%d %H:%M:%S")
    chan = rng.choice(["A", "B", "C"], n, p=[0.5, 0.3, 0.2])
    serial = rng.choice(900000, n, replace=False) + 1
    order_no = [f"{c}2026-{s:06d}" for c, s in zip(chan, serial)]
    domains = rng.choice(["gmail.com", "naver.com", "daum.net", "corp.co.kr"], n, p=[0.4, 0.3, 0.2, 0.1])
    email = [f"user{u}@{d}" for u, d in zip(rng.integers(1000, 9999, n), domains)]
    base = ["Wireless Mouse", "USB Cable", "Desk Lamp", "Phone Stand", "Notebook"]
    names = []
    for name in rng.choice(base, n):
        style = rng.integers(0, 5)
        if style == 0:
            names.append(name)
        elif style == 1:
            names.append(f" {name} ")
        elif style == 2:
            names.append(name.lower())
        elif style == 3:
            names.append(name.upper())
        else:
            names.append(f"  {name}")
    amount = (rng.integers(50, 900, n) * 100).astype(float)
    df = pd.DataFrame({"주문번호": order_no, "주문일시": order_dt, "이메일": email, "상품명": names, "금액": amount})
    # 결측: 금액 5%(25행)
    df.loc[rng.choice(n, 25, replace=False), "금액"] = np.nan
    df.to_csv(outdir / "order_log.csv", index=False, encoding="utf-8")


DATA_DESC = "제공된 데이터(order_log.csv)는 가상의 온라인 쇼핑몰 주문 500건의 주문번호, 주문일시, 이메일, 상품명, 금액에 관한 자료이다."

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 날짜 문자열을 날짜형으로 `pd.to_datetime`
문자열 날짜를 `pd.to_datetime()`으로 바꾸면 `.dt` 접근자로 **월·요일·시간**을 꺼낼 수 있습니다. 요일은 `dayofweek`(월=0 … 일=6)입니다.

```python
s = pd.to_datetime(pd.Series(["2026-03-14 18:32:10"]))
s.dt.month        # 3
s.dt.dayofweek    # 5 (토요일)
s.dt.hour         # 18
```""",
        "title": "3월 주문 건수와 주말 비율",
        "level": "하",
        "prompt": DATA_DESC + "\n- ① `주문일시`를 날짜형으로 바꾼 뒤 3월에 들어온 주문 건수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 주말(토·일) 주문의 비율(%)을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림",
        "stub": 'import pandas as pd\n\ndf = pd.read_csv("data/order_log.csv")\ndf["일시"] = pd.to_datetime(df["주문일시"])\nans1_march = int((df["일시"].dt.____ == 3).sum())\nans1_weekend = round((df["일시"].dt.____ >= 5).mean() * 100, 1)\n',
        "solution": 'import pandas as pd\n\ndf = pd.read_csv("data/order_log.csv")\ndf["일시"] = pd.to_datetime(df["주문일시"])\nans1_march = int((df["일시"].dt.month == 3).sum())\nans1_weekend = round((df["일시"].dt.dayofweek >= 5).mean() * 100, 1)\n',
        "check": 'check("① 3월 주문 건수", ans1_march, {a})\ncheck("② 주말 주문 비율(%)", ans1_weekend, {b})\n',
        "explain": "주문 500건은 1월 1일~6월 30일에 고르게 흩어져 있습니다. 월은 `dt.month`, 요일은 `dt.dayofweek`(토=5, 일=6)이므로 `>= 5`가 주말입니다. 불리언의 `mean()`은 비율입니다.",
        "hints": [
            "첫 빈칸은 '월'을, 둘째 빈칸은 '요일 번호'를 꺼내는 `dt` 속성입니다. 월요일이 0이면 토·일은 몇 이상일까요?",
            "첫 번째 빈칸은 `month`, 두 번째 빈칸은 `dayofweek`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 문자열 쪼개기 `str.split`
Series의 문자열 메서드는 `.str`로 씁니다. `str.split("@")`은 리스트로 나누고, 이어서 `.str[1]`로 그 리스트의 두 번째 조각을 꺼냅니다.

```python
s = pd.Series(["a@x.com", "b@y.net"])
s.str.split("@").str[1]   # x.com, y.net
```""",
        "title": "이메일 도메인 집계",
        "level": "중",
        "prompt": DATA_DESC + "\n- 이메일에서 `@` 뒤쪽을 도메인으로 봅니다. (빈칸 2개)\n- ① 도메인이 `gmail.com`인 주문 건수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 도메인의 종류 수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)",
        "stub": 'import pandas as pd\n\ndf = pd.read_csv("data/order_log.csv")\ndomain = df["이메일"].str.____("@").str[____]\nans2_gmail = int((domain == "gmail.com").sum())\nans2_kinds = int(domain.nunique())\n',
        "solution": 'import pandas as pd\n\ndf = pd.read_csv("data/order_log.csv")\ndomain = df["이메일"].str.split("@").str[1]\nans2_gmail = int((domain == "gmail.com").sum())\nans2_kinds = int(domain.nunique())\n',
        "check": 'check("① gmail.com 주문 건수", ans2_gmail, {a})\ncheck("② 도메인 종류 수", ans2_kinds, {b})\n',
        "explain": "`split(\"@\")`의 결과는 [아이디, 도메인]이므로 `.str[1]`이 도메인입니다. 도메인은 gmail.com·naver.com·daum.net·corp.co.kr 4종류입니다.",
        "hints": [
            "첫 빈칸은 문자열을 `@` 기준으로 나누는 메서드, 둘째 빈칸은 나눈 결과에서 도메인이 있는 위치(0부터 셉니다)입니다.",
            "첫 번째 빈칸은 `split`, 두 번째 빈칸은 `1`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 공백·대소문자 정리 `strip`, `lower`
같은 상품이 `" Notebook"`, `"NOTEBOOK"`, `"notebook"`처럼 다르게 적혀 있으면 서로 다른 값으로 셉니다. `str.strip()`은 앞뒤 공백, `str.lower()`는 소문자로 바꿔 정리합니다.

```python
s = pd.Series([" Pen", "PEN ", "pen"])
s.nunique()                        # 3
s.str.strip().str.lower().nunique()  # 1
```""",
        "title": "상품명 정리 후 종류 세기",
        "level": "중",
        "prompt": DATA_DESC + "\n- 상품명의 앞뒤 공백을 지우고 모두 소문자로 만든 `clean`을 만드시오. (빈칸 2개)\n- ① 정리하기 전 상품명의 종류 수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 정리한 뒤 상품명의 종류 수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ③ 정리한 뒤 `wireless mouse`인 주문 건수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)",
        "stub": 'import pandas as pd\n\ndf = pd.read_csv("data/order_log.csv")\nclean = df["상품명"].str.____().str.____()\nans3_before = int(df["상품명"].nunique())\nans3_after = int(clean.nunique())\nans3_mouse = int((clean == "wireless mouse").sum())\n',
        "solution": 'import pandas as pd\n\ndf = pd.read_csv("data/order_log.csv")\nclean = df["상품명"].str.strip().str.lower()\nans3_before = int(df["상품명"].nunique())\nans3_after = int(clean.nunique())\nans3_mouse = int((clean == "wireless mouse").sum())\n',
        "check": 'check("① 정리 전 종류 수", ans3_before, {a})\ncheck("② 정리 후 종류 수", ans3_after, {b})\ncheck("③ wireless mouse 주문 건수", ans3_mouse, {c})\n',
        "explain": "기본 5개 상품을 5가지 표기(원형·앞뒤 공백·소문자·대문자·앞 공백)로 섞어 두었습니다. 정리하면 5종류로 줄어듭니다.",
        "hints": [
            "첫 빈칸은 '앞뒤 공백 제거', 둘째 빈칸은 '소문자로 변환' 메서드입니다. 순서는 상관없습니다.",
            "첫 번째 빈칸은 `strip`, 두 번째 빈칸은 `lower`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 조건 결합과 날짜 계산
조건은 `&`(그리고)로 묶고 각각 괄호를 칩니다. 날짜 두 개를 빼면 `Timedelta`가 되고 `.days`가 일수입니다. 시간대는 `dt.hour`입니다.

```python
mask = s.str.startswith("B") & (d.dt.month == 4)
(d.max() - d.min()).days
```""",
        "title": "웹 주문의 4월 평균, 기간, 저녁 주문",
        "level": "상",
        "prompt": DATA_DESC + "\n- 주문번호가 `B`로 시작하면 웹 주문입니다.\n- ① 웹 주문 중 4월에 들어온 주문의 `금액` 평균을 구하시오. (결측은 제외하고 계산)  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림\n- ② 가장 늦은 주문과 가장 이른 주문의 시간 차이를 일(day) 단위로 구하시오.  \n  ☞ **【제출 형식】** 소수점 이하 버림한 정수(integer)\n- ③ 18시 이후(18시 포함)에 들어온 주문 건수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)",
        "stub": 'import pandas as pd\n\ndf = pd.read_csv("data/order_log.csv")\n# 사용자 코딩\nans4_b_apr = None   # ① 여기에 작성\nans4_days = None    # ② 여기에 작성\nans4_evening = None # ③ 여기에 작성\n',
        "solution": 'import pandas as pd\n\ndf = pd.read_csv("data/order_log.csv")\ndf["일시"] = pd.to_datetime(df["주문일시"])\nmask = df["주문번호"].str.startswith("B") & (df["일시"].dt.month == 4)\nans4_b_apr = round(df.loc[mask, "금액"].mean(), 2)\nans4_days = int((df["일시"].max() - df["일시"].min()).days)\nans4_evening = int((df["일시"].dt.hour >= 18).sum())\n',
        "check": 'check("① 웹 4월 주문 금액 평균", ans4_b_apr, {a})\ncheck("② 기간(일)", ans4_days, {b})\ncheck("③ 18시 이후 주문 건수", ans4_evening, {c})\n',
        "explain": "`str.startswith(\"B\")`와 `dt.month == 4`를 `&`로 묶어 행을 고릅니다. 금액에는 결측 5%(25행)가 있지만 `mean()`이 결측을 건너뜁니다. 기간은 `.days`가 소수점 이하를 버린 일수입니다.",
        "hints": [
            "먼저 `pd.to_datetime`으로 날짜형 컬럼을 만드세요. ①은 `str.startswith`와 `dt.month`를 `&`로 묶은 조건으로 행을 고른 뒤 `금액`의 평균, ②는 `max() - min()`의 `.days`, ③은 `dt.hour >= 18`의 합입니다.",
            "`mask = df['주문번호'].str.startswith('B') & (df['일시'].dt.month == 4)`, `round(df.loc[mask, '금액'].mean(), 2)`, `(df['일시'].max() - df['일시'].min()).days`, `(df['일시'].dt.hour >= 18).sum()`",
        ],
    },
]

# <EXP> (tools 스크립트가 정답 코드를 실행해 자동으로 채우는 기대값)
_EXP = [
    {'a': 87, 'b': 30.0},
    {'a': 199, 'b': 4},
    {'a': 25, 'b': 5, 'c': 97},
    {'a': 41409.68, 'b': 179, 'c': 136},
]
# </EXP>
for _p, _e in zip(PROBLEMS, _EXP):
    _p["check"] = _p["check"].format(**{k: repr(v) for k, v in _e.items()})
