"""작업형3: 비모수 검정 (창작 문제)"""
import numpy as np
import pandas as pd

SLUG = "t3_03_nonparametric"
TITLE = "작업형3 · 3세트. 비모수 검정"
INTRO = """\
**유형:** 작업형3 (통계 검정) · **도구:** pandas, scipy.stats
**진행 방식:**
1. 문제의 **제공된 데이터**를 읽고 **Instructions**(소문항)를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 모든 검정의 유의수준은 **0.05**입니다.

> 모든 데이터는 직접 만든 **가상 자료**이며 실제 시험 문제가 아닙니다. 데이터가 한쪽으로 치우쳐(비대칭) 있어 정규분포를 가정하기 어렵습니다. **예상 시간:** 40분"""


def generate(outdir):
    rng = np.random.default_rng(1111)
    n = 30
    rows = []
    for g, mu in [("A", 2.0), ("B", 2.35), ("C", 2.7)]:
        rec = np.round(rng.lognormal(mu, 0.45, n), 2)
        pre = np.round(rng.lognormal(2.3, 0.4, n), 2)
        post = np.round(pre * rng.uniform(0.6, 1.1, n), 2)
        for i in range(n):
            rows.append((g, pre[i], post[i], rec[i]))
    df = pd.DataFrame(rows, columns=["그룹", "치료전통증", "치료후통증", "회복일수"])
    df.insert(0, "환자ID", [f"P{i:03d}" for i in range(1, len(df) + 1)])
    df.to_csv(outdir / "recovery.csv", index=False, encoding="utf-8")


DATA_DESC = "제공된 데이터(recovery.csv)는 가상의 환자 90명(그룹 A, B, C 각 30명)의 치료 전후 통증 점수와 회복 일수에 관한 자료이다."

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 Mann-Whitney U 검정
두 독립 집단의 **분포(중앙 위치)**가 다른지 보는 비모수 검정입니다. t-검정과 달리 정규성을 요구하지 않습니다. 결과의 `statistic`(U)과 `pvalue`를 씁니다.

```python
from scipy import stats
res = stats.mannwhitneyu(a, b, alternative="two-sided")
res.statistic, res.pvalue
```""",
        "title": "A와 B의 회복일수 비교",
        "level": "하",
        "prompt": DATA_DESC + "\n- 귀무가설: 그룹 A와 그룹 B의 회복일수 분포는 같다. Mann-Whitney U 검정(양측)을 하시오. (빈칸 1개)\n- ① 검정통계량 U를 구하시오.  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림\n- ② p-value를 구하시오.  \n  ☞ **【제출 형식】** 소수 넷째 자리까지 반올림",
        "stub": 'import pandas as pd\nfrom scipy import stats\n\ndf = pd.read_csv("data/recovery.csv")\na = df.loc[df["그룹"] == "A", "회복일수"]\nb = df.loc[df["그룹"] == "B", "회복일수"]\nres = stats.____(a, b, alternative="two-sided")\nans1_u = round(res.statistic, 1)\nans1_p = round(res.pvalue, 4)\n',
        "solution": 'import pandas as pd\nfrom scipy import stats\n\ndf = pd.read_csv("data/recovery.csv")\na = df.loc[df["그룹"] == "A", "회복일수"]\nb = df.loc[df["그룹"] == "B", "회복일수"]\nres = stats.mannwhitneyu(a, b, alternative="two-sided")\nans1_u = round(res.statistic, 1)\nans1_p = round(res.pvalue, 4)\n',
        "check": 'check("① U 통계량", ans1_u, {a})\ncheck("② p-value", ans1_p, {b})\n',
        "explain": "독립 두 집단 + 비모수 → `mannwhitneyu`입니다. p-value가 0.05보다 작으면 두 분포가 다르다고 결론 냅니다.",
        "hints": [
            "독립 두 집단의 비모수 비교 함수입니다. 이름에 두 통계학자의 이름이 들어갑니다(Mann, Whitney).",
            "빈칸에는 `mannwhitneyu`를 쓰세요.",
        ],
    },
    {
        "concept": """\
---
## 🔹 Wilcoxon 부호순위 검정
**대응(짝지은) 표본**의 차이를 보는 비모수 검정입니다. 같은 사람의 전·후 비교처럼 두 값이 쌍을 이룰 때 씁니다. 짝지은 t-검정의 비모수 버전입니다.

