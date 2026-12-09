"""작업형3: 상관분석과 비율 검정 (창작 문제)"""
import numpy as np
import pandas as pd

SLUG = "t3_04_correlation_proportion"
TITLE = "작업형3 · 4세트. 상관분석과 비율 검정"
INTRO = """\
**유형:** 작업형3 (통계 검정) · **도구:** pandas, numpy, scipy.stats
**진행 방식:**
1. 문제의 **제공된 데이터**를 읽고 **Instructions**(소문항)를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 모든 검정의 유의수준은 **0.05**입니다.

> 모든 데이터는 직접 만든 **가상 자료**이며 실제 시험 문제가 아닙니다. **예상 시간:** 40분"""


def generate(outdir):
    rng = np.random.default_rng(1212)
    n = 80
    ad = np.round(rng.uniform(50, 300, n), 1)
    visit = np.round(200 + 3.2 * ad + rng.normal(0, 150, n)).astype(int)
    sales = np.round(1000 + 0.9 * ad * 10 + 0.02 * visit * 100 + rng.normal(0, 400, n), 1)
    sat = np.clip(np.round(2.5 + (visit - visit.mean()) / visit.std() * 0.8 + rng.normal(0, 0.9, n)), 1, 5).astype(int)
    pd.DataFrame({"광고비": ad, "방문자수": visit, "매출": sales, "만족도": sat}).to_csv(
        outdir / "shop.csv", index=False, encoding="utf-8"
    )

    # 웹페이지 A/B 테스트: 구매 여부(0/1)
    na, nb = 400, 400
    a = rng.binomial(1, 0.10, na)
    b = rng.binomial(1, 0.15, nb)
    pd.DataFrame({"시안": ["A"] * na + ["B"] * nb, "구매": np.concatenate([a, b])}).to_csv(
        outdir / "ab_test.csv", index=False, encoding="utf-8"
    )


DATA_DESC1 = "제공된 데이터(shop.csv)는 가상의 온라인 매장 80곳의 광고비(만원), 방문자수, 매출(만원), 만족도(1~5점)에 관한 자료이다."
DATA_DESC2 = "제공된 데이터(ab_test.csv)는 가상의 웹페이지 두 시안(A, B)에 각각 400명씩 노출하고 구매 여부(1=구매, 0=미구매)를 기록한 자료이다."

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 피어슨 상관분석
두 연속형 변수의 **선형 관계**의 세기를 -1~1로 나타냅니다. `stats.pearsonr(x, y)`는 상관계수(`statistic`)와 \"상관이 0\"이라는 귀무가설의 p-value(`pvalue`)를 돌려줍니다.

```python
res = stats.pearsonr(x, y)
res.statistic, res.pvalue
```""",
        "title": "광고비와 매출의 상관",
        "level": "하",
        "prompt": DATA_DESC1 + "\n- ① `광고비`와 `매출`의 피어슨 상관계수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림\n- ② 상관계수가 0이라는 귀무가설을 검정했을 때의 p-value를 구하시오. (매우 작으면 0.0000)  \n  ☞ **【제출 형식】** 소수 넷째 자리까지 반올림",
        "stub": 'import pandas as pd\nfrom scipy import stats\n\ndf = pd.read_csv("data/shop.csv")\nres = stats.____(df["광고비"], df["매출"])\nans1_r = round(res.statistic, 3)\nans1_p = round(res.pvalue, 4)\n',
        "solution": 'import pandas as pd\nfrom scipy import stats\n\ndf = pd.read_csv("data/shop.csv")\nres = stats.pearsonr(df["광고비"], df["매출"])\nans1_r = round(res.statistic, 3)\nans1_p = round(res.pvalue, 4)\n',
        "check": 'check("① 피어슨 상관계수", ans1_r, {a})\ncheck("② p-value", ans1_p, {b})\n',
        "explain": "광고비가 늘면 매출이 늘도록 만든 데이터라 양의 상관이 나옵니다. p-value가 0.05보다 작으면 모상관계수가 0이 아니라고 결론 냅니다.",
        "hints": [
            "피어슨 상관계수와 p-value를 함께 돌려주는 scipy.stats 함수입니다. `df.corr()`와 달리 p-value도 줍니다.",
            "빈칸에는 `pearsonr`를 쓰세요.",
        ],
    },
    {
        "concept": """\
---
## 🔹 스피어만·켄달 순위상관
값 자체가 아니라 **순위**로 관계를 봅니다. 순서형 변수(만족도 1~5점)나 이상치가 있을 때 피어슨 대신 씁니다.

