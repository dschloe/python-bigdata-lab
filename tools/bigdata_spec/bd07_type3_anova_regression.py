"""작업형3: 분산분석·상관·단순회귀 (창작 문제)"""
import numpy as np
import pandas as pd

SLUG = "t3_02_anova_regression"
TITLE = "작업형3 · 2세트. 분산분석·상관·단순회귀"
INTRO = """\
**유형:** 작업형3 (통계 검정·회귀) · **도구:** pandas, scipy.stats  
**진행 방식:**
1. 문제의 **제공된 데이터**를 읽고 **Instructions**(소문항)를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 모든 검정의 유의수준은 **0.05**입니다.

> 모든 데이터는 직접 만든 **가상 자료**이며 실제 시험 문제가 아닙니다. **예상 시간:** 40분"""


def generate(outdir):
    rng = np.random.default_rng(707)
    grp = np.repeat(["A", "B", "C"], 30)
    mean = {"A": 12.0, "B": 14.0, "C": 13.5}
    growth = np.round(np.array([mean[g] for g in grp]) + rng.normal(0, 2.5, 90), 2)
    pd.DataFrame({"처리군": grp, "성장량": growth}).to_csv(outdir / "plant_growth.csv", index=False, encoding="utf-8")

    n = 60
    ad = np.round(rng.uniform(10, 200, n), 1)
    sales = np.round(300 + 4.2 * ad + rng.normal(0, 60, n), 1)
    pd.DataFrame({"광고비": ad, "매출": sales}).to_csv(outdir / "ad_sales.csv", index=False, encoding="utf-8")


DATA_DESC1 = "제공된 데이터(plant_growth.csv)는 가상의 비료 3종(A, B, C)을 준 식물 90개체의 성장량(cm)에 관한 자료이다."
DATA_DESC2 = "제공된 데이터(ad_sales.csv)는 가상의 가게 60곳의 광고비(만원)와 매출(만원)에 관한 자료이다."

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 그룹별 평균 비교
`groupby(...)["v"].mean()`은 그룹 이름을 인덱스로 하는 Series입니다. `idxmax()`는 가장 큰 그룹의 이름을 돌려줍니다.

```python
df.groupby("g")["v"].mean().idxmax()
```""",
        "title": "평균 성장량이 가장 큰 비료",
        "level": "하",
        "prompt": DATA_DESC1 + "\n- ① 처리군별 `성장량`의 평균 중 가장 큰 처리군의 이름을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 문자열(string)",
        "stub": 'import pandas as pd\nfrom scipy import stats\n\ndf = pd.read_csv("data/plant_growth.csv")\nans1_best = df.groupby("처리군")["성장량"].____().idxmax()\n',
        "solution": 'import pandas as pd\nfrom scipy import stats\n\ndf = pd.read_csv("data/plant_growth.csv")\nans1_best = df.groupby("처리군")["성장량"].mean().idxmax()\n',
        "check": 'check("① 평균 성장량이 가장 큰 처리군", ans1_best, {a})\n',
        "explain": "처리군별 평균을 구한 뒤 `idxmax()`로 이름을 얻습니다. 이 차이가 통계적으로 의미 있는지는 다음 문제의 분산분석으로 확인합니다.",
        "hints": [
            "그룹별 '평균'을 구하는 집계 메서드 이름은?",
            "빈칸에는 `mean`을 쓰세요.",
        ],
    },
    {
        "concept": """\
---
## 🔹 일원분산분석(ANOVA)
세 집단 이상의 평균이 모두 같은지 검정합니다. `stats.f_oneway(그룹1, 그룹2, 그룹3)`. 그룹별 값을 리스트로 만든 뒤 `*`로 풀어서 넣을 수 있습니다.

```python
groups = [g["v"].values for _, g in df.groupby("g")]
res = stats.f_oneway(*groups)
res.statistic, res.pvalue
```""",
        "title": "비료별 성장량 분산분석",
        "level": "중",
        "prompt": DATA_DESC1 + "\n- 귀무가설: 세 처리군의 성장량 평균은 모두 같다. 일원분산분석을 하시오. (빈칸 1개)\n- ① F 통계량을 구하시오.  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림\n- ② p-value를 구하시오.  \n  ☞ **【제출 형식】** 소수 넷째 자리까지 반올림",
        "stub": 'groups = [g["성장량"].values for _, g in df.groupby("처리군")]\nres = stats.f_oneway(*____)\nans2_F = round(res.statistic, 3)\nans2_p = round(res.pvalue, 4)\n',
        "solution": 'groups = [g["성장량"].values for _, g in df.groupby("처리군")]\nres = stats.f_oneway(*groups)\nans2_F = round(res.statistic, 3)\nans2_p = round(res.pvalue, 4)\n',
        "check": 'check("① F 통계량", ans2_F, {a})\ncheck("② p-value", ans2_p, {b})\n',
        "explain": "A군 평균을 낮게(12) 만들었기 때문에 세 평균이 모두 같다는 귀무가설은 기각됩니다. 어느 군끼리 다른지는 사후검정이 필요합니다(이 문제에서는 생략).",
        "hints": [
            "`f_oneway`에는 그룹별 데이터를 각각 인자로 줍니다. 위에서 리스트로 만든 변수가 있습니다.",
            "빈칸에는 `groups`를 쓰세요. (`*groups`는 리스트를 풀어서 넘깁니다)",
        ],
    },
    {
        "concept": """\