```python
res = stats.wilcoxon(before, after)
res.statistic, res.pvalue
```""",
        "title": "치료 전후 통증 변화",
        "level": "중",
        "prompt": DATA_DESC + "\n- 귀무가설: 치료 전후 통증 점수의 분포 차이는 0이다. 전체 90명의 `치료전통증`과 `치료후통증`에 Wilcoxon 부호순위 검정(양측)을 하시오. (빈칸 1개)\n- ① 검정통계량을 구하시오.  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림\n- ② p-value를 구하시오. (매우 작으면 0.0000이 될 수 있습니다)  \n  ☞ **【제출 형식】** 소수 넷째 자리까지 반올림\n- ③ 치료 후 통증이 치료 전보다 낮아진 환자 수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)",
        "stub": 'import pandas as pd\nfrom scipy import stats\n\ndf = pd.read_csv("data/recovery.csv")\nres = stats.____(df["치료전통증"], df["치료후통증"])\nans2_w = round(res.statistic, 1)\nans2_p = round(res.pvalue, 4)\nans2_down = int((df["치료후통증"] < df["치료전통증"]).sum())\n',
        "solution": 'import pandas as pd\nfrom scipy import stats\n\ndf = pd.read_csv("data/recovery.csv")\nres = stats.wilcoxon(df["치료전통증"], df["치료후통증"])\nans2_w = round(res.statistic, 1)\nans2_p = round(res.pvalue, 4)\nans2_down = int((df["치료후통증"] < df["치료전통증"]).sum())\n',
        "check": 'check("① 통계량", ans2_w, {a})\ncheck("② p-value", ans2_p, {b})\ncheck("③ 통증이 낮아진 환자 수", ans2_down, {c})\n',
        "explain": "같은 환자의 전·후이므로 대응 표본입니다. 통계량 W는 부호가 적은 쪽의 순위합이라 작을수록 한쪽으로 쏠려 있다는 뜻입니다.",
        "hints": [
            "같은 사람의 전·후 비교(대응 표본)용 비모수 함수입니다. 이름은 통계학자 Wilcoxon에서 왔습니다.",
            "빈칸에는 `wilcoxon`을 쓰세요.",
        ],
    },
    {
        "concept": """\
---
## 🔹 Kruskal-Wallis 검정
**세 집단 이상**의 분포가 같은지 보는 비모수 검정입니다(일원분산분석의 비모수 버전). 각 집단의 값을 인자로 나열합니다.