```python
stats.spearmanr(x, y)    # 스피어만
stats.kendalltau(x, y)   # 켄달
```""",
        "title": "방문자수와 만족도의 순위상관",
        "level": "중",
        "prompt": DATA_DESC1 + "\n- ① `방문자수`와 `만족도`의 스피어만 상관계수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림\n- ② 스피어만 상관검정의 p-value를 구하시오.  \n  ☞ **【제출 형식】** 소수 넷째 자리까지 반올림\n- ③ `방문자수`와 `만족도`의 켄달 상관계수를 구하시오.  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림",
        "stub": 'import pandas as pd\nfrom scipy import stats\n\ndf = pd.read_csv("data/shop.csv")\nsp = stats.____(df["방문자수"], df["만족도"])\nkd = stats.kendalltau(df["방문자수"], df["만족도"])\nans2_rho = round(sp.statistic, 3)\nans2_p = round(sp.pvalue, 4)\nans2_tau = round(kd.statistic, 3)\n',
        "solution": 'import pandas as pd\nfrom scipy import stats\n\ndf = pd.read_csv("data/shop.csv")\nsp = stats.spearmanr(df["방문자수"], df["만족도"])\nkd = stats.kendalltau(df["방문자수"], df["만족도"])\nans2_rho = round(sp.statistic, 3)\nans2_p = round(sp.pvalue, 4)\nans2_tau = round(kd.statistic, 3)\n',
        "check": 'check("① 스피어만 rho", ans2_rho, {a})\ncheck("② 스피어만 p-value", ans2_p, {b})\ncheck("③ 켄달 tau", ans2_tau, {c})\n',
        "explain": "만족도는 1~5의 순서형이라 동점이 많습니다. 스피어만·켄달은 순위 기반이라 이런 자료에 적합하며, 켄달 tau는 보통 스피어만 rho보다 절댓값이 작습니다.",
        "hints": [
            "순위 기반 상관 중 'Spearman'의 이름을 딴 함수를 고르세요. 켄달은 이미 `kendalltau`로 적혀 있습니다.",
            "빈칸에는 `spearmanr`를 쓰세요.",
        ],
    },
    {
        "concept": """\
---
## 🔹 두 비율의 차이 검정 (z-검정)
두 집단의 비율 차이를 검정합니다. 귀무가설(두 비율이 같다) 아래서 합동 비율 `p̂ = (x₁+x₂)/(n₁+n₂)`를 쓰고,

`z = (p̂₁ − p̂₂) / sqrt( p̂(1−p̂)(1/n₁ + 1/n₂) )`

양측 p-value는 `2 * (1 - stats.norm.cdf(abs(z)))`입니다.

