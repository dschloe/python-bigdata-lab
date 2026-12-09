"""작업형1: 정렬·순위·누적합·이동평균 (창작 문제)"""
import numpy as np
import pandas as pd

SLUG = "t1_05_sort_cumulative"
TITLE = "작업형1 · 5세트. 정렬·순위·누적합·이동평균"
INTRO = """\
**유형:** 작업형1 (데이터 전처리·집계) · **도구:** pandas
**진행 방식:**
1. 문제의 **제공된 데이터**를 읽고 **Instructions**(소문항)를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 사용자 코딩` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 실제 시험은 구한 값을 답안 제출 페이지에 입력합니다.

> 모든 데이터는 직접 만든 **가상 자료**이며 실제 시험 문제가 아닙니다.
> 행은 일부러 섞여 있고 `매출`에는 결측치(4%)가 있습니다. **예상 시간:** 30분"""


def generate(outdir):
    rng = np.random.default_rng(909)
    days = 100
    dates = pd.date_range("2026-01-01", periods=days, freq="D").strftime("%Y-%m-%d")
    ranges = {"A": (50000, 250000), "B": (40000, 200000), "C": (60000, 300000)}
    frames = []
    for branch, (lo, hi) in ranges.items():
        # 지점 안에서 매출이 겹치지 않도록(순위 동점 방지) 100개를 중복 없이 뽑는다
        sales = rng.choice(np.arange(lo, hi, 100), days, replace=False)
        frames.append(pd.DataFrame({"지점": branch, "일자": dates, "매출": sales.astype(float)}))
    df = pd.concat(frames, ignore_index=True)
    df = df.sample(frac=1, random_state=909).reset_index(drop=True)
    # 결측: 매출 4%(12행)
    df.loc[rng.choice(len(df), 12, replace=False), "매출"] = np.nan
    df.to_csv(outdir / "sales_daily.csv", index=False, encoding="utf-8")


DATA_DESC = "제공된 데이터(sales_daily.csv)는 가상의 매장 3곳(A, B, C)의 일별 매출에 관한 자료이다. 행의 순서는 섞여 있다."

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 정렬과 상위 n개 `sort_values`, `head`
`sort_values(컬럼, ascending=False)`는 큰 값부터 정렬합니다(결측은 맨 뒤). `head(n)`은 앞의 n개 행입니다.

