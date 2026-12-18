"""pandas 트랙 6: 종합 과제 - 가상 온라인 서점 주문 분석 (창작 문제, 가상 자료)"""
import re

import numpy as np
import pandas as pd

SLUG = "pd06_project"
TITLE = "6. 종합 과제"
INTRO = """\
**목표:** 가상 온라인 서점의 주문 자료 하나로 **읽기 → 정리(중복·결측·형 변환) → 병합 → 파생변수 → 그룹 집계 → 피벗 → 시계열 요약 → 최종 지표**까지 분석의 전 과정을 이어서 해 봅니다.
**유형:** pandas 트랙 · **도구:** pandas
**진행 방식:**
1. 개념 설명을 읽고 **Instructions**(소문항)를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 직접 작성` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 문제마다 데이터를 새로 읽으므로 순서와 상관없이 풀 수 있습니다.

> 문제는 앞 단계의 결과를 이어 씁니다. 그래서 각 문제의 코드 맨 위에는 **앞 문제까지 한 정리**가 완성된 상태로 들어 있습니다. 그 부분은 그대로 두고 아래만 채우세요.
> 모든 데이터는 직접 만든 **가상 자료**입니다. 중복 주문, 빠진 값, 쉼표가 들어간 가격, 목록에 없는 도서가 일부러 들어 있습니다.

**예상 시간:** 50분"""


def _mk(t):
    return {"solution": re.sub(r"«(.*?)»", r"\1", t), "stub": re.sub(r"«(.*?)»", "____", t)}


def generate(outdir):
    rng = np.random.default_rng(3606)
    fields = ["소설", "경제", "과학", "자기계발", "어린이"]
    nb = 24
    prices = rng.integers(90, 321, nb) * 100
    pd.DataFrame(
        {
            "도서ID": [f"B{i:02d}" for i in range(1, nb + 1)],
            "분야": [fields[i % 5] for i in range(nb)],
            "정가": [f"{p:,}" for p in prices],
        }
    ).to_csv(outdir / "books.csv", index=False, encoding="utf-8")

    n = 300
    days = np.sort(rng.integers(0, 181, n))
    book_ids = rng.choice([f"B{i:02d}" for i in range(1, nb + 1)], n).astype(object)
    book_ids[rng.choice(n, 4, replace=False)] = "B25"
    qty = rng.choice([1, 1, 1, 2, 2, 3], n).astype(float)
    qty[rng.choice(n, 12, replace=False)] = np.nan
    disc = rng.choice([0.0, 0.0, 0.1, 0.2], n)
    disc[rng.choice(n, 10, replace=False)] = np.nan
    orders = pd.DataFrame(
        {
            "주문번호": [f"O{i:04d}" for i in range(1, n + 1)],
            "주문일": (pd.Timestamp("2026-01-01") + pd.to_timedelta(days, unit="D")).strftime("%Y-%m-%d"),
            "회원ID": [f"M{k:03d}" for k in rng.integers(1, 91, n)],
            "도서ID": book_ids,
            "수량": qty,
            "할인율": disc,
        }
    )
    dup = orders.iloc[np.sort(rng.choice(n, 14, replace=False))]
    orders = pd.concat([orders, dup]).sort_values("주문번호", kind="stable").reset_index(drop=True)
    orders.to_csv(outdir / "orders.csv", index=False, encoding="utf-8")


