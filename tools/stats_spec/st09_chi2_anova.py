"""통계 트랙 9: 범주와 여러 집단, 카이제곱과 분산분석 (창작 문제, 가상 자료)"""
import re

SLUG = "st09_chi2_anova"
TITLE = "9. 범주와 여러 집단: 카이제곱과 분산분석"
PACKAGES = ["numpy", "scipy"]
INTRO = """\
**목표:** 평균이 아니라 **개수**를 비교하는 카이제곱 검정과, 셋 이상의 집단 평균을 한 번에 비교하는 일원 분산분석(ANOVA)을 직접 계산합니다. 적합도 검정의 Σ(O − E)²/E, 분할표의 기대도수(행 합 × 열 합 / 전체), 분산분석의 집단 간·집단 내 제곱합과 F를 numpy로 구한 뒤 `scipy.stats`의 `chisquare`, `chi2_contingency`, `f_oneway`와 맞춰 봅니다.
**유형:** 통계 트랙 · **도구:** numpy, scipy
**진행 방식:**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 직접 작성` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다.

> 데이터는 직접 만든 **가상 자료**입니다.

**예상 시간:** 45분"""


def _mk(t):
    return {"solution": re.sub(r"«(.*?)»", r"\1", t), "stub": re.sub(r"«(.*?)»", "____", t)}


def _wrong(t, a, b):
    """정답 코드에서 한 곳을 바꾼 그럴듯한 오답."""
    s = re.sub(r"«(.*?)»", r"\1", t)
    assert a in s, a
    return s.replace(a, b, 1)


TABLE = (
    "import numpy as np\nfrom scipy import stats\n\n"
    "# 행: 1학년, 2학년 / 열: 대면, 온라인, 혼합 수업을 가장 선호 (가상 설문)\n"
    "table3 = np.array([[45, 30, 25],\n                   [35, 40, 45]])\n"
)
FOUR = (
    "import numpy as np\nfrom scipy import stats\n\n"
    "rng6 = np.random.default_rng(96)\n"
    "# 네 가지 조명 조건에서 측정한 새싹 키(cm, 가상). 조건마다 개수가 다르다\n"
    "plants = [rng6.normal(m, 3, size=k).round(1) for m, k in [(20, 8), (22, 10), (21, 9), (24, 11)]]\n"
)

