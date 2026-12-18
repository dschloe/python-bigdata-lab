"""pandas 트랙 3: 피벗과 재구조화 (창작 문제)"""
import re

import numpy as np
import pandas as pd

SLUG = "pd03_reshape"
TITLE = "3. 피벗과 재구조화"
INTRO = """\
**목표:** 같은 자료를 **넓은 표(wide)**와 **긴 표(long)**로 오가며 보는 법을 익힙니다. `melt`·`pivot`·`pivot_table`·`unstack`/`stack`·`crosstab`·`concat`을 씁니다.
**진행 방식:**
1. 개념 설명을 읽고 **Instructions**(소문항)를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 사용자 코딩` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 문제마다 데이터를 새로 읽으므로 순서와 상관없이 풀 수 있습니다.

> 모든 데이터는 직접 만든 **가상 자료**입니다. **예상 시간:** 40분"""


def _mk(t):
    return {"solution": re.sub(r"«(.*?)»", r"\1", t), "stub": re.sub(r"«(.*?)»", "____", t)}


def generate(outdir):
    rng = np.random.default_rng(3303)

    # 1) 넓은 표: 연도·지점별 1~6월 회원 수
    gyms = ["가람점", "나루점", "다솜점", "라온점", "마루점", "바다점"]
    rows = []
    for year, scale in ((2023, 1.0), (2024, 1.12)):
        for g in gyms:
            base = rng.integers(120, 260)
            row = {"연도": year, "지점": g}
            for m in range(1, 7):
                row[f"{m}월"] = int(base * scale + rng.integers(-25, 40) + (m in (1, 3)) * rng.integers(10, 40))
            rows.append(row)
    pd.DataFrame(rows).to_csv(outdir / "members_wide.csv", index=False, encoding="utf-8")

    # 2) 긴 표: 매점 판매 기록
    n = 240
    shop = pd.DataFrame(
        {
            "지점": rng.choice(gyms, n),
            "품목": rng.choice(["단백질바", "이온음료", "생수", "수건대여"], n, p=[0.3, 0.3, 0.25, 0.15]),
            "요일구분": rng.choice(["평일", "주말"], n, p=[0.65, 0.35]),
            "결제수단": rng.choice(["카드", "간편결제", "현금"], n, p=[0.5, 0.35, 0.15]),
            "판매량": rng.integers(1, 13, n),
        }
    )
    shop.to_csv(outdir / "shop_log.csv", index=False, encoding="utf-8")


DATA_DESC = "제공된 데이터 중 (members_wide.csv)는 가상의 체육관 체인 6개 지점의 2023·2024년 1~6월 회원 수(한 행 = 연도·지점, 월마다 열 하나), (shop_log.csv)는 같은 체인 매점의 판매 기록 240건이다."
HEAD = 'import pandas as pd\n\nwide = pd.read_csv("data/members_wide.csv")\nshop = pd.read_csv("data/shop_log.csv")\n'

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 넓은 표와 긴 표, 그리고 `melt`
같은 내용을 두 모양으로 담을 수 있습니다.

| 넓은 표 (wide) | 긴 표 (long) |
|---|---|
| 한 행에 여러 측정값 (월마다 열) | 한 행에 측정값 **하나** (월은 값으로) |
| 사람이 읽기 좋음 | `groupby`·그래프·필터에 좋음 |

`melt`는 wide → long입니다. 그대로 둘 열은 `id_vars`, 열 이름이 들어갈 새 열은 `var_name`, 값이 들어갈 새 열은 `value_name`입니다.