---
## 🔹 피어슨 상관분석
두 수치형 변수의 선형 관계를 봅니다. `stats.pearsonr(x, y)`는 상관계수 `r`과 p-value를 돌려줍니다. p-value < 0.05면 "상관이 0"이라는 귀무가설을 기각합니다.

```python
r, p = stats.pearsonr(df["x"], df["y"])
```""",
        "title": "광고비와 매출의 상관",
        "level": "중",
        "prompt": DATA_DESC2 + "\n- 귀무가설: 광고비와 매출의 모상관계수는 0이다. 피어슨 상관분석을 하시오. (빈칸 1개)\n- ① 상관계수를 구하시오.  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림\n- ② 유의수준 0.05에서 귀무가설을 기각하는지 구하시오.  \n  ☞ **【제출 형식】** True/False",
        "stub": 'ad = pd.read_csv("data/ad_sales.csv")\nr, p = stats.pearsonr(ad["____"], ad["매출"])\nans3_r = round(r, 3)\nans3_sig = bool(p < 0.05)\n',
        "solution": 'ad = pd.read_csv("data/ad_sales.csv")\nr, p = stats.pearsonr(ad["광고비"], ad["매출"])\nans3_r = round(r, 3)\nans3_sig = bool(p < 0.05)\n',
        "check": 'check("① 상관계수", ans3_r, {a})\ncheck("② 귀무가설 기각", ans3_sig, {b})\n',
        "explain": "광고비가 늘면 매출이 늘도록(기울기 약 4.2) 만든 데이터라서 강한 양의 상관이 나옵니다.",
        "hints": [
            "상관을 구할 두 변수 중 매출의 짝은 문제 설명에 나온 다른 변수입니다.",
            "빈칸에는 `광고비`를 쓰세요.",
        ],
    },
    {
        "concept": """\
---
## 🔹 단순선형회귀 `linregress`
`stats.linregress(x, y)`는 `slope`(기울기), `intercept`(절편), `rvalue`(상관계수), `pvalue` 등을 돌려줍니다. 결정계수는 `rvalue ** 2`, 예측값은 `slope * x + intercept`입니다.

```python
res = stats.linregress(x, y)
res.slope * 100 + res.intercept   # x=100일 때 예측
res.rvalue ** 2                   # 결정계수
```""",
        "title": "광고비로 매출 예측하기",
        "level": "상",
        "prompt": DATA_DESC2 + "\n- `광고비`를 독립변수, `매출`을 종속변수로 하는 단순선형회귀를 하시오. (처음부터 직접 작성)\n- ① 회귀계수(기울기)를 구하시오.  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림\n- ② 광고비가 100만원일 때의 예측 매출을 구하시오.  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림\n- ③ 결정계수(R²)를 구하시오.  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림",
        "stub": 'ad = pd.read_csv("data/ad_sales.csv")\n# 사용자 코딩\nans4_slope = None  # ① 여기에 작성\nans4_pred = None   # ② 여기에 작성\nans4_r2 = None     # ③ 여기에 작성\n',
        "solution": 'ad = pd.read_csv("data/ad_sales.csv")\nreg = stats.linregress(ad["광고비"], ad["매출"])\nans4_slope = round(reg.slope, 3)\nans4_pred = round(reg.slope * 100 + reg.intercept, 1)\nans4_r2 = round(reg.rvalue ** 2, 3)\n',
        "check": 'check("① 기울기", ans4_slope, {a})\ncheck("② 광고비 100일 때 예측 매출", ans4_pred, {b})\ncheck("③ 결정계수 R²", ans4_r2, {c})\n',
        "explain": "데이터는 매출 = 300 + 4.2×광고비 + 잡음으로 만들었습니다. 추정 기울기는 4.2 근처, 광고비 100일 때 예측은 720 근처이며 R²는 잡음 크기에 따라 정해집니다.",
        "hints": [
            "`stats.linregress(독립변수, 종속변수)`의 반환값에서 `slope`, `intercept`, `rvalue`를 꺼내 쓰세요.",
            "예측은 `reg.slope * 100 + reg.intercept`, 결정계수는 `reg.rvalue ** 2`입니다.",
        ],
    },
]

# <EXP> (tools 스크립트가 정답 코드를 실행해 자동으로 채우는 기대값)
_EXP = [
    {'a': 'B'},
    {'a': 4.962, 'b': 0.0091},
    {'a': 0.966, 'b': True},
    {'a': 4.211, 'b': 722.9, 'c': 0.934},
]
# </EXP>
for _p, _e in zip(PROBLEMS, _EXP):
    _p["check"] = _p["check"].format(**{k: repr(v) for k, v in _e.items()})
