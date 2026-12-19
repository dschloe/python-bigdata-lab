"""통계 트랙 7: t분포와 t검정 (창작 문제, 가상 자료 + Student(1908)에 인쇄된 수면 자료 숫자)"""
import re

SLUG = "st07_t_test"
TITLE = "7. t분포와 t검정"
PACKAGES = ["numpy", "scipy"]
PAPER = {
    "slug": "student-1908-t-distribution",
    "title": "t 분포: 표본이 작을 때 평균을 얼마나 믿을까, Student(1908)가 표본표준편차로 나눈 비의 분포",
    "date": "2026-12-21",
}
INTRO = """\
**목표:** 모표준편차 σ 대신 표본표준편차 s로 나누면 왜 1.96이 더 이상 95%가 아닌지 모의실험으로 확인하고, t분포의 임계값으로 작은 표본의 신뢰구간을 만듭니다. Student(1908)의 수면 자료로 t를 손으로 계산한 뒤 `scipy.stats`의 `t.ppf`, `ttest_1samp`, `ttest_rel`과 맞추고, 짝이 없는 두 집단은 Welch t검정(`ttest_ind(..., equal_var=False)`)으로 비교합니다.
**유형:** 통계 트랙 · **도구:** numpy, scipy
**진행 방식:**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 직접 작성` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다.

> 수면 자료 10쌍은 Student(1908) 20쪽에 인쇄된 숫자이고(짝이 되는 daylang 이론 글의 표와 같음), 나머지 자료는 직접 만든 **가상 자료**입니다.

**예상 시간:** 45분"""


def _mk(t):
    return {"solution": re.sub(r"«(.*?)»", r"\1", t), "stub": re.sub(r"«(.*?)»", "____", t)}


def _wrong(t, a, b):
    """정답 코드에서 한 곳을 바꾼 그럴듯한 오답."""
    s = re.sub(r"«(.*?)»", r"\1", t)
    assert a in s, a
    return s.replace(a, b, 1)


SLEEP = (
    "import numpy as np\nfrom scipy import stats\n\n"
    "# 추가 수면 시간(시간): 같은 환자 10명이 두 약을 각각 먹었을 때\n"
    "drug1 = np.array([0.7, -1.6, -0.2, -1.2, -0.1, 3.4, 3.7, 0.8, 0.0, 2.0])\n"
    "drug2 = np.array([1.9, 0.8, 1.1, 0.1, -0.1, 4.4, 5.5, 1.6, 4.6, 3.4])\n"
)
GROUPS = (
    "import numpy as np\nfrom scipy import stats\n\n"
    "rng5 = np.random.default_rng(72)\n"
    "online = rng5.normal(74, 13, size=10).round(1)   # 온라인 분반 10명 (가상)\n"
    "offline = rng5.normal(66, 5, size=36).round(1)   # 대면 분반 36명 (가상)\n"
)

P1 = 'import numpy as np\n\nrng1 = np.random.default_rng(71)\nz1 = rng1.normal(0, 1, size=(100000, 4))   # 정규 모집단(μ=0, σ=1)에서 n=4 표본 10만 개\n\nxbar1 = z1.mean(axis=1)\ns1 = z1.std(axis=1, ddof=«1»)\nt1 = xbar1 / (s1 / np.sqrt(«4»))\nmiss_t = (np.«abs»(t1) > 1.96).mean()\n\nzz1 = xbar1 / (1 / np.sqrt(4))                # σ=1을 알 때\nmiss_z = (np.abs(zz1) > 1.96).mean()\n\nsmall = s1 < 0.5                               # s가 σ의 절반보다 작게 나온 표본\nfrac_small = small.mean()\nmiss_small = (np.abs(t1[small]) > 1.96).mean()\n'
P2 = SLEEP + '\nd2 = drug2 - drug1\nn2 = d2.size\ndbar = d2.mean()\nsd2 = d2.std(ddof=«1»)\nse2 = sd2 / np.sqrt(«n2»)\nt2 = «dbar» / se2\n'
P3 = SLEEP + '\nd3 = drug2 - drug1\nse3 = d3.std(ddof=1) / np.sqrt(10)\nt_crit = stats.t.«ppf»(0.975, df=«9»)\nci_t = (d3.mean() - t_crit * se3, d3.mean() + t_crit * se3)\nci_z = (d3.mean() - «1.96» * se3, d3.mean() + 1.96 * se3)\n'
P4 = SLEEP + '\nres_1 = stats.ttest_1samp(drug2 - drug1, «0»)\nres_rel = stats.«ttest_rel»(drug2, drug1)\nres_ind = stats.ttest_ind(drug2, drug1)   # 비교용: 짝을 무시한 경우\n'
P5 = GROUPS + '\nwelch = stats.ttest_ind(online, offline, equal_var=«False»)\npooled = stats.ttest_ind(online, offline)\nsd_on, sd_off = online.std(ddof=1), offline.std(ddof=«1»)\n'
P6_SOL = GROUPS + '\nn_a, n_b = online.size, offline.size\nv_a = online.var(ddof=1) / n_a\nv_b = offline.var(ddof=1) / n_b\nt6 = (online.mean() - offline.mean()) / np.sqrt(v_a + v_b)\ndf6 = (v_a + v_b) ** 2 / (v_a ** 2 / (n_a - 1) + v_b ** 2 / (n_b - 1))\np6 = 2 * stats.t.sf(abs(t6), df6)\n'

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 σ 대신 s로 나누면: 1.96 밖이 5%보다 많아진다
지난 수업의 구간 x̄ ± 1.96·σ/√n은 σ를 알 때의 이야기였습니다. 실제로는 σ를 모르니 표본표준편차 s를 넣습니다. 그러면 표준화한 값