```python
w = pd.DataFrame({"반": ["A", "B"], "1차": [70, 80], "2차": [75, 90]})
long = w.melt(id_vars="반", var_name="시험", value_name="점수")
long.shape   # (4, 3)  ← 2행 × 시험 2개
```""",
        "title": "넓은 표를 긴 표로",
        "level": "하",
        "prompt": DATA_DESC + "\n- `wide`를 `연도`·`지점`은 그대로 두고, 월 열을 `월`, 값을 `회원수`라는 열로 내린 긴 표 `long`을 만드시오. (빈칸 2개)\n- ① `long`의 (행 수, 열 수)를 구하시오.  \n  ☞ **【제출 형식】** 튜플 `(행, 열)`\n- ② `long`의 `회원수` 합계를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ③ `long`의 열 이름 목록을 구하시오.  \n  ☞ **【제출 형식】** 리스트(list)",
        **_mk(HEAD + 'long = wide.«melt»(id_vars=["연도", "지점"], var_name=«"월"», value_name="회원수")\nans1_shape = long.shape\nans1_sum = int(long["회원수"].sum())\nans1_cols = list(long.columns)\n'),
        "check": 'check("① long (행, 열)", ans1_shape, {a})\ncheck("② 회원수 합계", ans1_sum, {b})\ncheck("③ long 열 목록", ans1_cols, {c})\n',
        "explain": "12행(연도 2 × 지점 6) × 월 6개 = 72행이 되고, 열은 `연도`·`지점`·`월`·`회원수` 4개입니다. 모양만 바뀌었을 뿐 값은 그대로라서 합계는 wide의 월 열 전체 합과 같습니다.",
        "hints": [
            "wide → long으로 녹이는 메서드 이름, 그리고 월 이름이 들어갈 새 열의 이름(따옴표 포함)입니다.",
            "빈칸 순서대로 `melt`, `\"월\"`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 `pivot`: 긴 표를 다시 넓게
`pivot(index=행, columns=열, values=값)`은 long → wide입니다. **(행, 열) 조합마다 값이 딱 하나**여야 하며, 겹치면 `ValueError`가 납니다(그때는 다음 문제의 `pivot_table`을 씁니다).

```python
long = pd.DataFrame({"반": ["A", "A", "B", "B"],
                     "시험": ["1차", "2차", "1차", "2차"],
                     "점수": [70, 75, 80, 90]})
w = long.pivot(index="반", columns="시험", values="점수")
w.loc["B", "2차"]   # 90
```
결과의 열은 이름 순으로 정렬됩니다. 글자 순이라 '10월'은 '2월'보다 앞에 옵니다.""",
        "title": "2024년만 다시 넓게",
        "level": "하",
        "prompt": DATA_DESC + "\n- `wide`를 긴 표 `long`으로 바꾼 뒤(코드 제공), 2024년 행만 골라 행은 `지점`, 열은 `월`, 값은 `회원수`인 넓은 표 `w24`를 만드시오. (빈칸 2개)\n- ① `w24`의 (행 수, 열 수)를 구하시오.  \n  ☞ **【제출 형식】** 튜플 `(행, 열)`\n- ② '다솜점'의 3월 회원 수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)",
        **_mk(HEAD + 'long = wide.melt(id_vars=["연도", "지점"], var_name="월", value_name="회원수")\nl24 = long[long["연도"] == 2024]\nw24 = l24.«pivot»(index=«"지점"», columns="월", values="회원수")\nans2_shape = w24.shape\nans2_cell = int(w24.loc["다솜점", "3월"])\n'),
        "check": 'check("① w24 (행, 열)", ans2_shape, {a})\ncheck("② 다솜점 3월", ans2_cell, {b})\n',
        "explain": "2024년만 고르면 (지점, 월) 조합이 하나씩이라 `pivot`이 됩니다. 연도를 거르지 않으면 조합마다 값이 두 개(2023·2024)라 `pivot`은 오류를 냅니다.",
        "hints": [
            "long → wide로 펼치는 메서드(집계 없이), 그리고 행으로 쓸 열 이름(따옴표 포함)입니다.",
            "빈칸 순서대로 `pivot`, `\"지점\"`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 `pivot_table`과 합계 행·열 `margins`
조합마다 값이 여러 개면 `pivot_table`이 `aggfunc`로 **집계**하며 펼칩니다. `margins=True`를 주면 맨 아래 행과 맨 오른쪽 열에 전체 집계가 붙고, 그 이름은 `margins_name`으로 정합니다.

```python
pt = df.pivot_table(index="반", columns="과목", values="점수",
                    aggfunc="sum", fill_value=0,
                    margins=True, margins_name="합계")
pt.loc["합계", "합계"]   # 전체 합
pt.loc["A", "합계"]      # A반 모든 과목 합
```""",
        "title": "지점 × 품목 판매량 표",
        "level": "중",
        "prompt": DATA_DESC + "\n- `shop`으로 행은 `지점`, 열은 `품목`, 값은 `판매량`의 합계인 피벗 표 `pt`를 만들되, 없는 조합은 0, 합계 행·열을 `합계`라는 이름으로 붙이시오. (빈칸 2개)\n- ① `pt`의 전체 합계(오른쪽 아래 칸)를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ② '라온점'의 전체 판매량(합계 열)을 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ③ 합계 행에서 판매량이 가장 많은 품목을 구하시오. (`합계` 열 제외)  \n  ☞ **【제출 형식】** 문자열(str)",
        **_mk(HEAD + 'pt = shop.«pivot_table»(index="지점", columns="품목", values="판매량",\n                     aggfunc=«"sum"», fill_value=0, margins=True, margins_name="합계")\nans3_total = int(pt.loc["합계", "합계"])\nans3_raon = int(pt.loc["라온점", "합계"])\nans3_item = str(pt.loc["합계"].drop("합계").idxmax())\n'),
        "check": 'check("① 전체 합계", ans3_total, {a})\ncheck("② 라온점 합계", ans3_raon, {b})\ncheck("③ 최다 판매 품목", ans3_item, {c})\n',
        "explain": "`margins=True`가 붙인 `합계` 행은 품목별 합, `합계` 열은 지점별 합입니다. ③은 `합계` 행에서 `합계` 칸을 `drop`으로 빼고 `idxmax()`로 가장 큰 품목 이름을 꺼냅니다.",
        "hints": [
            "집계하면서 펼치는 메서드 이름, 그리고 합계를 뜻하는 `aggfunc` 값(따옴표 포함)입니다.",
            "빈칸 순서대로 `pivot_table`, `\"sum\"`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 `unstack`과 `stack`
`groupby`에 열을 두 개 주면 인덱스가 두 겹(MultiIndex)인 Series가 나옵니다.

- `unstack()` : 안쪽 인덱스를 **열로 올림** (long → wide)
- `stack()` : 열을 **안쪽 인덱스로 내림** (wide → long)

```python
s = df.groupby(["반", "성별"])["점수"].sum()   # 인덱스: (반, 성별)
t = s.unstack(fill_value=0)                    # 행: 반, 열: 성별
back = t.stack()                               # 다시 (반, 성별) 인덱스
```
`fill_value=0`으로 빈 조합을 0으로 채워 두면 pandas 버전과 상관없이 `stack` 결과가 (행 × 열)개가 됩니다. pandas 2.x는 NaN 칸을 지우고, 3.0은 남깁니다.""",
        "title": "평일과 주말 나란히 보기",
        "level": "중",
        "prompt": DATA_DESC + "\n- `shop`을 `지점`·`요일구분`으로 묶어 `판매량` 합계 Series `s`를 만들고, `요일구분`을 열로 올린 표 `t`를 만드시오. (빈 조합은 0) (빈칸 1개)\n- ① 주말 판매량이 평일 판매량의 절반(0.5배) 이상인 지점 수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 평일 판매량이 가장 많은 지점을 구하시오.  \n  ☞ **【제출 형식】** 문자열(str)\n- ③ `t`를 다시 내린 `back`의 길이를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)",
        **_mk(HEAD + 's = shop.groupby(["지점", "요일구분"])["판매량"].sum()\nt = s.«unstack»(fill_value=0)\nans4_weekend = int((t["주말"] >= t["평일"] * 0.5).sum())\nans4_top = str(t["평일"].idxmax())\nback = t.«stack»()\nans4_len = len(back)\n'),
        "check": 'check("① 주말 ≥ 평일의 절반인 지점 수", ans4_weekend, {a})\ncheck("② 평일 최다 지점", ans4_top, {b})\ncheck("③ stack 후 길이", ans4_len, {c})\n',
        "explain": "`unstack`으로 평일·주말이 나란한 열이 되면 두 열을 바로 비교할 수 있습니다. `stack`으로 내리면 지점 6 × 요일구분 2 = 12행으로 돌아갑니다.",
        "hints": [
            "안쪽 인덱스를 열로 올리는 메서드와, 열을 인덱스로 내리는 메서드입니다. 이름이 서로 반대말입니다.",
            "빈칸 순서대로 `unstack`, `stack`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 `crosstab`의 비율 `normalize`
`pd.crosstab(행, 열)`은 두 범주의 **건수** 표입니다. `normalize`로 비율 표를 만들 수 있습니다.

- `normalize="index"` : 각 **행**의 합이 1 (행 안에서의 비율)
- `normalize="columns"` : 각 **열**의 합이 1
- `margins=True` : 합계 행·열(`All`) 추가

```python
ct = pd.crosstab(df["반"], df["동아리"], normalize="index")
ct.loc["A", "밴드"]   # A반 학생 중 밴드 비율
```""",
        "title": "지점별 결제수단 비율",
        "level": "중",
        "prompt": DATA_DESC + "\n- `shop`의 `지점`(행) × `결제수단`(열) 건수 교차표 `cnt`(합계 행·열 포함)와, 지점마다 행 합이 1이 되는 비율 표 `ratio`를 만드시오. (빈칸 2개)\n- ① `cnt`의 전체 건수(`All` 행·`All` 열)를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ② '가람점'의 `현금` 비율을 구하시오.  \n  ☞ **【제출 형식】** 소수 넷째 자리에서 반올림하여 셋째 자리까지\n- ③ `간편결제` 비율이 가장 높은 지점을 구하시오.  \n  ☞ **【제출 형식】** 문자열(str)",
        **_mk(HEAD + 'cnt = pd.crosstab(shop["지점"], shop["결제수단"], «margins»=True)\nratio = pd.crosstab(shop["지점"], shop["결제수단"], normalize=«"index"»)\nans5_all = int(cnt.loc["All", "All"])\nans5_cash = round(float(ratio.loc["가람점", "현금"]), 3)\nans5_top = str(ratio["간편결제"].idxmax())\n'),
        "check": 'check("① 전체 건수", ans5_all, {a})\ncheck("② 가람점 현금 비율", ans5_cash, {b})\ncheck("③ 간편결제 비율 최고 지점", ans5_top, {c})\n',
        "explain": "건수가 많은 지점이 간편결제 '건수'도 많기 쉽습니다. 지점끼리 공정하게 비교하려면 `normalize=\"index\"`로 지점 안의 비율을 봐야 합니다.",
        "hints": [
            "합계 행·열을 붙이는 옵션 이름, 그리고 행마다 합이 1이 되게 하는 `normalize` 값(따옴표 포함)입니다.",
            "빈칸 순서대로 `margins`, `\"index\"`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 `concat`: 표 이어 붙이기
`pd.concat([a, b])`는 표를 **위아래로**(행 추가) 붙입니다. 열은 **이름으로 맞춰** 붙고, 한쪽에만 있는 열은 다른 쪽 칸이 NaN이 됩니다. `ignore_index=True`로 행 번호를 0부터 다시 매깁니다. `axis=1`이면 옆으로 붙입니다.

```python
a = pd.DataFrame({"x": [1, 2], "y": [3, 4]})
b = pd.DataFrame({"y": [5], "z": [6]})
c = pd.concat([a, b], ignore_index=True)
c.shape          # (3, 3)  열: x, y, z
c.isna().sum().sum()   # 3  (b에 없는 x, a에 없는 z)
```
`merge`가 **키로 옆에 붙이기**라면, `concat`은 **같은 모양끼리 쌓기**입니다.""",
        "title": "새 지점 행 이어 붙이기",
        "level": "중",
        "prompt": DATA_DESC + "\n- 2024년 4월에 문을 연 '사랑점'의 기록 `new`(코드 제공, 4~6월 열만 있음)를 `wide` 아래에 붙여 `allw`를 만드시오. 행 번호는 새로 매기시오. (빈칸 2개)\n- ① `allw`의 (행 수, 열 수)를 구하시오.  \n  ☞ **【제출 형식】** 튜플 `(행, 열)`\n- ② `allw` 전체의 결측 칸 수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ③ `allw`에서 2024년 6월 회원 수의 합계를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)",
        **_mk(HEAD + 'new = pd.DataFrame({"연도": [2024], "지점": ["사랑점"], "4월": [95], "5월": [130], "6월": [158]})\nallw = pd.«concat»([wide, new], ignore_index=«True»)\nans6_shape = allw.shape\nans6_na = int(allw.isna().sum().sum())\nans6_jun = int(allw.loc[allw["연도"] == 2024, "6월"].sum())\n'),
        "check": 'check("① allw (행, 열)", ans6_shape, {a})\ncheck("② 결측 칸 수", ans6_na, {b})\ncheck("③ 2024년 6월 합계", ans6_jun, {c})\n',
        "explain": "`new`에는 1~3월 열이 없으므로 붙인 뒤 그 3칸이 NaN이 됩니다. 열 수는 그대로 8개이고 행은 13개가 됩니다.",
        "hints": [
            "표를 이어 붙이는 pandas 함수 이름, 그리고 행 번호를 새로 매기게 하는 값입니다.",
            "빈칸 순서대로 `concat`, `True`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 모양을 바꿔 가며 질문에 답하기
질문에 따라 편한 모양이 다릅니다. "연도끼리 비교"는 연도가 **열**로 나란한 표가 편합니다.

```python
long = wide.melt(id_vars=["연도", "지점"], var_name="월", value_name="v")
by = long.pivot_table(index="월", columns="연도", values="v", aggfunc="sum")
by["증가율"] = (by[2024] / by[2023] - 1) * 100
```
`melt` → `pivot_table` 두 단계로, 넓은 표의 '월 × 지점'을 '월 × 연도'로 바꿨습니다.""",
        "title": "월별 회원 증가율",
        "level": "상",
        "prompt": DATA_DESC + "\n- `wide`를 긴 표로 바꾼 뒤, 행은 `월`, 열은 `연도`, 값은 6개 지점 `회원수`의 합계인 표를 만드시오.\n- ① 2024년 1~6월 전체 회원 수 합계를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 월별 증가율(%) = (2024년 합계 ÷ 2023년 합계 − 1) × 100 이 가장 큰 월(예: `'3월'`)을 구하시오.  \n  ☞ **【제출 형식】** 문자열(str)\n- ③ 그 월의 증가율을 구하시오.  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림\n- ④ 2023년 대비 2024년에 6개월 회원 수 합계가 줄어든 지점 수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)",
        "stub": HEAD + "\n# 사용자 코딩\n",
        "solution": HEAD + '\nlong = wide.melt(id_vars=["연도", "지점"], var_name="월", value_name="회원수")\nby_month = long.pivot_table(index="월", columns="연도", values="회원수", aggfunc="sum")\nans7_total24 = int(by_month[2024].sum())\nrate = ((by_month[2024] / by_month[2023] - 1) * 100).sort_values(ascending=False, kind="stable")\nans7_month = str(rate.index[0])\nans7_rate = round(float(rate.iloc[0]), 2)\n\nby_gym = long.pivot_table(index="지점", columns="연도", values="회원수", aggfunc="sum")\nans7_down = int((by_gym[2024] < by_gym[2023]).sum())\n',
        "check": 'check("① 2024년 합계", ans7_total24, {a})\ncheck("② 증가율 최고 월", ans7_month, {b})\ncheck("③ 그 월의 증가율", ans7_rate, {c})\ncheck("④ 감소 지점 수", ans7_down, {d})\n',
        "explain": "`melt`로 월을 값으로 내린 뒤 `pivot_table`의 `columns=\"연도\"`로 두 해를 나란히 놓으면 나눗셈 한 줄로 증가율이 나옵니다. ④는 같은 긴 표를 `index=\"지점\"`으로 다시 펼치면 됩니다. 연도 열 이름은 숫자 `2024`(정수)라서 `by_month[2024]`로 꺼냅니다.",
        "hints": [
            "`wide.melt(id_vars=[\"연도\", \"지점\"], var_name=\"월\", value_name=\"회원수\")` 다음 `pivot_table(index=\"월\", columns=\"연도\", values=\"회원수\", aggfunc=\"sum\")`. ②③은 증가율 Series를 내림차순 정렬해 첫 값을 봅니다.",
            "`rate = ((by_month[2024] / by_month[2023] - 1) * 100).sort_values(ascending=False)` → ② `rate.index[0]`, ③ `round(float(rate.iloc[0]), 2)`, ④ `by_gym = long.pivot_table(index=\"지점\", columns=\"연도\", values=\"회원수\", aggfunc=\"sum\")` 후 `(by_gym[2024] < by_gym[2023]).sum()`",
        ],
    },
]

# <EXP> (정답 코드를 실행해 자동으로 채우는 기대값)
_EXP = [
    {'a': (72, 4), 'b': 15402, 'c': ['연도', '지점', '월', '회원수']},
    {'a': (6, 6), 'b': 186},
    {'a': 1579, 'b': 273, 'c': '이온음료'},
    {'a': 2, 'b': '바다점', 'c': 12},
    {'a': 240, 'b': 0.222, 'c': '나루점'},
    {'a': (13, 8), 'b': 3, 'c': 1476},
    {'a': 7931, 'b': '6월', 'c': 13.62, 'd': 4},
]
# </EXP>
for _p, _e in zip(PROBLEMS, _EXP):
    _p["check"] = _p["check"].format(**{k: repr(v) for k, v in _e.items()})