DATA_DESC = "제공된 데이터(orders.csv)는 가상의 온라인 서점 2026년 1~6월 주문 기록(`주문번호`·`주문일`·`회원ID`·`도서ID`·`수량`·`할인율`), (books.csv)는 도서 24종의 `분야`·`정가`에 관한 자료이다."
HEAD = 'import pandas as pd\n\norders = pd.read_csv("data/orders.csv")\nbooks = pd.read_csv("data/books.csv")\n'
CLEAN = (
    'orders = orders.drop_duplicates(subset="주문번호").reset_index(drop=True)\n'
    'orders["수량"] = orders["수량"].fillna(1).astype(int)\n'
    'orders["할인율"] = orders["할인율"].fillna(0)\n'
    'orders["주문일"] = pd.to_datetime(orders["주문일"])\n'
)
MERGE = 'books["정가"] = books["정가"].str.replace(",", "").astype(int)\nm = pd.merge(orders, books, on="도서ID", how="inner")\n'
DERIVE = 'm["주문액"] = m["정가"] * m["수량"]\nm["결제금액"] = (m["주문액"] * (1 - m["할인율"])).round(0)\nm["월"] = m["주문일"].dt.month\n'


def _prep(*parts):
    return HEAD + "\n# ── 앞 문제까지의 정리 (그대로 실행) ──\n" + "".join(parts) + "# ──────────────────────────────\n\n"


