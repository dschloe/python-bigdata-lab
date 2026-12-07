"""작업형3: 가설검정 — t-검정과 카이제곱 (창작 문제)"""
import numpy as np
import pandas as pd

SLUG = "t3_01_ttest_chi2"
TITLE = "작업형3 · 1세트. t-검정과 카이제곱 검정"
INTRO = """\
**유형:** 작업형3 (통계 검정) · **도구:** pandas, scipy.stats  
**진행 방식:**
1. 문제의 **제공된 데이터**를 읽고 **Instructions**(소문항)를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 모든 검정의 유의수준은 **0.05**입니다.

> 모든 데이터는 직접 만든 **가상 자료**이며 실제 시험 문제가 아닙니다. **예상 시간:** 40분"""


def generate(outdir):
    rng = np.random.default_rng(606)
    n = 60
    cls = np.array(["A"] * 30 + ["B"] * 30)
    post = np.where(cls == "A", rng.normal(72, 9, n), rng.normal(78, 9, n))
    pre = post - rng.normal(5, 6, n)
    df = pd.DataFrame({
        "학생ID": [f"S{i:03d}" for i in range(1, n + 1)], "반": cls,
        "사전점수": np.round(pre, 1), "사후점수": np.round(post, 1),
    })
    df.to_csv(outdir / "exam_scores.csv", index=False, encoding="utf-8")

    m = 300
    gender = rng.choice(["남", "여"], m)
    pref = []
    for g in gender:
        p = [0.45, 0.30, 0.25] if g == "여" else [0.28, 0.32, 0.40]
        pref.append(rng.choice(["앱", "웹", "매장"], p=p))
    pd.DataFrame({"성별": gender, "선호채널": pref}).to_csv(outdir / "survey.csv", index=False, encoding="utf-8")


DATA_DESC1 = "제공된 데이터(exam_scores.csv)는 가상의 두 반(A, B) 학생 60명의 사전·사후 시험 점수에 관한 자료이다."
DATA_DESC2 = "제공된 데이터(survey.csv)는 가상의 고객 300명의 성별과 선호하는 구매 채널에 관한 자료이다."

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 단일표본 t-검정
표본 평균이 기준값과 다른지 검정합니다. `stats.ttest_1samp(데이터, popmean=기준값)`은 검정통계량(`statistic`)과 p-value(`pvalue`)를 돌려줍니다. p-value < 0.05면 귀무가설(평균 = 기준값)을 기각합니다.

```python
from scipy import stats
res = stats.ttest_1samp(x, popmean=50)
res.statistic, res.pvalue
```""",
        "title": "사후점수 평균이 73인가",
        "level": "하",
        "prompt": DATA_DESC1 + "\n- 귀무가설: 사후점수의 모평균은 73이다. 단일표본 t-검정을 하시오. (빈칸 1개)\n- ① 검정통계량을 구하시오.  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림\n- ② p-value를 구하시오.  \n  ☞ **【제출 형식】** 소수 넷째 자리까지 반올림",
        "stub": 'import pandas as pd\nfrom scipy import stats\n\ndf = pd.read_csv("data/exam_scores.csv")\nres = stats.ttest_1samp(df["사후점수"], popmean=____)\nans1_t = round(res.statistic, 3)\nans1_p = round(res.pvalue, 4)\n',
        "solution": 'import pandas as pd\nfrom scipy import stats\n\ndf = pd.read_csv("data/exam_scores.csv")\nres = stats.ttest_1samp(df["사후점수"], popmean=73)\nans1_t = round(res.statistic, 3)\nans1_p = round(res.pvalue, 4)\n',
        "check": 'check("① 검정통계량", ans1_t, {a})\ncheck("② p-value", ans1_p, {b})\n',
        "explain": "기준값(popmean)은 귀무가설의 평균입니다. 통계량이 양수이면 표본 평균이 73보다 크다는 뜻입니다.",
        "hints": [
            "`popmean`에는 귀무가설에서 말하는 평균값을 넣습니다.",
            "빈칸에는 `73`을 쓰세요.",
        ],
    },
    {
        "concept": """\
---
## 🔹 대응표본 t-검정
같은 대상을 두 번 잰 값(전·후)을 비교합니다. `stats.ttest_rel(후, 전)`의 통계량이 양수면 **후가 크다**는 뜻입니다.

```python
res = stats.ttest_rel(after, before)
res.pvalue < 0.05    # True면 귀무가설 기각
```""",
        "title": "사전·사후 점수 비교",
        "level": "중",
        "prompt": DATA_DESC1 + "\n- 귀무가설: 사전점수와 사후점수의 평균 차이는 없다. 대응표본 t-검정(사후 − 사전)을 하시오. (빈칸 1개)\n- ① 검정통계량을 구하시오.  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림\n- ② 유의수준 0.05에서 귀무가설을 기각하는지 구하시오.  \n  ☞ **【제출 형식】** True/False",
        "stub": 'res = stats.ttest_rel(df["사후점수"], df["____"])\nans2_t = round(res.statistic, 3)\nans2_reject = bool(res.pvalue < 0.05)\n',
        "solution": 'res = stats.ttest_rel(df["사후점수"], df["사전점수"])\nans2_t = round(res.statistic, 3)\nans2_reject = bool(res.pvalue < 0.05)\n',
        "check": 'check("① 검정통계량", ans2_t, {a})\ncheck("② 귀무가설 기각", ans2_reject, {b})\n',
        "explain": "사후점수가 사전점수보다 평균 5점 정도 높게 만들었기 때문에 통계량은 양수이고 귀무가설을 기각합니다.",
        "hints": [
            "대응표본이라 '같은 학생'의 두 점수를 비교합니다. 사후와 짝지을 컬럼은?",
            "빈칸에는 `사전점수`를 쓰세요.",
        ],
    },
    {
        "concept": """\