```python
x1, n1 = 40, 400
```""",
        "title": "A/B 구매율 차이 검정",
        "level": "중",
        "prompt": DATA_DESC2 + "\n- 귀무가설: 두 시안의 구매율은 같다. 위 공식으로 z-검정(양측)을 하시오. (빈칸 2개)\n- ① 시안 B의 구매율에서 시안 A의 구매율을 뺀 값을 구하시오.  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림\n- ② 검정통계량 z를 구하시오.  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림\n- ③ 양측 p-value를 구하시오.  \n  ☞ **【제출 형식】** 소수 넷째 자리까지 반올림",
        "stub": 'import numpy as np\nimport pandas as pd\nfrom scipy import stats\n\ndf = pd.read_csv("data/ab_test.csv")\nxa, na = df.loc[df["시안"] == "A", "구매"].sum(), (df["시안"] == "A").sum()\nxb, nb = df.loc[df["시안"] == "B", "구매"].sum(), (df["시안"] == "B").sum()\npa, pb = xa / na, xb / nb\npool = (xa + xb) / (na + nb)\nz = (pb - pa) / np.sqrt(pool * (1 - pool) * (1 / na + 1 / ____))\nans3_diff = round(pb - pa, 3)\nans3_z = round(z, 3)\nans3_p = round(2 * (1 - stats.norm.____(abs(z))), 4)\n',
        "solution": 'import numpy as np\nimport pandas as pd\nfrom scipy import stats\n\ndf = pd.read_csv("data/ab_test.csv")\nxa, na = df.loc[df["시안"] == "A", "구매"].sum(), (df["시안"] == "A").sum()\nxb, nb = df.loc[df["시안"] == "B", "구매"].sum(), (df["시안"] == "B").sum()\npa, pb = xa / na, xb / nb\npool = (xa + xb) / (na + nb)\nz = (pb - pa) / np.sqrt(pool * (1 - pool) * (1 / na + 1 / nb))\nans3_diff = round(pb - pa, 3)\nans3_z = round(z, 3)\nans3_p = round(2 * (1 - stats.norm.cdf(abs(z))), 4)\n',
        "check": 'check("① 구매율 차이(B−A)", ans3_diff, {a})\ncheck("② z 통계량", ans3_z, {b})\ncheck("③ 양측 p-value", ans3_p, {c})\n',
        "explain": "분모의 `(1/n₁ + 1/n₂)`에서 두 번째는 B의 표본 수 nb입니다. 표준정규분포의 누적확률은 `norm.cdf`이고, 양측 p-value는 꼬리 확률을 2배 합니다.",
        "hints": [
            "첫 빈칸은 공식에서 `1/n₂`에 해당하는 변수(시안 B의 표본 수), 둘째 빈칸은 표준정규분포의 누적분포함수 이름입니다.",
            "첫 번째 빈칸은 `nb`, 두 번째 빈칸은 `cdf`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 피셔 정확검정과 오즈비
2×2 표에서 두 범주형 변수가 독립인지 정확하게 검정합니다. 표본이 작거나 기대빈도가 5 미만인 칸이 있을 때 카이제곱 대신 씁니다. `stats.fisher_exact(표)`는 **오즈비**와 p-value를 돌려줍니다.

```python
table = [[a, b], [c, d]]          # [[A구매, A미구매], [B구매, B미구매]]
odds, p = stats.fisher_exact(table)
```
오즈비 = (a/b) / (c/d) 입니다.""",
        "title": "피셔 정확검정과 단일 비율 검정",
        "level": "상",
        "prompt": DATA_DESC2 + "\n- ① 시안(A, B)과 구매 여부로 2×2 분할표를 만들어(행: A, B / 열: 구매 1, 미구매 0 순서) 피셔 정확검정(양측)을 했을 때 **오즈비**를 구하시오.  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림\n- ② 위 피셔 정확검정의 p-value를 구하시오.  \n  ☞ **【제출 형식】** 소수 넷째 자리까지 반올림\n- ③ 귀무가설: 시안 B의 모구매율은 0.10이다. 정규근사 z-검정(양측)의 `z = (p̂ − 0.10) / sqrt(0.10 × 0.90 / n)`를 구하시오.  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림",
        "stub": 'import numpy as np\nimport pandas as pd\nfrom scipy import stats\n\ndf = pd.read_csv("data/ab_test.csv")\n# 사용자 코딩\nans4_odds = None  # ① 여기에 작성\nans4_p = None     # ② 여기에 작성\nans4_z = None     # ③ 여기에 작성\n',
        "solution": 'import numpy as np\nimport pandas as pd\nfrom scipy import stats\n\ndf = pd.read_csv("data/ab_test.csv")\nct = pd.crosstab(df["시안"], df["구매"])\ntable = [[ct.loc["A", 1], ct.loc["A", 0]], [ct.loc["B", 1], ct.loc["B", 0]]]\nodds, p = stats.fisher_exact(table)\nans4_odds = round(odds, 3)\nans4_p = round(p, 4)\nb = df.loc[df["시안"] == "B", "구매"]\nans4_z = round((b.mean() - 0.10) / np.sqrt(0.10 * 0.90 / len(b)), 3)\n',
        "check": 'check("① 오즈비", ans4_odds, {a})\ncheck("② 피셔 p-value", ans4_p, {b})\ncheck("③ 단일 비율 z", ans4_z, {c})\n',
        "explain": "표를 [[A구매, A미구매], [B구매, B미구매]] 순서로 만들었기 때문에 오즈비는 'A의 구매 오즈 ÷ B의 구매 오즈'입니다(B의 구매율이 높으므로 1보다 작음). 행·열 순서를 바꾸면 값이 달라지니 주의하세요.",
        "hints": [
            "`pd.crosstab(df['시안'], df['구매'])`로 표를 만들고 `ct.loc['A', 1]` 등으로 칸을 꺼내 `[[A구매, A미구매], [B구매, B미구매]]`를 만든 뒤 `stats.fisher_exact`에 넣으세요. ③은 B 그룹의 평균(구매율)을 p̂로 씁니다.",
            "`odds, p = stats.fisher_exact(table)`, `b = df.loc[df['시안']=='B','구매']`, `(b.mean()-0.10)/np.sqrt(0.10*0.90/len(b))`",
        ],
    },
]

# <EXP> (tools 스크립트가 정답 코드를 실행해 자동으로 채우는 기대값)
_EXP = [
    {'a': 0.912, 'b': 0.0},
    {'a': 0.725, 'b': 0.0, 'c': 0.575},
    {'a': 0.035, 'b': 1.615, 'c': 0.1064},
    {'a': 0.687, 'b': 0.1334, 'c': 1.5},
]
# </EXP>
for _p, _e in zip(PROBLEMS, _EXP):
    _p["check"] = _p["check"].format(**{k: repr(v) for k, v in _e.items()})