$$ t=\\frac{\\bar x-\\mu}{s/\\sqrt n} $$

에서 **분모도 표본마다 흔들립니다.** s가 우연히 작게 나온 표본에서는 분모가 작아져 t가 크게 튑니다. 그래서 t의 분포는 정규분포보다 꼬리가 두껍고, 이것을 **자유도 n − 1의 t분포**라고 부릅니다(모집단이 정규일 때).

작은 예: 표본 {−0.1, 0.0, 0.1, 0.2}는 평균 0.05, s ≈ 0.13으로 아주 촘촘합니다. μ = 0이면 t = 0.05/(0.13/2) ≈ 0.77인데, 같은 평균이라도 s가 0.03이었다면 t는 3을 넘습니다. 분자는 그대로인데 분모 때문에 '1.96 밖'이 된 것입니다.""",
        "title": "n = 4에서 1.96 밖으로 나가는 비율",
        "level": "하",
        "prompt": "- 표준정규 모집단에서 크기 4인 표본 10만 개를 `z1`(100000행 × 4열)에 만들었다.\n- 행마다 표본표준편차 `s1`(n − 1로 나눔)을 구하고, t = x̄ / (s/√n)을 `t1`에 구하시오. (빈칸 2개)\n- |t| > 1.96인 비율 `miss_t`를 구하시오. (빈칸 1개)\n- σ = 1을 아는 경우의 비율 `miss_z`, s < 0.5인 표본의 비율 `frac_small`과 그 안에서 1.96 밖의 비율 `miss_small`은 작성되어 있다.",
        **_mk(P1),
        "wrong": _wrong(P1, "np.abs(t1) > 1.96", "t1 > 1.96"),
        "check": 'check("σ를 알 때 1.96 밖", round(float(miss_z), 3), 0.05)\ncheck("s로 나눴을 때 1.96 밖", round(float(miss_t), 3), 0.145)\ncheck("s < 0.5인 표본 비율", round(float(frac_small), 3), 0.137)\ncheck("그 표본에서 1.96 밖", round(float(miss_small), 2), 0.48)\n',
        "explain": "σ를 알면 1.96 밖은 약 5%인데, s로 나누면 약 14.5%로 세 배 가까이 됩니다. 원인은 s가 σ의 절반보다 작게 나온 약 14%의 표본으로, 그 안에서는 거의 절반이 1.96 밖입니다. `abs`를 빼면 오른쪽 꼬리만 세어 약 7%가 나오는데, 양쪽을 합쳐야 '1.96 밖'입니다. 5%가 나와야 할 자리에서 반쪽만 세면 결과가 그럴듯해 보여 더 위험합니다.",
        "hints": [
            "표본표준편차는 `ddof=1`, n은 4, '밖'은 양쪽이므로 절댓값을 씌웁니다.",
            "빈칸은 차례로 `1`, `4`, `abs`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 짝지은 자료는 차이 하나로 줄인다
같은 사람에게 두 처리를 모두 해 본 자료를 **짝지은 자료**라고 합니다. 이때는 사람마다 차이 d = (처리 2) − (처리 1)을 구해 **차이들의 1표본 문제**로 바꿉니다. "두 약의 효과가 같다"는 "차이의 모평균이 0이다"가 됩니다.

계산 순서를 말로 쓰면
1. 차이 n개의 평균 d̄
2. 차이의 표본표준편차 s(n − 1로 나눔)
3. 표준오차 SE = s/√n
4. t = (d̄ − 0) / SE, 자유도 n − 1

작은 예: 차이가 {1, 2, 3}이면 d̄ = 2, s = 1, SE = 1/√3 ≈ 0.577, t ≈ 3.46(자유도 2).""",
        "title": "수면 자료의 t를 손으로",
        "level": "하",
        "prompt": "- `drug1`, `drug2`는 환자 10명이 두 수면제를 각각 먹었을 때 약 없이 잔 날보다 더 잔 시간이다(Student 1908의 표).\n- 차이 `d2`의 표본표준편차 `sd2`(n − 1로 나눔), 표준오차 `se2`, t 통계량 `t2`를 구하시오. (빈칸 3개)",
        **_mk(P2),
        "wrong": _wrong(P2, "ddof=1", "ddof=0"),
        "check": 'check("차이의 평균", round(float(dbar), 3), 1.58)\ncheck("sd2", round(float(sd2), 4), 1.23)\ncheck("표준오차", round(float(se2), 4), 0.389)\ncheck("t", round(float(t2), 3), 4.062)\n',
        "explain": "차이 10개의 평균은 1.58시간, 표준오차는 0.389, t는 4.062입니다. 차이의 모평균이 0이라면 표준오차의 4배나 떨어진 평균은 아주 드뭅니다. `ddof=0`(n으로 나눔)을 쓰면 s = 1.167, t = 4.282가 되는데, 이것이 Student 이전에 흔히 쓰던 방식입니다. 작은 표본에서 n으로 나누면 퍼짐을 작게 잡아 증거를 부풀리게 됩니다.",
        "hints": [
            "표본표준편차는 n − 1로 나누고(`ddof=1`), 표준오차는 √n으로 나눕니다. t는 차이의 평균을 표준오차로 나눈 값입니다.",
            "빈칸은 차례로 `1`, `n2`, `dbar`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 t 임계값과 작은 표본의 신뢰구간: `stats.t.ppf`
σ를 모를 때의 95% 구간은 1.96 대신 **t분포의 임계값**을 씁니다.

$$ \\bar x \\pm t_{0.975,\\,n-1}\\times\\frac{s}{\\sqrt n} $$

`stats.t.ppf(q, df)`는 자유도 df인 t분포에서 아래쪽 넓이가 q가 되는 점입니다. 양쪽에 2.5%씩 남기므로 q = 0.975입니다.

```python
from scipy import stats
stats.t.ppf(0.975, df=3)     # 3.182  (n = 4)
stats.t.ppf(0.975, df=29)    # 2.045  (n = 30)
stats.norm.ppf(0.975)        # 1.960
```
자유도가 커질수록 임계값이 1.96에 다가갑니다. **자유도는 n이 아니라 n − 1**입니다. 평균을 구하는 데 자료의 정보 하나를 썼기 때문입니다.""",
        "title": "수면 자료의 95% 신뢰구간",
        "level": "중",
        "prompt": "- 수면 자료의 차이 `d3`에 대해 자유도 9의 t 임계값 `t_crit`를 `stats.t`로 구하시오. (빈칸 2개)\n- t 구간 `ci_t`와, 비교용으로 1.96을 쓴 구간 `ci_z`를 구하시오. (빈칸 1개)",
        **_mk(P3),
        "wrong": _wrong(P3, "df=9", "df=10"),
        "check": 'check("t 임계값", round(float(t_crit), 3), 2.262)\ncheck("t 구간", tuple(round(float(v), 3) for v in ci_t), (0.7, 2.46))\ncheck("1.96 구간", tuple(round(float(v), 3) for v in ci_z), (0.818, 2.342))\n',
        "explain": "자유도 9의 임계값은 2.262이고 구간은 [0.700, 2.460]입니다. 1.96을 쓰면 [0.818, 2.342]로 더 좁지만, 좁은 만큼 모평균을 덮는 비율이 95%에 못 미칩니다. `df=10`(n을 그대로)을 쓰면 임계값이 2.228로 조금 작아집니다. 차이는 작아 보여도 n이 작을수록 커지므로, 자유도 n − 1을 습관으로 만들어 두세요.",
        "hints": [
            "아래쪽 넓이로 점을 구하는 함수는 `ppf`이고, 자유도는 n − 1입니다. 비교 구간에는 정규분포의 값을 씁니다.",
            "빈칸은 차례로 `ppf`, `9`, `1.96`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 scipy의 t검정: `ttest_1samp`, `ttest_rel`, 그리고 짝을 무시하면
손으로 구한 t를 scipy로 확인합니다.

- `stats.ttest_1samp(x, popmean)`: 한 표본의 평균이 popmean과 다른지
- `stats.ttest_rel(a, b)`: 짝지은 두 표본. 내부에서 a − b의 1표본 t검정을 합니다
- `stats.ttest_ind(a, b)`: **서로 독립인** 두 집단

결과의 `.statistic`이 t, `.pvalue`가 양측 p값, `.df`가 자유도입니다.

짝지은 자료에 `ttest_ind`를 쓰면 "사람마다 원래 잠이 많고 적은 차이"가 그대로 잡음에 섞입니다. 같은 사람의 두 값이 함께 오르내릴수록(상관이 클수록) 차이를 쓰는 쪽이 훨씬 예민합니다.""",
        "title": "짝지은 t검정과 독립 t검정",
        "level": "중",
        "prompt": "- 수면 자료로 차이의 평균이 0인지 `ttest_1samp`로 검정해 `res_1`에 저장하시오. (빈칸 1개)\n- 같은 검정을 짝지은 두 표본 함수로 하여 `res_rel`에 저장하시오. (빈칸 1개)\n- 비교용으로 짝을 무시한 `ttest_ind` 결과 `res_ind`가 작성되어 있다.",
        **_mk(P4),
        "wrong": _wrong(P4, "stats.ttest_rel(drug2, drug1)", "stats.ttest_ind(drug2, drug1)"),
        "check": 'check("1표본 t", round(float(res_1.statistic), 3), 4.062)\ncheck("짝지은 t", round(float(res_rel.statistic), 3), 4.062)\ncheck("짝지은 p", round(float(res_rel.pvalue), 5), 0.00283)\ncheck("짝지은 자유도", int(res_rel.df), 9)\ncheck("독립 t (비교용)", round(float(res_ind.statistic), 3), 1.861)\n',
        "explain": "`ttest_1samp`와 `ttest_rel`은 t = 4.062, 양측 p = 0.00283으로 똑같습니다. 짝을 무시한 `ttest_ind`는 t = 1.861, p ≈ 0.079로 5% 기준에서 차이가 없다는 쪽으로 기웁니다. 자료는 같은데 결론이 바뀐 것은 짝지은 설계가 사람 사이의 큰 차이를 빼 주기 때문입니다. 함수 이름이 비슷해 `ttest_ind`를 쓰기 쉬우니, 자료가 '같은 사람의 두 번'인지 먼저 확인하세요.",
        "hints": [
            "차이의 모평균이 0인지 보므로 popmean은 0입니다. 짝지은(related) 두 표본 함수는 `ttest_rel`입니다.",
            "빈칸은 차례로 `0`, `ttest_rel`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 독립인 두 집단: Welch t검정
서로 다른 사람들로 된 두 집단의 평균을 비교할 때는 짝이 없으므로 차이를 만들 수 없습니다. 대신 두 평균의 차이를 그 차이의 표준오차로 나눕니다.

$$ t=\\frac{\\bar x_A-\\bar x_B}{\\sqrt{s_A^2/n_A+s_B^2/n_B}} $$

말로: "두 평균이 각자 흔들리는 만큼(분산)을 더한 것이 차이의 흔들림"입니다. 이 식은 두 집단의 분산이 달라도 되는 **Welch t검정**입니다. scipy의 `ttest_ind`는 기본값(`equal_var=True`)이 두 분산을 같다고 보고 하나로 합치는 옛 방식이라, 크기와 퍼짐이 다른 두 집단에서는 결과가 달라집니다. 요즘은 `equal_var=False`를 기본처럼 씁니다.""",
        "title": "온라인 분반과 대면 분반",
        "level": "중",
        "prompt": "- 가상의 두 분반 점수 `online`(10명, 점수가 넓게 퍼짐)과 `offline`(36명, 점수가 고름)이 있다.\n- Welch t검정 결과를 `welch`에 저장하시오. (빈칸 1개)\n- 비교용으로 분산을 합친 검정 `pooled`가 작성되어 있다. 두 분반의 표본표준편차 `sd_on`, `sd_off`를 구하시오. (빈칸 1개)",
        **_mk(P5),
        "wrong": _wrong(P5, "stats.ttest_ind(online, offline, equal_var=False)", "stats.ttest_ind(online, offline)"),
        "check": 'check("표본표준편차 두 개", (round(float(sd_on), 2), round(float(sd_off), 2)), (13.24, 4.17))\ncheck("Welch t", round(float(welch.statistic), 3), 1.328)\ncheck("Welch p", round(float(welch.pvalue), 4), 0.2151)\ncheck("합친 분산 p (비교용)", round(float(pooled.pvalue), 4), 0.0303)\n',
        "explain": "두 분반 평균은 71.9점과 66.3점으로 5.6점 차이가 납니다. Welch 검정은 t = 1.328, p = 0.215로 '우연으로 설명할 수 있다'는 쪽이고, 분산을 합친 기본 검정은 p = 0.030으로 차이가 있다고 말합니다. 작은 분반(10명)의 퍼짐(13.2)이 큰 분반(4.2)보다 훨씬 큰데, 합친 방식은 큰 분반의 작은 퍼짐에 끌려 온라인 평균의 흔들림을 작게 잡기 때문입니다. `equal_var=False`를 빼먹으면 오류 없이 이 과감한 답이 나오니, 두 집단의 크기와 표준편차를 먼저 보는 습관을 들이세요.",
        "hints": [
            "Welch 검정은 `equal_var` 인자를 거짓으로 둡니다. 표본표준편차는 n − 1로 나눕니다.",
            "빈칸은 차례로 `False`, `1`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 Welch t검정을 손으로: Welch–Satterthwaite 자유도
Welch t의 분모는 √(v_A + v_B)이고, 여기서 v_A = s_A²/n_A, v_B = s_B²/n_B는 각 평균의 분산 추정값입니다. 이 t의 분포는 근사적으로 t분포인데, 자유도가 정수가 아니라 다음 식으로 정해집니다.

$$ \\nu=\\frac{(v_A+v_B)^2}{\\dfrac{v_A^2}{n_A-1}+\\dfrac{v_B^2}{n_B-1}} $$

말로: 한쪽 평균의 분산이 압도적으로 크면 ν는 그쪽의 n − 1에 가깝고, 두 쪽이 비슷하면 n_A + n_B − 2에 가까워집니다.

양측 p값은 |t|보다 바깥쪽 넓이의 두 배입니다. `stats.t.sf(x, df)`는 x보다 위쪽 넓이(1 − cdf)입니다.
```python
2 * stats.t.sf(2.1, 15)    # |t| = 2.1, 자유도 15의 양측 p ≈ 0.053
```""",
        "title": "Welch t, 자유도, p값을 직접",
        "level": "상",
        "prompt": "- 앞 문제와 같은 `online`, `offline`으로 다음을 직접 계산하시오(`ttest_ind`를 쓰지 말 것).\n- 각 평균의 분산 추정값 `v_a`, `v_b`(n − 1로 나눈 분산 / n)와 Welch t `t6`(online − offline 순서)\n- Welch–Satterthwaite 자유도 `df6`\n- 양측 p값 `p6` (`stats.t.sf` 사용)",
        "stub": GROUPS + "\n# 직접 작성\n",
        "solution": P6_SOL,
        "wrong": P6_SOL.replace("p6 = 2 * stats.t.sf(abs(t6), df6)", "p6 = stats.t.sf(abs(t6), df6)"),
        "check": 'check("t6", round(float(t6), 3), 1.328)\ncheck("df6", round(float(df6), 2), 9.5)\ncheck("p6", round(float(p6), 4), 0.2151)\ncheck("scipy와 같은 p", bool(abs(float(p6) - float(stats.ttest_ind(online, offline, equal_var=False).pvalue)) < 1e-9), True)\n',
        "explain": "손으로 구한 t = 1.328, 자유도 9.50, 양측 p = 0.2151이 scipy의 Welch 결과와 같습니다. 자유도가 n_A + n_B − 2 = 44가 아니라 9.5인 것은 차이의 흔들림 대부분이 작은 온라인 분반에서 오기 때문입니다(그쪽 n − 1 = 9에 가까움). `2 *`를 빼면 한쪽 꼬리만 센 p = 0.108이 나옵니다. '다르다'를 묻는 양측 검정에서는 양쪽 꼬리를 모두 더해야 합니다.",
        "hints": [
            "`v_a = online.var(ddof=1) / n_a`, t는 평균 차이 / √(v_a + v_b), 자유도는 위 식 그대로. 양측이므로 `2 * stats.t.sf(abs(t6), df6)`.",
            "`n_a, n_b = online.size, offline.size`, `v_a = online.var(ddof=1) / n_a`, `v_b = offline.var(ddof=1) / n_b`, `t6 = (online.mean() - offline.mean()) / np.sqrt(v_a + v_b)`, `df6 = (v_a + v_b) ** 2 / (v_a ** 2 / (n_a - 1) + v_b ** 2 / (n_b - 1))`, `p6 = 2 * stats.t.sf(abs(t6), df6)`",
        ],
    },
]