---
## 🔹 독립표본 t-검정
서로 다른 두 집단의 평균을 비교합니다. `stats.ttest_ind(a, b, equal_var=True)`는 **등분산을 가정**합니다(가정하지 않으면 `False`).

```python
a = df.loc[df["g"] == "A", "v"]
b = df.loc[df["g"] == "B", "v"]
stats.ttest_ind(a, b, equal_var=True)
```""",
        "title": "A반과 B반 사후점수 비교",
        "level": "중",
        "prompt": DATA_DESC1 + "\n- 귀무가설: A반과 B반의 사후점수 평균은 같다. 등분산을 가정한 독립표본 t-검정(A, B 순서)을 하시오. (빈칸 2개)\n- ① 검정통계량을 구하시오.  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림\n- ② p-value를 구하시오.  \n  ☞ **【제출 형식】** 소수 넷째 자리까지 반올림",
        "stub": 'a = df.loc[df["반"] == "A", "사후점수"]\nb = df.loc[df["반"] == "____", "사후점수"]\nres = stats.ttest_ind(a, b, equal_var=____)\nans3_t = round(res.statistic, 3)\nans3_p = round(res.pvalue, 4)\n',
        "solution": 'a = df.loc[df["반"] == "A", "사후점수"]\nb = df.loc[df["반"] == "B", "사후점수"]\nres = stats.ttest_ind(a, b, equal_var=True)\nans3_t = round(res.statistic, 3)\nans3_p = round(res.pvalue, 4)\n',
        "check": 'check("① 검정통계량", ans3_t, {a})\ncheck("② p-value", ans3_p, {b})\n',
        "explain": "B반 평균이 더 높으므로 (A − B)의 통계량은 음수가 됩니다. 순서를 바꾸면 부호만 바뀝니다.",
        "hints": [
            "두 번째 집단은 B반, 그리고 문제에서 '등분산을 가정한다'고 했습니다.",
            "첫 번째 빈칸은 `B`, 두 번째 빈칸은 `True`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 카이제곱 독립성 검정
두 범주형 변수가 **독립인지** 검정합니다. `pd.crosstab`으로 교차표를 만들고 `stats.chi2_contingency(표)`를 쓰면 `(카이제곱 통계량, p-value, 자유도, 기대도수)`를 차례로 돌려줍니다.

```python
table = pd.crosstab(df["a"], df["b"])
chi2, p, dof, expected = stats.chi2_contingency(table)
```""",
        "title": "성별과 선호 채널의 독립성",
        "level": "상",
        "prompt": DATA_DESC2 + "\n- 귀무가설: 성별과 선호채널은 독립이다. 카이제곱 독립성 검정을 하시오. (처음부터 직접 작성)\n- ① 카이제곱 통계량을 구하시오.  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림\n- ② 자유도를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ③ p-value를 구하시오.  \n  ☞ **【제출 형식】** 소수 넷째 자리까지 반올림",
        "stub": 'sv = pd.read_csv("data/survey.csv")\n# 사용자 코딩\nans4_chi2 = None  # ① 여기에 작성\nans4_dof = None   # ② 여기에 작성\nans4_p = None     # ③ 여기에 작성\n',
        "solution": 'sv = pd.read_csv("data/survey.csv")\ntable = pd.crosstab(sv["성별"], sv["선호채널"])\nchi2, p, dof, expected = stats.chi2_contingency(table)\nans4_chi2 = round(chi2, 3)\nans4_dof = int(dof)\nans4_p = round(p, 4)\n',
        "check": 'check("① 카이제곱 통계량", ans4_chi2, {a})\ncheck("② 자유도", ans4_dof, {b})\ncheck("③ p-value", ans4_p, {c})\n',
        "explain": "교차표가 2×3이므로 자유도는 (2−1)×(3−1)=2입니다. 여성은 앱, 남성은 매장을 더 선호하도록 만든 데이터라서 독립성이 기각될 만큼 차이가 납니다.",
        "hints": [
            "`pd.crosstab(성별, 선호채널)`로 교차표를 만든 뒤 `stats.chi2_contingency`에 넣으세요. 결과는 4개 값입니다.",
            "`chi2, p, dof, expected = stats.chi2_contingency(table)` 다음 각각 `round`하고 자유도는 `int`로 바꾸세요.",
        ],
    },
]

# <EXP> (tools 스크립트가 정답 코드를 실행해 자동으로 채우는 기대값)
_EXP = [
    {'a': 2.02, 'b': 0.0479},
    {'a': 5.7, 'b': True},
    {'a': -2.521, 'b': 0.0145},
    {'a': 9.675, 'b': 2, 'c': 0.0079},
]
# </EXP>
for _p, _e in zip(PROBLEMS, _EXP):
    _p["check"] = _p["check"].format(**{k: repr(v) for k, v in _e.items()})