PROBLEMS = [
    {
        "concept": """\
---
## 🔹 1단계, 읽고 훑어보기
분석은 고치기 전에 **상태를 재는 것**부터 시작합니다. 행·열 수, 열마다 빠진 값, 같은 주문이 두 번 들어갔는지를 먼저 셉니다.

```python
df.shape                              # (행 수, 열 수)
df.isna().sum()                       # 열별 결측 개수
df.duplicated(subset="id").sum()      # id가 앞에서 이미 나온 행 수
```
`subset`을 주면 그 열만 같아도 중복으로 봅니다. 주문번호처럼 **하나뿐이어야 하는 열**로 중복을 세는 것이 실무에서 더 안전합니다.""",
        "title": "주문 자료 첫 점검",
        "level": "하",
        "prompt": DATA_DESC + "\n- ① `orders`의 (행 수, 열 수)를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 튜플\n- ② `수량`의 결측 개수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ③ `주문번호`가 앞에서 이미 나온 중복 행의 수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)",
        **_mk(HEAD + '\nans1_shape = orders.«shape»\nans1_na = int(orders["수량"].isna().sum())\nans1_dup = int(orders.«duplicated»(subset="주문번호").sum())\n'),
        "check": 'check("① orders 모양", ans1_shape, (314, 6))\ncheck("② 수량 결측 개수", ans1_na, 13)\ncheck("③ 주문번호 중복 행 수", ans1_dup, 14)\n',
        "explain": "주문번호는 O0001~O0300의 300개인데 행은 그보다 많습니다. 그 차이가 ③의 중복 행 수와 같다면 같은 주문이 두 번 저장된 것입니다. 중복 행에도 결측이 복사되어 있을 수 있으니, 결측 개수는 중복을 지운 뒤 다시 달라질 수 있습니다.",
        "hints": [
            "(행 수, 열 수)를 주는 속성(괄호 없음)과, 앞에서 이미 나온 행인지 True/False로 알려 주는 메서드입니다.",
            "빈칸은 차례로 `shape`, `duplicated`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 2단계, 정리: 중복 → 결측 → 형 변환
정리 순서도 중요합니다. **중복을 먼저 지워야** 결측 개수와 합계가 부풀지 않습니다.

```python
df = df.drop_duplicates(subset="id").reset_index(drop=True)
df["q"] = df["q"].fillna(1).astype(int)    # 빠진 수량은 1개로 본다
df["d"] = pd.to_datetime(df["d"])
```
결측을 무엇으로 채울지는 **자료의 뜻**으로 정합니다. 수량이 빠진 주문은 1권, 할인율이 빠진 주문은 할인 없음(0)으로 보는 식입니다. `reset_index(drop=True)`는 지운 행 때문에 듬성듬성해진 인덱스를 0부터 다시 매깁니다.""",
        "title": "중복 지우고 빈칸 채우기",
        "level": "하",
        "prompt": DATA_DESC + "\n- `주문번호` 기준으로 중복을 지우고 인덱스를 다시 매기시오. (빈칸 1개)\n- `수량`의 결측은 1로 채워 정수로, `할인율`의 결측은 0으로 채우시오. (빈칸 1개)\n- `주문일`을 날짜형으로 바꾸시오. (빈칸 1개)\n- ① 정리 후 행 수, ② `수량` 합계, ③ 가장 늦은 주문일(`YYYY-MM-DD` 문자열)을 구하시오.  \n  ☞ **【제출 형식】** ①② 정수(integer), ③ 문자열",
        **_mk(HEAD + '\norders = orders.«drop_duplicates»(subset="주문번호").reset_index(drop=True)\norders["수량"] = orders["수량"].«fillna»(1).astype(int)\norders["할인율"] = orders["할인율"].fillna(0)\norders["주문일"] = pd.«to_datetime»(orders["주문일"])\nans2_rows = len(orders)\nans2_qty = int(orders["수량"].sum())\nans2_last = orders["주문일"].max().strftime("%Y-%m-%d")\n'),
        "check": 'check("① 정리 후 행 수", ans2_rows, 300)\ncheck("② 수량 합계", ans2_qty, 497)\ncheck("③ 가장 늦은 주문일", ans2_last, "2026-06-30")\n',
        "explain": "중복을 지우면 주문 300건만 남습니다. 수량 결측을 1로 채운 뒤 `astype(int)`를 해야 정수형이 됩니다(결측이 남아 있으면 정수로 바꿀 수 없습니다). 날짜형으로 바꿔 두면 `max()`가 문자열 비교가 아니라 **날짜 비교**로 가장 늦은 날을 찾습니다.",
        "hints": [
            "중복 행을 지우는 메서드, 결측을 채우는 메서드, 문자열을 날짜형으로 바꾸는 pandas 함수입니다.",
            "빈칸은 차례로 `drop_duplicates`, `fillna`, `to_datetime`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 3단계, 쉼표 가격을 숫자로, 그리고 병합
`"15,800"`처럼 쉼표가 들어간 값은 문자열이라 계산할 수 없습니다. 쉼표를 지운 뒤 정수로 바꿉니다.

```python
s = pd.Series(["1,200", "980"])
s.str.replace(",", "").astype(int)        # [1200, 980]
```
병합할 때 `how="left"`는 왼쪽 표의 행을 모두 남기고, 짝이 없는 칸은 `NaN`입니다. `how="inner"`는 **양쪽에 모두 있는 키만** 남깁니다. 먼저 left로 '짝 없는 주문'이 몇 건인지 확인하고, 분석에는 inner를 쓰는 방식이 흔합니다.""",
        "title": "가격 숫자로 바꾸고 도서 정보 붙이기",
        "level": "중",
        "prompt": DATA_DESC + "\n- `books`의 `정가`에서 쉼표를 지우고 정수로 바꾸시오. (빈칸 2개)\n- ① `orders`에 `books`를 `도서ID`로 왼쪽 기준 병합했을 때 `분야`가 비어 있는(목록에 없는 도서) 주문 수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 양쪽에 모두 있는 주문만 남긴 병합 결과 `m`의 행 수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)\n- ③ 가장 비싼 도서의 정가를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)",
        **_mk(_prep(CLEAN) + 'books["정가"] = books["정가"].str.«replace»(",", "").astype(«int»)\nleft = pd.«merge»(orders, books, on="도서ID", how="left")\nans3_missing = int(left["분야"].isna().sum())\nm = pd.merge(orders, books, on="도서ID", how="«inner»")\nans3_rows = len(m)\nans3_max_price = int(books["정가"].max())\n'),
        "check": 'check("① 목록에 없는 도서 주문 수", ans3_missing, 4)\ncheck("② inner 병합 행 수", ans3_rows, 296)\ncheck("③ 최고 정가", ans3_max_price, 30900)\n',
        "explain": "`B25`는 주문에는 있지만 도서 목록에는 없는 ID입니다. left 병합에서는 그 주문들의 `분야`·`정가`가 `NaN`이 되고, inner 병합에서는 아예 빠집니다. 그래서 ②의 행 수는 정리 후 주문 수에서 ①을 뺀 값입니다. 쉼표를 지우지 않고 `max()`를 하면 문자열 비교가 되어 예를 들어 `\"9,800\"`이 `\"31,200\"`보다 크다고 나오는 함정이 있습니다.",
        "hints": [
            "문자열 안의 글자를 바꾸는 `.str` 메서드, 정수 자료형 이름, 두 표를 합치는 함수, 양쪽에 모두 있는 키만 남기는 `how` 값입니다.",
            "빈칸은 차례로 `replace`, `int`, `merge`, `inner`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 4단계, 파생변수: 계산 규칙을 열로 남기기
분석에 쓸 값을 **새 열**로 만들어 두면 다음 단계가 단순해집니다. 열끼리의 사칙연산은 행마다 한꺼번에 계산됩니다.

```python
df["amount"] = df["price"] * df["qty"]
df["paid"] = (df["amount"] * (1 - df["rate"])).round(0)
df["month"] = df["date"].dt.month
(df["rate"] > 0).mean()        # True 비율 = 할인 주문의 비율
```
불리언 Series의 `mean()`은 **True의 비율**입니다. 100을 곱하면 %입니다.""",
        "title": "결제금액과 할인 비율",
        "level": "중",
        "prompt": DATA_DESC + "\n- `m`에 `주문액`(정가 × 수량), `결제금액`(주문액 × (1 − 할인율), 원 단위 반올림), `월`(주문일의 월) 열을 만드시오. (빈칸 3개)\n- ① `결제금액`의 합계(총매출)를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 할인을 받은(할인율 > 0) 주문의 비율(%)을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림",
        **_mk(_prep(CLEAN, MERGE) + 'm["주문액"] = m["정가"] * m["«수량»"]\nm["결제금액"] = (m["주문액"] * (1 - m["할인율"])).«round»(0)\nm["월"] = m["주문일"].dt.«month»\nans4_total = int(m["결제금액"].sum())\nans4_disc = round(float((m["할인율"] > 0).«mean»() * 100), 1)\n'),
        "check": 'check("① 총매출", ans4_total, 8396360)\ncheck("② 할인 주문 비율(%)", ans4_disc, 49.3)\n',
        "explain": "할인율이 0.1이면 결제금액은 주문액의 90%입니다. 정가가 100원 단위라 반올림해도 값이 바뀌지 않지만, 금액을 다룰 때는 소수점 찌꺼기(예: `28440.000000000004`)를 없애려고 반올림해 두는 습관이 좋습니다. 할인율 결측을 0으로 채웠으므로 그 주문들은 '할인 없음'으로 세어집니다.",
        "hints": [
            "정가에 곱할 열 이름, 반올림 메서드, 날짜에서 월을 꺼내는 `.dt` 속성, True 비율을 구하는 집계 메서드입니다.",
            "빈칸은 차례로 `수량`, `round`, `month`, `mean`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 5단계, 그룹 집계: 어디서 팔렸고 누가 샀나
`groupby` 뒤에 `sort_values(ascending=False)`를 붙이면 1위가 맨 앞에 옵니다. `index[0]`이 1위의 이름, `iloc[0]`이 1위의 값입니다.

```python
g = df.groupby("cat")["v"].sum().sort_values(ascending=False)
g.index[0], g.iloc[0]
cnt = df.groupby("user")["order"].count()
(cnt >= 2).mean()          # 두 번 이상 주문한 회원의 비율
```""",
        "title": "분야별 매출과 재구매 회원",
        "level": "중",
        "prompt": DATA_DESC + "\n- ① 분야별 `결제금액` 합계가 가장 큰 분야의 이름과 그 합계를 구하시오. (빈칸 2개)  \n  ☞ **【제출 형식】** 분야는 문자열, 합계는 정수(integer)\n- ② 병합 결과 `m`에서 회원별 주문 건수를 세어, 2건 이상 주문한 회원의 비율(%)을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림\n- ③ 회원 한 명이 가장 많이 주문한 건수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)",
        **_mk(_prep(CLEAN, MERGE, DERIVE) + 'by_field = m.«groupby»("분야")["결제금액"].sum().«sort_values»(ascending=False)\nans5_top = by_field.index[0]\nans5_top_amt = int(by_field.iloc[0])\nper_member = m.groupby("회원ID")["주문번호"].«count»()\nans5_repeat = round(float((per_member >= 2).mean() * 100), 1)\nans5_most = int(per_member.max())\n'),
        "check": 'check("① 매출 1위 분야", ans5_top, "소설")\ncheck("① 1위 분야 매출", ans5_top_amt, 2500740)\ncheck("② 재구매 회원 비율(%)", ans5_repeat, 89.7)\ncheck("③ 최다 주문 건수", ans5_most, 9)\n',
        "explain": "분야별 합계를 큰 순서로 정렬해 첫 행을 읽었습니다. `idxmax()`·`max()`로도 같은 답을 얻을 수 있습니다. ②의 분모는 **주문한 적 있는 회원 수**입니다. 회원 명부 전체가 아니라 주문 자료에 나타난 회원만 세었다는 점을 보고서에 함께 적어야 오해가 없습니다.",
        "hints": [
            "범주별로 묶는 메서드, 값 기준으로 정렬하는 메서드, 묶음마다 개수를 세는 집계 메서드입니다.",
            "빈칸은 차례로 `groupby`, `sort_values`, `count`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 6단계, 피벗: 분야 × 월 한 장 표
`pivot_table`로 두 기준을 행과 열에 펼치면 보고서용 표가 됩니다. 표의 `sum()`은 **열별 합계**(여기서는 월별 합계)입니다.

```python
pt = df.pivot_table(index="cat", columns="month", values="v", aggfunc="sum", fill_value=0)
pt.loc["A", 3]          # A 범주의 3월 값
pt.sum().idxmax()       # 합계가 가장 큰 열(월)
```""",
        "title": "분야별 월 매출표",
        "level": "중",
        "prompt": DATA_DESC + "\n- 행은 `분야`, 열은 `월`, 값은 `결제금액` 합계인 피벗 표 `pt`를 만드시오. 빈 칸은 0입니다. (빈칸 2개)\n- ① `pt`의 모양을 구하시오.  \n  ☞ **【제출 형식】** 튜플\n- ② '과학' 분야의 3월 매출을 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ③ 모든 분야를 합친 매출이 가장 큰 월(1~6 정수)을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)",
        **_mk(_prep(CLEAN, MERGE, DERIVE) + 'pt = m.«pivot_table»(index="분야", columns="«월»", values="결제금액", aggfunc="sum", fill_value=0)\nans6_shape = pt.shape\nans6_cell = int(pt.loc["과학", 3])\nans6_best = int(pt.sum().«idxmax»())\n'),
        "check": 'check("① pt 모양", ans6_shape, (5, 6))\ncheck("② 과학 3월 매출", ans6_cell, 345840)\ncheck("③ 매출 최대 월", ans6_best, 4)\n',
        "explain": "분야 5개 × 월 6개라 모양은 `(5, 6)`입니다. 열 이름이 정수 월이므로 `pt.loc[\"과학\", 3]`처럼 숫자 3으로 꺼냅니다(문자열 `\"3\"`이 아님). `pt.sum()`은 열마다 더한 월별 총매출이고, `idxmax()`가 그중 가장 큰 월을 돌려줍니다.",
        "hints": [
            "피벗 표를 만드는 메서드, 열로 펼칠 기준 열(`월`), 최댓값의 인덱스(라벨)를 주는 메서드입니다.",
            "빈칸은 차례로 `pivot_table`, `월`, `idxmax`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 7단계, 시계열 요약과 최종 지표
날짜를 인덱스로 세우면 `resample`로 주·월 단위 흐름을 볼 수 있습니다. 마지막에는 숫자 몇 개로 '그래서 어떤가'를 말합니다.

```python
ts = df.set_index("date")["v"]
ts.resample("W").sum()                 # 주별 합계(라벨은 그 주 일요일)
ts.resample("MS").sum().pct_change()   # 전월 대비 변화율
top = df.groupby("user")["v"].sum().sort_values(ascending=False).head(10)
top.sum() / df["v"].sum()              # 상위 10명이 차지하는 비중
```""",
        "title": "주별·월별 흐름과 상위 고객 비중",
        "level": "상",
        "prompt": DATA_DESC + "\n- ① `주문일`을 인덱스로 한 `결제금액`의 주별(`\"W\"`) 합계에서 합계가 가장 큰 주의 라벨(그 주 일요일)을 `YYYY-MM-DD` 문자열로 구하시오.  \n  ☞ **【제출 형식】** 문자열\n- ② 월별(`\"MS\"`) 합계의 전월 대비 증가율(%) 중 6월 값을 구하시오.  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림\n- ③ 회원별 `결제금액` 합계 상위 10명이 총매출에서 차지하는 비중(%)을 구하시오.  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림",
        "stub": _prep(CLEAN, MERGE, DERIVE) + "# 직접 작성\n",
        "solution": _prep(CLEAN, MERGE, DERIVE) + 'ts = m.set_index("주문일")["결제금액"]\nweekly = ts.resample("W").sum()\nans7_week = weekly.idxmax().strftime("%Y-%m-%d")\n\nmonthly = ts.resample("MS").sum()\ngrowth = monthly.pct_change() * 100\nans7_june = round(float(growth.loc["2026-06-01"]), 2)\n\ntop10 = m.groupby("회원ID")["결제금액"].sum().sort_values(ascending=False).head(10)\nans7_share = round(float(top10.sum() / m["결제금액"].sum() * 100), 1)\n',
        "check": 'check("① 매출 최대 주", ans7_week, "2026-04-12")\ncheck("② 6월 전월 대비 증가율(%)", ans7_june, 20.92)\ncheck("③ 상위 10명 매출 비중(%)", ans7_share, 26.1)\n',
        "explain": "① `set_index(\"주문일\")`로 날짜 인덱스를 세운 뒤 `resample(\"W\")`로 묶었습니다. 같은 날 주문이 여러 건이어도 인덱스가 겹치는 것은 문제가 되지 않습니다. ② `\"MS\"` 라벨은 그달 1일이므로 6월은 `\"2026-06-01\"`로 꺼냅니다. ③ 주문한 회원 87명 중 10명(약 11%)이 매출의 몇 %를 내는지 보면, 매출이 소수 고객에게 쏠렸는지 판단할 수 있습니다. 이 세 숫자가 이번 분석의 요약 지표입니다.",
        "hints": [
            "① `m.set_index(\"주문일\")[\"결제금액\"].resample(\"W\").sum()`의 `idxmax()`. ② `resample(\"MS\").sum().pct_change() * 100`에서 `.loc[\"2026-06-01\"]`. ③ `groupby(\"회원ID\")` 합계를 내림차순 정렬해 `head(10)`.",
            "`ts = m.set_index(\"주문일\")[\"결제금액\"]`; ① `ts.resample(\"W\").sum().idxmax().strftime(\"%Y-%m-%d\")` ② `round(float((ts.resample(\"MS\").sum().pct_change() * 100).loc[\"2026-06-01\"]), 2)` ③ `top10 = m.groupby(\"회원ID\")[\"결제금액\"].sum().sort_values(ascending=False).head(10)`; `round(float(top10.sum() / m[\"결제금액\"].sum() * 100), 1)`",
        ],
    },
]