```python
df.sort_values("x", ascending=False).head(3)["x"].sum()   # 상위 3개의 합
df.sort_values("x").head(3)["x"].mean()                   # 하위 3개의 평균
```""",
        "title": "매출 상위 5건 합계와 하위 3건 평균",
        "level": "하",
        "prompt": DATA_DESC + "\n- ① `매출`이 큰 순서로 상위 5건의 매출 합계를 구하시오. (빈칸 2개)  \n  ☞ **【제출 형식】** 정수(integer)\n- ② `매출`이 작은 순서로 하위 3건의 매출 평균을 구하시오. (결측은 제외하고 정렬됨)  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림",
        "stub": 'import pandas as pd\n\ndf = pd.read_csv("data/sales_daily.csv")\nans1_top5 = int(df.sort_values("매출", ascending=____).head(____)["매출"].sum())\nans1_low3 = round(df.sort_values("매출").head(3)["매출"].mean(), 1)\n',
        "solution": 'import pandas as pd\n\ndf = pd.read_csv("data/sales_daily.csv")\nans1_top5 = int(df.sort_values("매출", ascending=False).head(5)["매출"].sum())\nans1_low3 = round(df.sort_values("매출").head(3)["매출"].mean(), 1)\n',
        "check": 'check("① 상위 5건 매출 합계", ans1_top5, {a})\ncheck("② 하위 3건 매출 평균", ans1_low3, {b})\n',
        "explain": "큰 순서는 `ascending=False`입니다. 결측(12행, 4%)은 정렬에서 맨 뒤로 가므로 하위 3건에 섞이지 않습니다.",
        "hints": [
            "큰 값부터 정렬하려면 `ascending`에 참거짓 중 무엇을 줘야 할까요? 상위 '5건'은 `head`에 몇을 넣을까요?",
            "첫 번째 빈칸은 `False`, 두 번째 빈칸은 `5`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 순위 `rank`
`rank(method="min", ascending=False)`는 큰 값이 1위가 되고, 동점이면 가장 낮은 순위를 함께 줍니다. 그룹별 순위는 `groupby(...)[...].rank(...)`입니다. 결측은 순위가 `NaN`입니다.

```python
df["전체순위"] = df["x"].rank(method="min", ascending=False)
df["그룹순위"] = df.groupby("g")["x"].rank(method="min", ascending=False)
```""",
        "title": "전체 순위와 지점별 순위",
        "level": "중",
        "prompt": DATA_DESC + "\n- `전체순위`: 전체 행에서 `매출`이 큰 순서(1위가 최대), `지점순위`: 지점 안에서 `매출`이 큰 순서로 매깁니다. 동점은 `method=\"min\"`입니다. (빈칸 2개)\n- ① `전체순위`가 10위 이내인 행 중 지점이 `C`인 행의 개수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 지점 `B`에서 `지점순위`가 3위인 행의 `매출`을 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)",
        "stub": 'import pandas as pd\n\ndf = pd.read_csv("data/sales_daily.csv")\ndf["전체순위"] = df["매출"].rank(method="____", ascending=False)\ndf["지점순위"] = df.groupby("지점")["매출"].rank(method="min", ascending=False)\nans2_c_top10 = int(((df["전체순위"] <= 10) & (df["지점"] == "____")).sum())\nans2_b3 = int(df.loc[(df["지점"] == "B") & (df["지점순위"] == 3), "매출"].iloc[0])\n',
        "solution": 'import pandas as pd\n\ndf = pd.read_csv("data/sales_daily.csv")\ndf["전체순위"] = df["매출"].rank(method="min", ascending=False)\ndf["지점순위"] = df.groupby("지점")["매출"].rank(method="min", ascending=False)\nans2_c_top10 = int(((df["전체순위"] <= 10) & (df["지점"] == "C")).sum())\nans2_b3 = int(df.loc[(df["지점"] == "B") & (df["지점순위"] == 3), "매출"].iloc[0])\n',
        "check": 'check("① 전체 10위 이내 중 C 지점 행 수", ans2_c_top10, {a})\ncheck("② B 지점 3위의 매출", ans2_b3, {b})\n',
        "explain": "C 지점의 매출 범위가 가장 높아 전체 상위권에 많이 들어갑니다. 지점별 순위는 `groupby` 뒤에 `rank`를 붙입니다. 이 데이터는 지점 안에서 매출이 겹치지 않게 만들어 동점이 없습니다.",
        "hints": [
            "동점이면 가장 낮은 순위(작은 숫자)를 함께 주는 `method`는 무엇일까요? 두 번째 빈칸은 지점 이름(문자열)입니다.",
            "첫 번째 빈칸은 `\"min\"`을 쓸 때의 `min`, 두 번째 빈칸은 `C`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 누적합 `cumsum`
`cumsum()`은 앞에서부터 더해 가는 누적합입니다. 결측이 있으면 그 자리 이후 계산이 흔들리므로 `fillna(0)`으로 먼저 채웁니다. 누적하기 전에 **시간순 정렬**이 필수입니다.

```python
a = df[df["g"] == "A"].sort_values("일자").copy()
a["누적"] = a["x"].fillna(0).cumsum()
```""",
        "title": "A 지점 누적 매출",
        "level": "중",
        "prompt": DATA_DESC + "\n- 지점 `A`의 행만 골라 `일자` 오름차순으로 정렬한 `a`를 만들고, 결측은 0으로 대체한 뒤 누적합 `누적`을 구합니다. (빈칸 2개)\n- ① 마지막 날의 누적 매출을 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 누적 매출이 처음으로 5,000,000 이상이 되는 날은 일자 오름차순으로 몇 번째 날인지 구하시오. (1부터 셉니다)  \n  ☞ **【제출 형식】** 정수(integer)",
        "stub": 'import pandas as pd\n\ndf = pd.read_csv("data/sales_daily.csv")\na = df[df["지점"] == "A"].sort_values("일자").copy()\na["누적"] = a["매출"].fillna(____).____()\nans3_final = int(a["누적"].iloc[-1])\nans3_day = int((a["누적"] < 5000000).sum()) + 1\n',
        "solution": 'import pandas as pd\n\ndf = pd.read_csv("data/sales_daily.csv")\na = df[df["지점"] == "A"].sort_values("일자").copy()\na["누적"] = a["매출"].fillna(0).cumsum()\nans3_final = int(a["누적"].iloc[-1])\nans3_day = int((a["누적"] < 5000000).sum()) + 1\n',
        "check": 'check("① 마지막 날 누적 매출", ans3_final, {a})\ncheck("② 500만 원 이상이 되는 날(번째)", ans3_day, {b})\n',
        "explain": "누적합은 단조 증가하므로 '5,000,000 미만인 날의 수 + 1'이 처음 넘는 날의 순번입니다. A 지점 100일 중 결측이 있으면 0으로 대체해 그날은 더하지 않은 셈입니다.",
        "hints": [
            "결측을 대체할 값은 '더해도 영향이 없는 수'이고, 앞에서부터 더해 가는 함수는 `cumsum`입니다.",
            "첫 번째 빈칸은 `0`, 두 번째 빈칸은 `cumsum`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 이동평균 `rolling`과 증감 `diff`
`rolling(7).mean()`은 최근 7개의 평균(처음 6개는 계산 불가 → `NaN`)입니다. `diff()`는 바로 앞 행과의 차이입니다. 둘 다 **정렬된 상태**에서 계산해야 의미가 있습니다.

```python
b["이평"] = b["x"].rolling(3).mean()
b["x"].diff().max()   # 전일 대비 최대 증가
```""",
        "title": "B 지점 7일 이동평균",
        "level": "상",
        "prompt": DATA_DESC + "\n- 지점 `B`의 행만 골라 `일자` 오름차순으로 정렬하고, `매출`의 결측은 0으로 대체합니다.\n- ① `매출`의 7일 이동평균(`rolling(7)`)의 최댓값을 구하시오.  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림\n- ② 7일 이동평균이 처음으로 계산되는 날(7번째 날)의 이동평균을 구하시오.  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림\n- ③ `매출`의 전일 대비 증가액(`diff`)의 최댓값을 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)",
        "stub": 'import pandas as pd\n\ndf = pd.read_csv("data/sales_daily.csv")\n# 사용자 코딩\nans4_ma_max = None    # ① 여기에 작성\nans4_ma_first = None  # ② 여기에 작성\nans4_diff_max = None  # ③ 여기에 작성\n',
        "solution": 'import pandas as pd\n\ndf = pd.read_csv("data/sales_daily.csv")\nb = df[df["지점"] == "B"].sort_values("일자").copy()\nb["매출"] = b["매출"].fillna(0)\nma = b["매출"].rolling(7).mean()\nans4_ma_max = round(ma.max(), 1)\nans4_ma_first = round(ma.dropna().iloc[0], 1)\nans4_diff_max = int(b["매출"].diff().max())\n',
        "check": 'check("① 7일 이동평균 최댓값", ans4_ma_max, {a})\ncheck("② 첫 이동평균", ans4_ma_first, {b})\ncheck("③ 전일 대비 최대 증가액", ans4_diff_max, {c})\n',
        "explain": "처음 6일은 이동평균이 `NaN`이라 `dropna()` 뒤 첫 값이 7번째 날입니다. 결측을 0으로 바꾼 것이 평균을 낮추므로 결측 처리 방법에 따라 값이 달라진다는 점을 기억하세요.",
        "hints": [
            "정렬 → 결측을 0으로 대체 → `rolling(7).mean()` 순서입니다. ②는 `NaN`을 뺀 첫 값, ③은 `diff()`의 `max()`입니다.",
            "`b = df[df['지점']=='B'].sort_values('일자').copy()`, `b['매출'] = b['매출'].fillna(0)`, `ma = b['매출'].rolling(7).mean()` 다음 `ma.max()`, `ma.dropna().iloc[0]`, `b['매출'].diff().max()`",
        ],
    },
]

# <EXP> (tools 스크립트가 정답 코드를 실행해 자동으로 채우는 기대값)
_EXP = [
    {'a': 1421900, 'b': 40633.3},
    {'a': 10, 'b': 195200},
    {'a': 13567100, 'b': 35},
    {'a': 156957.1, 'b': 107700.0, 'c': 146800},
]
# </EXP>
for _p, _e in zip(PROBLEMS, _EXP):
    _p["check"] = _p["check"].format(**{k: repr(v) for k, v in _e.items()})
