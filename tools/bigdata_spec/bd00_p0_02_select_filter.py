"""pandas 입문 2: 선택·필터링·정렬 (창작 문제)"""
import re

import numpy as np
import pandas as pd

SLUG = "p0_02_select_filter"
TITLE = "pandas 입문 · 2. 행·열 선택, 필터링, 정렬"
INTRO = """\
**유형:** pandas 입문(작업형 준비) · **도구:** pandas
**진행 방식:**
1. 개념 설명을 읽고 **Instructions**(소문항)를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 사용자 코딩` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 문제마다 데이터를 새로 읽으므로 순서와 상관없이 풀 수 있습니다.

> 모든 데이터는 직접 만든 **가상 자료**입니다. **예상 시간:** 30분"""


def _mk(t):
    return {"solution": re.sub(r"«(.*?)»", r"\1", t), "stub": re.sub(r"«(.*?)»", "____", t)}


def generate(outdir):
    rng = np.random.default_rng(2002)
    n = 200
    cities = ["서울", "부산", "대구", "광주", "대전"]
    cat = ["가전", "식품", "의류", "도서"]
    df = pd.DataFrame(
        {
            "주문번호": np.arange(1001, 1001 + n),
            "도시": rng.choice(cities, n),
            "카테고리": rng.choice(cat, n),
            "수량": rng.integers(1, 11, n),
            "단가": rng.integers(5, 60, n) * 1000,
            "평점": np.round(rng.uniform(1, 5, n), 1),
        }
    )
    df["금액"] = df["수량"] * df["단가"]
    df.to_csv(outdir / "orders.csv", index=False, encoding="utf-8")


DATA_DESC = "제공된 데이터(orders.csv)는 가상의 온라인 쇼핑몰 주문 200건에 관한 자료이다."
HEAD = 'import pandas as pd\n\ndf = pd.read_csv("data/orders.csv")\n'

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 조건으로 행 거르기
조건식은 True/False Series를 만들고, `df[조건]`은 True인 행만 남깁니다. 개수는 `len()` 또는 `shape[0]`입니다.