P1 = 'import numpy as np\n\n# 주사위를 120번 던져 나온 눈 1~6의 횟수 (가상)\nobs1 = np.array([25, 17, 15, 23, 24, 16])\nexp1 = np.full(6, obs1.sum() / «6»)\n\nchi2_1 = (((obs1 - exp1) ** 2) / «exp1»).sum()\ndf1 = len(obs1) «-» 1\n'
P2 = 'import numpy as np\nfrom scipy import stats\n\nobs1 = np.array([25, 17, 15, 23, 24, 16])\nres_die = stats.«chisquare»(obs1)\n\n# 작년 학생 식당 메뉴 선호 비율(한식, 양식, 분식)과 올해 200명의 응답 (가상)\nlast_year = np.array([0.40, 0.35, 0.25])\nobs2 = np.array([70, 82, 48])\nexp2 = last_year * obs2.«sum»()\nres_menu = stats.chisquare(obs2, f_exp=«exp2»)\n'
P3 = TABLE + '\nrow_tot = table3.sum(axis=«1»)        # 행 합 (학년별 인원)\ncol_tot = table3.sum(axis=0)        # 열 합 (방식별 인원)\nN3 = table3.sum()\nexpected3 = np.outer(row_tot, «col_tot») / N3\n\nchi2_3 = ((table3 - expected3) ** 2 / expected3).sum()\ndf3 = (table3.shape[0] - 1) * (table3.shape[1] «-» 1)\n'
P4 = TABLE + '\nchi2_a, p_a, dof_a, exp_a = stats.«chi2_contingency»(table3)\n\n# 2×2 표: 행 = 동아리 가입 여부, 열 = 학점 3.5 이상 여부 (가상)\ntable4 = np.array([[30, 20],\n                   [18, 32]])\nexp4 = np.outer(table4.sum(axis=1), table4.sum(axis=0)) / table4.sum()\nchi2_hand4 = ((table4 - exp4) ** 2 / exp4).sum()\nchi2_b, p_b, dof_b, _ = stats.chi2_contingency(table4, correction=«False»)\n'
P5 = 'import numpy as np\n\n# 세 가지 공부 방법으로 한 학기를 보낸 학생들의 시험 점수 (가상). 집단마다 인원이 다르다\ng_a = np.array([68, 72, 75, 70, 74, 71])\ng_b = np.array([78, 74, 80, 76, 79])\ng_c = np.array([70, 66, 73, 69, 71, 68, 72])\ngroups5 = [g_a, g_b, g_c]\n\nall5 = np.concatenate(groups5)\ngrand5 = all5.«mean»()\nssb5 = sum(len(g) * (g.mean() - grand5) ** 2 for g in groups5)\nssw5 = sum(((g - g.«mean»()) ** 2).sum() for g in groups5)\nk5, N5 = len(groups5), len(all5)\nF5 = (ssb5 / (k5 - 1)) / (ssw5 / («N5 - k5»))\n'
P6_SOL = FOUR + '\nall6 = np.concatenate(plants)\ngrand6 = all6.mean()\nk6, N6 = len(plants), len(all6)\nssb6 = sum(len(g) * (g.mean() - grand6) ** 2 for g in plants)\nssw6 = sum(((g - g.mean()) ** 2).sum() for g in plants)\nF6 = (ssb6 / (k6 - 1)) / (ssw6 / (N6 - k6))\np6 = stats.f.sf(F6, k6 - 1, N6 - k6)\nres6 = stats.f_oneway(*plants)\n'

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 적합도 검정: 관측도수와 기대도수의 거리
주사위가 공평한지 보려고 120번 던졌습니다. 공평하다면(H₀) 눈마다 120/6 = 20번이 **기대도수** E입니다. 실제 **관측도수** O가 E에서 얼마나 떨어졌는지를 하나의 수로 모은 것이 카이제곱 통계량입니다.

$$ \\chi^2=\\sum\\frac{(O-E)^2}{E} $$

말로: "칸마다 어긋난 양을 제곱해(방향 무시) 그 칸의 기대도수로 나눠(크기 보정) 더한다." 기대도수로 나누는 까닭은 기대 1000에서 10 어긋난 것과 기대 20에서 10 어긋난 것은 무게가 다르기 때문입니다.

H₀가 참이면 이 값은 대략 **자유도 (칸 수 − 1)의 카이제곱분포**를 따릅니다. 칸이 6개라도 합이 120으로 정해져 있어 자유롭게 정할 수 있는 칸은 5개입니다.