```python
res = stats.kruskal(g1, g2, g3)
res.statistic, res.pvalue
```""",
        "title": "세 그룹의 회복일수 비교",
        "level": "중",
        "prompt": DATA_DESC + "\n- 귀무가설: 세 그룹의 회복일수 분포는 모두 같다. Kruskal-Wallis 검정을 하시오. (빈칸 2개)\n- ① 검정통계량(H)을 구하시오.  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림\n- ② p-value를 구하시오.  \n  ☞ **【제출 형식】** 소수 넷째 자리까지 반올림\n- ③ 유의수준 0.05에서 귀무가설을 기각하면 `1`, 아니면 `0`으로 쓰시오.  \n  ☞ **【제출 형식】** 정수(integer)",
        "stub": 'import pandas as pd\nfrom scipy import stats\n\ndf = pd.read_csv("data/recovery.csv")\ngroups = [df.loc[df["그룹"] == g, "회복일수"] for g in ["A", "B", "C"]]\nres = stats.____(*groups)\nans3_h = round(res.statistic, 3)\nans3_p = round(res.pvalue, 4)\nans3_reject = int(res.pvalue < ____)\n',
        "solution": 'import pandas as pd\nfrom scipy import stats\n\ndf = pd.read_csv("data/recovery.csv")\ngroups = [df.loc[df["그룹"] == g, "회복일수"] for g in ["A", "B", "C"]]\nres = stats.kruskal(*groups)\nans3_h = round(res.statistic, 3)\nans3_p = round(res.pvalue, 4)\nans3_reject = int(res.pvalue < 0.05)\n',
        "check": 'check("① H 통계량", ans3_h, {a})\ncheck("② p-value", ans3_p, {b})\ncheck("③ 기각 여부(1/0)", ans3_reject, {c})\n',
        "explain": "그룹 평균 위치를 A < B < C 순으로 높게 만들어 두었기 때문에 세 그룹의 분포 차이가 나타납니다. `*groups`는 리스트를 풀어서 인자로 넘기는 문법입니다.",
        "hints": [
            "세 집단 이상을 비교하는 비모수 함수(Kruskal, Wallis)입니다. 두 번째 빈칸은 이 문제의 유의수준입니다.",
            "첫 번째 빈칸은 `kruskal`, 두 번째 빈칸은 `0.05`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 정규성 검정과 단측 검정
`stats.shapiro(x)`는 **정규성 검정**입니다. p-value < 0.05면 정규분포가 아니라고 봅니다(귀무가설: 정규분포를 따른다). 비모수 검정에서 단측 가설은 `alternative="less"`(첫 번째 집단이 더 작다) 또는 `"greater"`로 지정합니다.

```python
stats.shapiro(x).pvalue
stats.mannwhitneyu(a, b, alternative="less").pvalue   # a가 b보다 작은가
```""",
        "title": "정규성 확인과 단측 검정",
        "level": "상",
        "prompt": DATA_DESC + "\n- ① 그룹 A의 회복일수에 대한 Shapiro-Wilk 검정의 p-value를 구하시오.  \n  ☞ **【제출 형식】** 소수 넷째 자리까지 반올림\n- ② 그룹 A, B, C 각각의 회복일수에 Shapiro-Wilk 검정을 했을 때 p-value가 0.05 미만인(정규성이 기각되는) 그룹의 수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ③ 귀무가설: A와 C의 회복일수 분포는 같다. 대립가설: A의 회복일수가 C보다 짧다(작다). Mann-Whitney U 검정의 p-value를 구하시오.  \n  ☞ **【제출 형식】** 소수 넷째 자리까지 반올림",
        "stub": 'import pandas as pd\nfrom scipy import stats\n\ndf = pd.read_csv("data/recovery.csv")\n# 사용자 코딩\nans4_shapiro_a = None  # ① 여기에 작성\nans4_non_normal = None # ② 여기에 작성\nans4_p_less = None     # ③ 여기에 작성\n',
        "solution": 'import pandas as pd\nfrom scipy import stats\n\ndf = pd.read_csv("data/recovery.csv")\ngroups = {g: df.loc[df["그룹"] == g, "회복일수"] for g in ["A", "B", "C"]}\nans4_shapiro_a = round(stats.shapiro(groups["A"]).pvalue, 4)\nans4_non_normal = int(sum(stats.shapiro(v).pvalue < 0.05 for v in groups.values()))\nans4_p_less = round(stats.mannwhitneyu(groups["A"], groups["C"], alternative="less").pvalue, 4)\n',
        "check": 'check("① A 그룹 Shapiro p-value", ans4_shapiro_a, {a})\ncheck("② 정규성 기각 그룹 수", ans4_non_normal, {b})\ncheck("③ 단측 Mann-Whitney p-value", ans4_p_less, {c})\n',
        "explain": "회복일수는 로그정규분포에서 만들어 오른쪽으로 치우쳐 있어 정규성이 기각되는 그룹이 많습니다. 이때 평균 비교(t-검정) 대신 비모수 검정을 쓰는 것이 안전합니다. 단측은 `alternative=\"less\"`로 첫 번째 인자(A)가 더 작은지를 봅니다.",
        "hints": [
            "① `stats.shapiro(A의 회복일수).pvalue` ② 세 그룹을 반복하며 p-value < 0.05인 개수를 세세요. ③ `mannwhitneyu(A, C, alternative=\"less\")`",
            "`g = {k: df.loc[df['그룹']==k, '회복일수'] for k in 'ABC'}`, `sum(stats.shapiro(v).pvalue < 0.05 for v in g.values())`, `stats.mannwhitneyu(g['A'], g['C'], alternative='less').pvalue`",
        ],
    },
]

# <EXP> (tools 스크립트가 정답 코드를 실행해 자동으로 채우는 기대값)
_EXP = [
    {'a': 267.0, 'b': 0.007},
    {'a': 238.0, 'b': 0.0, 'c': 75},
    {'a': 25.075, 'b': 0.0, 'c': 1},
    {'a': 0.5195, 'b': 1, 'c': 0.0},
]
# </EXP>
for _p, _e in zip(PROBLEMS, _EXP):
    _p["check"] = _p["check"].format(**{k: repr(v) for k, v in _e.items()})