```python
big = df[df["x"] >= 10]
len(big)
```""",
        "title": "단일 조건 필터링",
        "level": "하",
        "prompt": DATA_DESC + "\n- ① `도시`가 '서울'인 주문의 건수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)\n- ② `수량`이 8 이상인 주문의 `금액` 평균을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림",
        **_mk(HEAD + 'ans1_seoul = len(df[df["도시"] «==» "서울"])\nans1_mean = round(df[df["수량"] «>=» 8]["금액"].mean(), 1)\n'),
        "check": 'check("① 서울 주문 건수", ans1_seoul, {a})\ncheck("② 수량 8이상 금액 평균", ans1_mean, {b})\n',
        "explain": "같음은 `==`, 이상은 `>=`입니다. 필터링한 DataFrame에서 열을 골라 집계합니다.",
        "hints": [
            "첫 빈칸은 '같다'를 비교하는 연산자(등호 2개), 두 번째는 '이상'입니다.",
            "첫 번째 빈칸은 `==`, 두 번째 빈칸은 `>=`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 여러 조건 `&` `|` 와 `isin`
- 그리고: `&`, 또는: `|`, 각 조건은 **괄호**로 감쌉니다.
- 여러 값 중 하나인지: `isin([...])`
- 구간: `between(a, b)` (양 끝 포함)

```python
df[(df["a"] > 1) & (df["b"] < 5)]
df[df["c"].isin(["x", "y"])]
df[df["a"].between(3, 7)]
```""",
        "title": "복합 조건과 isin",
        "level": "중",
        "prompt": DATA_DESC + "\n- ① `카테고리`가 '가전'이고 `평점`이 4.0 이상인 주문 건수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)\n- ② `도시`가 '서울' 또는 '부산'인 주문 건수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)\n- ③ `수량`이 3 이상 6 이하인 주문 건수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)",
        **_mk(HEAD + 'ans2_a = len(df[(df["카테고리"] == "가전") «&» (df["평점"] >= 4.0)])\nans2_b = len(df[df["도시"].«isin»(["서울", "부산"])])\nans2_c = len(df[df["수량"].«between»(3, 6)])\n'),
        "check": 'check("① 가전 & 평점4.0이상", ans2_a, {a})\ncheck("② 서울 또는 부산", ans2_b, {b})\ncheck("③ 수량 3~6", ans2_c, {c})\n',
        "explain": "`&`는 조건 모두, `isin`은 목록 중 하나, `between`은 양 끝을 포함한 구간입니다.",
        "hints": [
            "①은 두 조건을 모두 만족해야 하므로 '그리고'를 뜻하는 기호, ②는 '목록 안에 있는지', ③은 '두 값 사이'를 뜻하는 메서드입니다.",
            "빈칸 순서대로 `&`, `isin`, `between`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 `loc`와 `iloc`
- `loc[행 조건, 열 이름]` : **이름/조건**으로 선택
- `iloc[행 위치, 열 위치]` : **위치(번호)**로 선택, 끝 위치는 포함하지 않음

```python
df.loc[df["a"] > 3, "b"].sum()   # a>3 행의 b 합
df.iloc[0, 2]                    # 첫 행, 세 번째 열
df.iloc[:5, 1].mean()            # 앞 5행, 두 번째 열
```""",
        "title": "loc와 iloc",
        "level": "중",
        "prompt": DATA_DESC + "\n- ① `loc`로 `도시`가 '대구'인 행의 `수량` 합계를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)\n- ② `iloc`로 앞에서부터 50행의 `금액` 평균을 구하시오. (`금액`은 7번째 열, 위치 6) (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림",
        **_mk(HEAD + 'ans3_sum = int(df.«loc»[df["도시"] == "대구", "수량"].sum())\nans3_mean = round(df.«iloc»[:50, 6].mean(), 1)\n'),
        "check": 'check("① 대구 수량 합", ans3_sum, {a})\ncheck("② 앞 50행 금액 평균", ans3_mean, {b})\n',
        "explain": "조건·이름을 쓰면 `loc`, 번호로 자르면 `iloc`입니다. `iloc[:50]`은 0~49번 행입니다.",
        "hints": [
            "조건과 열 이름으로 고르면 첫 번째 방식, 숫자 위치로 고르면 두 번째 방식입니다.",
            "첫 번째 빈칸은 `loc`, 두 번째 빈칸은 `iloc`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 정렬 `sort_values`와 상위 n개
`sort_values("열", ascending=False)`는 내림차순 정렬입니다. `head(n)`은 앞 n행, `nlargest(n, "열")`은 큰 값 n개 행입니다. 정렬 후에는 인덱스가 섞이므로 `iloc`/`head`로 꺼내세요.

```python
top = df.sort_values("x", ascending=False).head(3)
top["x"].sum()
```""",
        "title": "금액 상위 주문",
        "level": "중",
        "prompt": DATA_DESC + "\n- `금액` 기준 내림차순으로 정렬하시오.\n- ① 금액이 가장 큰 5건의 `금액` 합계를 구하시오. (빈칸 2개)  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 금액이 가장 큰 주문의 `주문번호`를 구하시오. (금액이 같으면 먼저 나온 행) (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)",
        **_mk(HEAD + 'srt = df.sort_values("금액", ascending=«False», kind="stable")\nans4_top5 = int(srt.«head»(5)["금액"].sum())\nans4_id = int(srt.iloc[«0»]["주문번호"])\n'),
        "check": 'check("① 상위 5건 금액 합", ans4_top5, {a})\ncheck("② 최고 금액 주문번호", ans4_id, {b})\n',
        "explain": "내림차순은 `ascending=False`입니다. 정렬 뒤 첫 행은 `iloc[0]`입니다. `kind=\"stable\"`로 동점 시 원래 순서를 유지합니다.",
        "hints": [
            "내림차순이면 ascending을 어떻게 지정할까요? 앞에서 5개를 꺼내는 메서드와, 첫 행의 위치 번호를 생각해보세요.",
            "빈칸 순서대로 `False`, `head`, `0`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 조건 + 열 선택 + 집계 한 번에
필터링한 뒤 `["열"]`로 한 열만 꺼내 집계하는 흐름이 가장 흔합니다. 비율은 `조건.mean()`으로도 구할 수 있습니다.

```python
df[df["a"] == "x"]["b"].max()
(df["b"] > 3).mean() * 100   # 3 초과 비율(%)
```""",
        "title": "조건부 집계",
        "level": "상",
        "prompt": DATA_DESC + "\n- ① `카테고리`가 '의류'인 주문 중 `평점`의 평균을 구하시오.  \n  ☞ **【제출 형식】** 소수 셋째 자리에서 반올림하여 둘째 자리까지\n- ② 전체 주문 중 `평점`이 4.5 이상인 주문의 비율(%)을 구하시오.  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림",
        "stub": HEAD + "\n# 사용자 코딩\n",
        "solution": HEAD + '\nans5_mean = round(df[df["카테고리"] == "의류"]["평점"].mean(), 2)\nans5_ratio = round((df["평점"] >= 4.5).mean() * 100, 1)\n',
        "check": 'check("① 의류 평점 평균", ans5_mean, {a})\ncheck("② 평점 4.5이상 비율(%)", ans5_ratio, {b})\n',
        "explain": "①은 필터링 후 열 집계, ②는 불리언 Series의 `mean()`이 비율입니다.",
        "hints": [
            "① 카테고리가 '의류'인 행만 거른 뒤 평점의 평균, ② `(조건).mean() * 100`을 떠올려보세요.",
            "① `df[df[\"카테고리\"] == \"의류\"][\"평점\"].mean()`, ② `(df[\"평점\"] >= 4.5).mean() * 100`",
        ],
    },
    {
        "concept": """\
---
## 🔹 여러 단계 결합
조건으로 거른 뒤 정렬하고 상위 n개를 뽑는 식으로 연결합니다. 필터링한 결과에 새 열을 만들 때는 `.copy()`로 복사본을 만들어 쓰면 경고가 없습니다.

```python
sub = df[df["a"] > 0].copy()
sub["r"] = sub["b"] / sub["c"]
sub.sort_values("r", ascending=False).head(3)
```""",
        "title": "필터링 후 정렬·집계",
        "level": "상",
        "prompt": DATA_DESC + "\n- ① `도시`가 '광주'인 주문 중 `금액`이 가장 큰 3건의 `금액` 평균을 구하시오.  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림\n- ② `카테고리`가 '식품'이거나 '도서'이면서 `수량`이 5 이상인 주문 중, `단가`가 가장 높은 주문의 `주문번호`를 구하시오. (`단가`가 같으면 `주문번호`가 작은 것)  \n  ☞ **【제출 형식】** 정수(integer)",
        "stub": HEAD + "\n# 사용자 코딩\n",
        "solution": HEAD + '\ngj = df[df["도시"] == "광주"]\nans6_top3 = round(gj.sort_values("금액", ascending=False).head(3)["금액"].mean(), 1)\n\nsub = df[df["카테고리"].isin(["식품", "도서"]) & (df["수량"] >= 5)]\nans6_id = int(sub.sort_values(["단가", "주문번호"], ascending=[False, True]).iloc[0]["주문번호"])\n',
        "check": 'check("① 광주 상위 3건 평균", ans6_top3, {a})\ncheck("② 조건 만족 최고 단가 주문번호", ans6_id, {b})\n',
        "explain": "②는 정렬 기준이 두 개이므로 `sort_values([...], ascending=[False, True])`로 지정합니다.",
        "hints": [
            "①은 광주 행 필터 → `금액` 내림차순 → 위 3개 → 평균. ②는 `isin`과 `&`로 거른 뒤 단가 내림차순, 주문번호 오름차순으로 정렬합니다.",
            "정렬 기준이 두 개일 때 `sort_values([\"단가\", \"주문번호\"], ascending=[False, True])`를 쓰고 `iloc[0]`을 꺼내세요.",
        ],
    },
]

# <EXP> (정답 코드를 실행해 자동으로 채우는 기대값)
_EXP = [
    {'a': 41, 'b': 292409.1},
    {'a': 6, 'b': 77, 'c': 74},
    {'a': 260, 'b': 158820.0},
    {'a': 2740000, 'b': 1010},
    {'a': 2.99, 'b': 15.0},
    {'a': 533333.3, 'b': 1074},
]
# </EXP>
for _p, _e in zip(PROBLEMS, _EXP):
    _p["check"] = _p["check"].format(**{k: repr(v) for k, v in _e.items()})