작은 예: O = [12, 8], E = [10, 10]이면 χ² = 4/10 + 4/10 = 0.8, 자유도 1.""",
        "title": "주사위는 공평한가",
        "level": "하",
        "prompt": "- 주사위를 120번 던진 눈별 횟수 `obs1`이 있다.\n- 공평한 주사위의 기대도수 `exp1`을 만드시오. (빈칸 1개)\n- 카이제곱 통계량 `chi2_1`과 자유도 `df1`을 구하시오. (빈칸 2개)",
        **_mk(P1),
        "wrong": _wrong(P1, "/ exp1).sum()", "/ obs1).sum()"),
        "check": 'check("기대도수", [float(v) for v in exp1], [20.0, 20.0, 20.0, 20.0, 20.0, 20.0])\ncheck("카이제곱 통계량", round(float(chi2_1), 4), 5.0)\ncheck("자유도", int(df1), 5)\n',
        "explain": "칸별 어긋남은 5, −3, −5, 3, 4, −4이고, 제곱을 20으로 나눠 더하면 χ² = 100/20 = 5.0(자유도 5)입니다. 자유도 5인 카이제곱분포의 평균이 5이므로 이 정도는 공평한 주사위에서도 흔합니다. 관측도수 O로 나누면 5.254로 값이 달라지는데, 이것은 다른 통계량(Neyman의 χ²)이고 O가 0인 칸이 있으면 계산조차 안 됩니다. 기준은 언제나 'H₀가 예측한 값' E입니다.",
        "hints": [
            "기대도수는 전체를 눈의 개수로 나눈 값입니다. 제곱한 차이를 **기대**도수로 나누고, 자유도는 칸 수 − 1입니다.",
            "빈칸은 차례로 `6`, `exp1`, `-`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 `stats.chisquare`: 균등이 아닌 기대도 넣을 수 있다
`stats.chisquare(f_obs)`는 기대도수를 주지 않으면 **모든 칸이 같다**(균등)고 보고 χ²와 p값을 돌려줍니다. 기대가 균등이 아니면 `f_exp=`로 기대**도수**를 넘깁니다.

기대 비율이 주어졌다면 도수로 바꿔야 합니다. 비율 × 전체 응답 수입니다.
```python
props = np.array([0.5, 0.3, 0.2])
obs = np.array([45, 35, 20])
stats.chisquare(obs, f_exp=props * obs.sum())   # 기대 [50, 30, 20]
```
`f_exp`의 합은 `f_obs`의 합과 같아야 합니다(다르면 scipy가 오류를 냅니다).""",
        "title": "올해도 입맛이 같을까",
        "level": "하",
        "prompt": "- 앞 문제의 주사위 횟수로 `stats.chisquare`를 실행해 `res_die`에 저장하시오. (빈칸 1개)\n- 작년 메뉴 선호 비율 `last_year`와 올해 200명의 응답 `obs2`로, 올해도 작년 비율과 같은지 검정하시오. 기대도수 `exp2`를 만들고 결과를 `res_menu`에 저장하시오. (빈칸 2개)",
        **_mk(P2),
        "wrong": _wrong(P2, "stats.chisquare(obs2, f_exp=exp2)", "stats.chisquare(obs2)"),
        "check": 'check("주사위 χ²", round(float(res_die.statistic), 4), 5.0)\ncheck("주사위 p", round(float(res_die.pvalue), 4), 0.4159)\ncheck("메뉴 기대도수", [round(float(v), 4) for v in exp2], [80.0, 70.0, 50.0])\ncheck("메뉴 χ²", round(float(res_menu.statistic), 4), 3.3871)\ncheck("메뉴 p", round(float(res_menu.pvalue), 4), 0.1839)\n',
        "explain": "주사위는 χ² = 5.0, p = 0.416으로 앞 문제의 손계산과 같고, 공평하지 않다는 증거가 없습니다. 메뉴는 기대도수 [80, 70, 50]에 대해 χ² = 3.387, p = 0.184로 '작년과 다르다'고 할 근거가 부족합니다. `f_exp`를 빼먹으면 세 메뉴가 똑같이 인기 있다(각 66.7명)는 엉뚱한 H₀를 검정해 p = 0.012로 '유의'가 나옵니다. 오류 없이 다른 질문에 답한 것이라 알아채기 어렵습니다. 함수의 기본값이 내 H₀와 같은지 늘 확인하세요.",
        "hints": [
            "적합도 검정 함수는 `stats.chisquare`, 기대도수는 비율 × 응답 수의 합입니다. 그 기대도수를 `f_exp`로 넘깁니다.",
            "빈칸은 차례로 `chisquare`, `sum`, `exp2`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 분할표와 독립성: 기대도수 = 행 합 × 열 합 / 전체
두 범주 변수(학년, 선호 수업 방식)가 **독립**이라면, 어느 학년이든 방식별 선호 비율이 같아야 합니다. 그 가정 아래 칸 (i, j)의 기대도수는

$$ E_{ij}=\\frac{(\\text{i행 합})\\times(\\text{j열 합})}{N} $$

말로: "전체에서 j열이 차지하는 비율(열 합/N)을 i행의 인원(행 합)에 곱한다."

작은 예: 행 합 [60, 40], 열 합 [70, 30], N = 100이면 E₁₁ = 60 × 70 / 100 = 42.

`np.outer(a, b)`는 a의 각 원소와 b의 각 원소를 곱한 표(len(a) × len(b))를 만듭니다. 통계량은 적합도와 같은 Σ(O − E)²/E이고, 자유도는 **(행 수 − 1) × (열 수 − 1)** 입니다. 행 합과 열 합이 정해지면 나머지 칸 대부분이 자동으로 정해지기 때문입니다.""",
        "title": "학년과 선호 수업 방식",
        "level": "중",
        "prompt": "- `table3`은 1·2학년 220명의 선호 수업 방식(대면, 온라인, 혼합) 표이다(가상).\n- 행 합 `row_tot`를 구하고, `np.outer`로 기대도수 표 `expected3`를 만드시오. (빈칸 2개)\n- 카이제곱 통계량 `chi2_3`과 자유도 `df3`를 구하시오. (빈칸 1개)",
        **_mk(P3),
        "wrong": _wrong(P3, "df3 = (table3.shape[0] - 1) * (table3.shape[1] - 1)", "df3 = table3.size - 1"),
        "check": 'check("행 합", [int(v) for v in row_tot], [100, 120])\ncheck("기대도수 1행", [round(float(v), 3) for v in expected3[0]], [36.364, 31.818, 31.818])\ncheck("카이제곱 통계량", round(float(chi2_3), 4), 6.6295)\ncheck("자유도", int(df3), 2)\n',
        "explain": "1학년 100명에 열 비율(대면 80/220)을 곱하면 기대도수 36.4명인데 실제로는 45명이 대면을 골랐습니다. 이런 어긋남을 모두 더한 χ²는 6.63입니다. 자유도는 (2 − 1) × (3 − 1) = 2입니다. 칸 수 − 1 = 5를 쓰면 적합도 검정의 규칙을 그대로 가져온 것인데, 분할표에서는 행 합과 열 합을 모두 자료에서 정했으므로 자유롭게 움직이는 칸이 2개뿐입니다. 자유도 5로 읽으면 같은 χ²에서 p값이 0.25로 커져 결론이 뒤집힙니다.",
        "hints": [
            "행 합은 열 방향으로 더한 `axis=1`, 기대도수는 행 합과 열 합의 바깥곱 / N, 자유도는 (행 − 1) × (열 − 1)입니다.",
            "빈칸은 차례로 `1`, `col_tot`, `-`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 `stats.chi2_contingency`와 2×2 표의 연속성 수정
`stats.chi2_contingency(표)`는 기대도수, χ², 자유도, p값을 한 번에 계산합니다. 돌려주는 순서는 (통계량, p값, 자유도, 기대도수 표)입니다.

주의할 점이 하나 있습니다. **2×2 표**(자유도 1)에서는 기본값으로 **Yates 연속성 수정**이 들어가 |O − E|에서 0.5를 빼고 제곱합니다. 정수 도수를 연속분포로 근사할 때 p값이 너무 작아지는 것을 막는 보수적 장치입니다. 그래서 손으로 구한 Σ(O − E)²/E와 맞추려면 `correction=False`를 줍니다. 2×2보다 큰 표에서는 이 수정이 적용되지 않습니다.

어느 쪽을 쓸지는 분야의 관례에 따르되, 보고할 때 **수정했는지 밝히는 것**이 중요합니다.""",
        "title": "scipy로 확인하고 2×2 표 맞추기",
        "level": "중",
        "prompt": "- 앞 문제의 `table3`를 `stats`의 분할표 함수로 검정해 `chi2_a, p_a, dof_a, exp_a`에 받으시오. (빈칸 1개)\n- 2×2 표 `table4`의 손계산 χ² `chi2_hand4`가 작성되어 있다. 같은 값이 나오도록 scipy를 연속성 수정 없이 실행하시오. (빈칸 1개)",
        **_mk(P4),
        "wrong": _wrong(P4, "stats.chi2_contingency(table4, correction=False)", "stats.chi2_contingency(table4)"),
        "check": 'check("2×3 표 χ²", round(float(chi2_a), 4), 6.6295)\ncheck("2×3 표 p", round(float(p_a), 4), 0.0363)\ncheck("2×3 표 자유도", int(dof_a), 2)\ncheck("2×2 손계산 χ²", round(float(chi2_hand4), 4), 5.7692)\ncheck("2×2 scipy χ²가 손계산과 같음", bool(abs(float(chi2_b) - float(chi2_hand4)) < 1e-9), True)\ncheck("2×2 p", round(float(p_b), 4), 0.0163)\n',
        "explain": "2×3 표는 χ² = 6.630, 자유도 2, p = 0.036으로 손계산과 같고, 5% 기준으로 학년과 선호 방식이 독립이 아니라고 판단합니다. 2×2 표의 손계산은 5.769(p = 0.016)인데, 기본값으로 실행하면 Yates 수정이 들어가 4.848(p = 0.028)이 나옵니다. 둘 다 '틀린' 값은 아니지만 서로 다른 통계량이므로, 손계산과 맞추거나 다른 사람의 결과와 비교할 때는 수정 여부를 맞춰야 합니다.",
        "hints": [
            "분할표 검정 함수는 `chi2_contingency`, 연속성 수정을 끄는 인자는 `correction=False`입니다.",
            "빈칸은 차례로 `chi2_contingency`, `False`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 일원 분산분석: 집단 사이의 퍼짐 vs 집단 안의 퍼짐
세 집단 이상의 평균이 모두 같은지(H₀: μ₁ = μ₂ = μ₃) 볼 때 t검정을 짝마다 되풀이하면 1종 오류가 쌓입니다. 분산분석은 전체 퍼짐을 둘로 나눠 한 번에 판단합니다.

- **집단 간 제곱합 SSB** = Σ nⱼ (x̄ⱼ − x̄)² : 집단 평균들이 **전체 평균** x̄에서 떨어진 정도(인원수로 가중)
- **집단 내 제곱합 SSW** = Σⱼ Σᵢ (xᵢⱼ − x̄ⱼ)² : 각 집단 안에서 자기 평균 둘레의 퍼짐

$$ F=\\frac{\\text{SSB}/(k-1)}{\\text{SSW}/(N-k)} $$

말로: "집단 평균이 흩어진 정도가, 우연한 개인차로 기대되는 정도보다 몇 배인가." H₀가 참이면 F는 1 근처이고, 자유도 (k − 1, N − k)의 F분포를 따릅니다.

**전체 평균 x̄는 모든 관측값의 평균**입니다. 집단 크기가 다르면 '집단 평균들의 평균'과 다릅니다.""",
        "title": "세 가지 공부 방법",
        "level": "중",
        "prompt": "- 세 공부 방법의 시험 점수 `g_a`(6명), `g_b`(5명), `g_c`(7명)가 있다(가상).\n- 모든 학생의 평균 `grand5`를 구하시오. (빈칸 1개)\n- 집단 간 제곱합 `ssb5`, 집단 내 제곱합 `ssw5`, F 통계량 `F5`를 구하시오. (빈칸 2개)",
        **_mk(P5),
        "wrong": _wrong(P5, "grand5 = all5.mean()", "grand5 = np.mean([g.mean() for g in groups5])"),
        "check": 'check("전체 평균", round(float(grand5), 4), 72.5556)\ncheck("집단 간 제곱합", round(float(ssb5), 4), 173.054)\ncheck("집단 내 제곱합", round(float(ssw5), 4), 91.3905)\ncheck("F", round(float(F5), 4), 14.2018)\n',
        "explain": "전체 평균은 18명의 평균 72.56점이고, SSB = 173.05, SSW = 91.39, F = (173.05/2)/(91.39/15) = 14.20입니다. 집단 평균이 흩어진 정도가 개인차로 기대되는 것의 14배라서 세 방법의 평균이 모두 같다고 보기 어렵습니다. 집단 평균 세 개의 단순 평균(72.97)을 전체 평균으로 쓰면 인원이 적은 B 집단(5명)의 높은 평균이 과하게 반영되어 SSB와 F가 달라집니다. 집단 크기가 같을 때만 두 값이 일치합니다.",
        "hints": [
            "전체 평균은 이어 붙인 `all5`의 평균, 집단 내 제곱합은 각 집단 자기 평균에서의 편차, F의 분모 자유도는 N − k입니다.",
            "빈칸은 차례로 `mean`, `mean`, `N5 - k5`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 F에서 p값으로, 그리고 `stats.f_oneway`
F 통계량을 구했으면 p값은 F분포의 **오른쪽 꼬리 넓이**입니다(집단 평균이 흩어질수록 F가 커지므로 한쪽만 봅니다).

```python
stats.f.sf(F, dfn, dfd)     # dfn = k − 1 (분자), dfd = N − k (분모)
stats.f_oneway(g1, g2, g3)  # F와 p를 한 번에
```
F분포는 **분자 자유도와 분모 자유도의 순서가 중요**합니다. 바꿔 넣으면 다른 분포가 됩니다.

검정 결과를 읽을 때 기억할 것: 분산분석이 유의하면 "적어도 한 집단의 평균이 다르다"까지만 말할 수 있습니다. **어느** 집단이 다른지는 사후 비교로 따로 봐야 합니다.""",
        "title": "조명 조건 네 가지",
        "level": "상",
        "prompt": "- `plants`는 네 조명 조건의 새싹 키(cm, 가상) 배열 4개의 리스트이다(작성되어 있음).\n- 전체 평균 `grand6`, 집단 수 `k6`, 전체 개수 `N6`, 집단 간 제곱합 `ssb6`, 집단 내 제곱합 `ssw6`, F 통계량 `F6`를 직접 계산하시오.\n- `stats.f.sf`로 p값 `p6`를 구하고, 같은 자료의 `stats.f_oneway` 결과를 `res6`에 저장하시오.",
        "stub": FOUR + "\n# 직접 작성\n",
        "solution": P6_SOL,
        "wrong": P6_SOL.replace("stats.f.sf(F6, k6 - 1, N6 - k6)", "stats.f.sf(F6, N6 - k6, k6 - 1)"),
        "check": 'check("전체 개수와 집단 수", (int(N6), int(k6)), (38, 4))\ncheck("F6", round(float(F6), 4), 4.6251)\ncheck("p6", round(float(p6), 4), 0.0081)\ncheck("f_oneway의 F와 같음", bool(abs(float(res6.statistic) - float(F6)) < 1e-9), True)\ncheck("f_oneway의 p와 같음", bool(abs(float(res6.pvalue) - float(p6)) < 1e-9), True)\n',
        "explain": "38개 관측, 4집단에서 F = 4.625, 자유도 (3, 34)의 오른쪽 꼬리 넓이 p = 0.0081로 `f_oneway`와 정확히 같습니다. 조명 조건에 따라 평균 키가 다르다고 판단할 수 있지만, 어느 조건이 다른지는 이 검정만으로는 알 수 없습니다. 자유도를 (34, 3)으로 바꿔 넣으면 p = 0.116이 나와 결론이 뒤집힙니다. F분포는 '분자(집단 간), 분모(집단 내)' 순서라는 것을 F의 식과 함께 기억하세요.",
        "hints": [
            "`all6 = np.concatenate(plants)`로 모아 앞 문제와 같은 순서로 계산합니다. p값은 `stats.f.sf(F6, k6 - 1, N6 - k6)`, 비교는 `stats.f_oneway(*plants)`.",
            "`grand6 = all6.mean()`, `k6, N6 = len(plants), len(all6)`, `ssb6 = sum(len(g) * (g.mean() - grand6) ** 2 for g in plants)`, `ssw6 = sum(((g - g.mean()) ** 2).sum() for g in plants)`, `F6 = (ssb6 / (k6 - 1)) / (ssw6 / (N6 - k6))`, `p6 = stats.f.sf(F6, k6 - 1, N6 - k6)`, `res6 = stats.f_oneway(*plants)`",
        ],
    },
]
