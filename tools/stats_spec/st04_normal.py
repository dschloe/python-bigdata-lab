"""통계 트랙 4: 정규분포 (창작 문제, 가상 숫자)"""
import re

SLUG = "st04_normal"
TITLE = "4. 정규분포"
PACKAGES = ["numpy", "scipy"]
PAPER = {
    "slug": "normal-de-moivre-gauss",
    "title": "정규분포: 이항의 극한과 오차의 법칙, de Moivre의 종 곡선과 Gauss의 최소제곱 정당화",
    "date": "2026-12-07",
}
INTRO = """\
**목표:** 정규분포의 밀도 식을 numpy로 직접 써서 `scipy.stats.norm`과 맞춰 보고, 누적확률(`cdf`)·꼬리확률(`sf`)·분위수(`ppf`)를 구합니다. 68-95-99.7 규칙과 z점수를 쓰고, 동전 던지기(이항분포)를 정규분포로 어림할 때 반 칸을 더하는 **연속성 보정**이 왜 필요한지 확인합니다.
**유형:** 통계 트랙 · **도구:** numpy, scipy.stats
**진행 방식:**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 직접 작성` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다.

> 짝이 되는 이론 글 **「정규분포: 이항의 극한과 오차의 법칙」**(daylang 논문 읽기)의 숫자(동전 100번에서 60번 이상 2.84%, 3600번에서 평균 ± 표준편차의 0.682688과 0.690688, 20번의 0.7368)를 코드로 다시 계산합니다.
> 이 수업부터 `scipy.stats`를 씁니다. 첫 실행 때 브라우저가 scipy를 받느라 조금 걸립니다.

**예상 시간:** 45분"""


def _mk(t):
    return {"solution": re.sub(r"«(.*?)»", r"\1", t), "stub": re.sub(r"«(.*?)»", "____", t)}


def _wrong(t, a, b):
    """정답 코드에서 한 곳을 바꾼 그럴듯한 오답."""
    s = re.sub(r"«(.*?)»", r"\1", t)
    assert a in s, a
    return s.replace(a, b, 1)


P1 = 'import numpy as np\nfrom scipy import stats\n\n\ndef normal_pdf(x, mu, sigma):\n    return np.exp(-(x - mu) ** 2 / («2 * sigma ** 2»)) / (sigma * np.sqrt(2 * np.pi))\n\n\nx1 = np.linspace(150, 190, 401)\nmine1 = normal_pdf(x1, 170, 6)\nscipy1 = stats.norm.«pdf»(x1, loc=170, scale=6)\npeak1 = float(normal_pdf(«170», 170, 6))\narea1 = float(mine1.sum() * (x1[1] - x1[0]))   # 막대 넓이의 합으로 어림한 넓이\n'
P2 = 'from scipy import stats\n\nmu2, sd2 = 170, 6\np_le180 = stats.norm.cdf(180, loc=mu2, scale=«sd2»)\np_160_180 = stats.norm.cdf(180, mu2, sd2) - stats.norm.«cdf»(160, mu2, sd2)\np_gt185 = stats.norm.«sf»(185, mu2, sd2)\nh90 = stats.norm.«ppf»(0.9, mu2, sd2)\n'
P3 = 'from scipy import stats\n\nrule = [round(float(stats.norm.cdf(k) - stats.norm.cdf(«-k»)), 4) for k in (1, 2, 3)]\n\nn3, mu3, sd3 = 3600, 1800, 30\nexact3 = stats.binom.cdf(1830, n3, 0.5) - stats.binom.cdf(«1769», n3, 0.5)    # 1770 이상 1830 이하\nplain3 = stats.norm.cdf(1830, mu3, sd3) - stats.norm.cdf(1770, mu3, sd3)       # 보정 없음\ncc3 = stats.norm.cdf(«1830.5», mu3, sd3) - stats.norm.cdf(«1769.5», mu3, sd3)  # 연속성 보정\n'
P4 = 'from scipy import stats\n\nmu4, sd4 = 65, 12\nz_89 = (89 - mu4) / «sd4»\ntop_share = stats.norm.«sf»(z_89)              # 89점보다 높은 사람의 비율\ncut_top5 = mu4 + sd4 * stats.norm.ppf(«0.95»)  # 상위 5%가 되는 점수\nback = (cut_top5 - mu4) / sd4\n'
P5 = 'from scipy import stats\n\nn5, p5 = 100, 0.5\nmu5, sd5 = n5 * p5, (n5 * p5 * (1 - p5)) ** 0.5\n\nexact5 = stats.binom.sf(«59», n5, p5)          # P(X >= 60)\nplain5 = stats.norm.sf(60, mu5, sd5)           # 보정 없음\ncc5 = stats.norm.sf(«59.5», mu5, sd5)          # 연속성 보정\np50 = stats.binom.«pmf»(50, n5, p5)            # 정확히 50번\n'
P6_SOL = 'from scipy import stats\n\n\ndef exact_between(a, b, n, p):\n    return float(stats.binom.cdf(b, n, p) - stats.binom.cdf(a - 1, n, p))\n\n\ndef normal_between(a, b, n, p):\n    mu = n * p\n    sd = (n * p * (1 - p)) ** 0.5\n    return float(stats.norm.cdf(b + 0.5, mu, sd) - stats.norm.cdf(a - 0.5, mu, sd))\n\n\nres20 = (exact_between(8, 12, 20, 0.5), normal_between(8, 12, 20, 0.5))\nres10 = (exact_between(4, 6, 10, 0.5), normal_between(4, 6, 10, 0.5))\n'

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 종 모양의 식: 정규분포의 밀도
평균 $\\mu$, 표준편차 $\\sigma$인 **정규분포** $N(\\mu, \\sigma^2)$의 밀도(확률밀도함수)는

$$f(x) = \\frac{1}{\\sigma\\sqrt{2\\pi}} \\exp\\!\\left(-\\frac{(x-\\mu)^2}{2\\sigma^2}\\right)$$

입니다. 말로 읽으면:
- 지수 안: 평균에서 떨어진 거리를 **표준편차 단위로 잰 것의 제곱**에 −1/2을 곱한 것. 멀어질수록 빠르게 작아집니다.
- 앞의 상수 $1/(\\sigma\\sqrt{2\\pi})$: 곡선 아래 전체 넓이를 1로 맞추는 값. σ가 크면 곡선이 넓게 퍼지는 대신 낮아집니다.

밀도의 값 자체는 확률이 아닙니다. **넓이**가 확률입니다. 촘촘한 점에서 밀도 × 간격을 더하면 넓이를 어림할 수 있습니다.

scipy에서는 `stats.norm.pdf(x, loc=평균, scale=표준편차)`입니다. `scale`에 들어가는 것은 분산이 아니라 **표준편차**입니다.""",
        "title": "밀도 식을 직접 쓰기",
        "level": "하",
        "prompt": "- 정규분포 밀도를 계산하는 함수 `normal_pdf(x, mu, sigma)`를 완성하시오. (빈칸 1개)\n- 키 분포 N(170, 6²)에서 150~190cm 점 401개의 밀도를 직접 계산한 `mine1`과 scipy로 계산한 `scipy1`을 비교하시오. (빈칸 1개)\n- 평균 위치의 밀도 `peak1`을 구하시오. (빈칸 1개)",
        **_mk(P1),
        "wrong": _wrong(P1, "(sigma * np.sqrt(2 * np.pi))", "np.sqrt(2 * np.pi * sigma)"),
        "check": 'check("scipy와 같은가", bool(np.allclose(mine1, scipy1)), True)\ncheck("꼭대기 높이 1/(σ√(2π))", round(peak1, 5), 0.06649)\ncheck("150~190cm의 넓이", round(area1, 4), 0.9992)\n',
        "explain": "직접 쓴 식이 scipy와 모든 점에서 맞고, 평균에서의 높이는 $1/(6\\sqrt{2\\pi}) \\approx 0.0665$입니다. 150~190cm는 평균 ± 3.33σ라서 넓이가 0.999 정도입니다. 앞의 상수를 $\\sqrt{2\\pi\\sigma}$로 쓰면 곡선 모양은 그대로인데 높이가 √6배 커져 넓이가 1이 아니게 됩니다. 모양만 보는 그래프로는 안 보이는 실수라서 넓이를 확인하는 습관이 필요합니다.",
        "hints": [
            "지수 안의 분모는 '분산의 두 배'입니다. scipy의 밀도 함수 이름과, 꼭대기가 있는 x 위치(평균)를 쓰세요.",
            "빈칸은 차례로 `2 * sigma ** 2`, `pdf`, `170`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 넓이 읽기: `cdf`, `sf`, `ppf`
- `cdf(x)`(누적분포함수): $P(X \\le x)$, 곧 x **왼쪽** 넓이
- `sf(x)`(survival function): $P(X > x) = 1 - \\text{cdf}(x)$, x **오른쪽** 넓이. 작은 꼬리확률은 `1 - cdf`보다 `sf`가 정확합니다.
- `ppf(q)`(분위수): 왼쪽 넓이가 q가 되는 x. cdf의 역함수입니다.
- 구간 확률 $P(a < X \\le b) = \\text{cdf}(b) - \\text{cdf}(a)$

연속분포에서는 한 점의 확률이 0이라 $P(X < x)$와 $P(X \\le x)$가 같습니다(이산분포에서는 다릅니다, 문제 3·5).

```python
from scipy import stats
stats.norm.cdf(0)        # 0.5
stats.norm.ppf(0.5)      # 0.0
```""",
        "title": "키 분포에서 넓이 읽기",
        "level": "하",
        "prompt": "- 키가 N(170, 6²)를 따른다고 합시다(가상의 집단).\n- 180cm 이하인 비율 `p_le180`, 160~180cm인 비율 `p_160_180`, 185cm 초과인 비율 `p_gt185`를 구하시오. (빈칸 3개)\n- 아래에서 90%가 되는 키 `h90`을 구하시오. (빈칸 1개)",
        **_mk(P2),
        "wrong": _wrong(P2, "scale=sd2)", "scale=sd2 ** 2)"),
        "check": 'check("180cm 이하", round(float(p_le180), 4), 0.9522)\ncheck("160~180cm", round(float(p_160_180), 4), 0.9044)\ncheck("185cm 초과", round(float(p_gt185), 4), 0.0062)\ncheck("아래 90% 지점", round(float(h90), 2), 177.69)\n',
        "explain": "180cm는 평균보다 10cm, 곧 1.67σ 위라서 그 아래가 95.2%이고, 160~180cm에 약 90%가 들어갑니다. 185cm 초과는 2.5σ 위라 0.6%뿐입니다. `scale=sd2 ** 2`처럼 분산 36을 넣으면 표준편차가 36cm인 아주 납작한 분포가 되어 180cm 이하가 61%로 줄어듭니다. 수식에서 $N(\\mu, \\sigma^2)$로 분산을 쓰는 표기와 scipy의 `scale`(표준편차)이 달라서 생기는 대표적인 실수입니다.",
        "hints": [
            "`scale`에는 표준편차를 넣습니다. 구간은 cdf의 차, 오른쪽 꼬리는 `sf`, 분위수는 `ppf`입니다.",
            "빈칸은 차례로 `sd2`, `cdf`, `sf`, `ppf`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 68-95-99.7, 그리고 막대와 곡선의 경계
정규분포에서 평균 ± 1σ, ± 2σ, ± 3σ 안의 넓이는 각각 약 68.27%, 95.45%, 99.73%입니다. 표준정규분포 $N(0, 1)$에서 $\\text{cdf}(k) - \\text{cdf}(-k)$로 바로 구할 수 있습니다.

de Moivre는 1730년대에 동전을 많이 던졌을 때 앞면 수(이항분포)의 막대들이 이 곡선을 따른다는 것을 보였습니다. 동전 3600번이면 평균 1800, 표준편차 $\\sqrt{3600 \\times 0.5 \\times 0.5} = 30$입니다.

여기서 조심할 점: 이항분포의 막대 k는 **k − 0.5부터 k + 0.5까지** 폭 1짜리 넓이를 차지합니다. 그래서 '1770 이상 1830 이하'인 막대 61개의 넓이를 곡선으로 읽으려면 1769.5부터 1830.5까지 읽어야 합니다. 이렇게 양 끝에 반 칸씩 더하는 것을 **연속성 보정**이라 합니다.

이산분포의 cdf는 '이하'입니다. 그래서 $P(a \\le X \\le b) = \\text{cdf}(b) - \\text{cdf}(a - 1)$입니다. `cdf(a)`를 빼면 a 자신까지 빠집니다.""",
        "title": "동전 3600번, 평균 ± 표준편차",
        "level": "중",
        "prompt": "- 표준정규분포에서 ±1, ±2, ±3 안의 넓이를 소수 넷째 자리로 반올림한 리스트 `rule`을 만드시오. (빈칸 1개)\n- 공정한 동전 3600번에서 앞면이 1770번 **이상** 1830번 **이하**일 정확한 확률 `exact3`을 구하시오. (빈칸 1개)\n- 보정 없는 정규 넓이 `plain3`(작성되어 있음)과 연속성 보정을 한 정규 넓이 `cc3`를 비교하시오. (빈칸 2개)",
        **_mk(P3),
        "wrong": _wrong(P3, "stats.binom.cdf(1769", "stats.binom.cdf(1770"),
        "check": 'check("68-95-99.7", rule, [0.6827, 0.9545, 0.9973])\ncheck("정확한 이항 확률", round(float(exact3), 6), 0.690688)\ncheck("보정 없는 정규 넓이", round(float(plain3), 6), 0.682689)\ncheck("보정한 정규 넓이", round(float(cc3), 6), 0.690688)\n',
        "explain": "막대 61개의 정확한 합은 0.690688이고, 곡선을 ±30까지만 읽으면 0.682689로 0.008 모자랍니다. 양 끝에 반 칸씩 더해 ±30.5까지 읽으면 정확한 값과 소수 여섯째 자리까지 같습니다. de Moivre의 책에 인쇄된 0.682688은 보정 없이 곡선 넓이를 읽은 값과 맞습니다(이론 글 5절). `cdf(1770)`을 빼면 1770번인 막대 하나가 빠져 약 0.683이 됩니다. '이상'을 '초과'로 바꿔 계산한 셈입니다.",
        "hints": [
            "대칭인 두 경계는 k와 −k입니다. '1770 이상'이면 1769 이하를 빼야 하고, 보정한 경계는 양 끝에서 반 칸씩 바깥입니다.",
            "빈칸은 차례로 `-k`, `1769`, `1830.5`, `1769.5`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 z점수로 표준정규분포에 옮기기
$X \\sim N(\\mu, \\sigma^2)$이면 $Z = (X - \\mu)/\\sigma$는 표준정규분포 $N(0, 1)$을 따릅니다. 그래서 어떤 정규분포의 질문도 z로 바꾸면 표 하나(또는 `stats.norm` 기본값)로 답할 수 있습니다.

- 'x보다 높은 사람의 비율' = $P(Z > z)$ = `stats.norm.sf(z)`
- '상위 5%가 되는 점수' = 왼쪽 넓이가 0.95인 z를 찾아 $\\mu + z\\sigma$로 되돌림

1강의 z점수는 **자료**를 표준화했고, 여기서는 **분포**를 표준화합니다. 같은 식이지만 여기서는 μ와 σ가 자료에서 구한 값이 아니라 분포의 모수입니다.""",
        "title": "시험 점수의 상위 비율",
        "level": "중",
        "prompt": "- 어느 시험 점수가 N(65, 12²)를 따른다고 합시다(가상).\n- 89점의 z점수 `z_89`를 구하시오. (빈칸 1개)\n- 89점보다 높은 사람의 비율 `top_share`를 구하시오. (빈칸 1개)\n- 상위 5%가 되는 점수 `cut_top5`를 구하시오. (빈칸 1개)",
        **_mk(P4),
        "wrong": _wrong(P4, "stats.norm.sf(z_89)", "stats.norm.cdf(z_89)"),
        "check": 'check("z점수", round(float(z_89), 4), 2.0)\ncheck("89점보다 높은 비율", round(float(top_share), 4), 0.0228)\ncheck("상위 5% 점수", round(float(cut_top5), 2), 84.74)\ncheck("그 점수의 z", round(float(back), 4), 1.6449)\n',
        "explain": "89점은 평균보다 24점, 곧 2σ 위라서 더 높은 사람은 약 2.3%입니다(68-95-99.7에서 95%의 바깥 5%를 반으로 나눈 2.5%와 비슷). 상위 5%는 z = 1.645, 점수로 약 84.7점입니다. `cdf(z_89)`를 쓰면 89점 **이하**의 비율 97.7%가 나옵니다. '높은 사람'은 오른쪽 넓이라는 것을 그림으로 그려 보면 헷갈리지 않습니다.",
        "hints": [
            "z는 (점수 − 평균) / 표준편차입니다. 오른쪽 넓이는 `sf`, 상위 5%는 왼쪽 넓이가 0.95인 지점입니다.",
            "빈칸은 차례로 `sd4`, `sf`, `0.95`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 '60번 이상'을 정확히, 그리고 곡선으로
공정한 동전을 100번 던져 앞면이 60번 이상 나오면 동전을 의심해야 할까요? 앞면 수 $X \\sim B(100, 0.5)$, 평균 50, 표준편차 5입니다.

- 정확한 값: $P(X \\ge 60) = P(X > 59)$. scipy의 이산분포 `sf(k)`는 $P(X > k)$이므로 `binom.sf(59, ...)`입니다. `sf(60)`은 60번을 빼 버립니다.
- 정규 어림: 막대 60은 59.5부터 시작하므로 연속성 보정을 하면 `norm.sf(59.5, ...)`, 보정 없이 60부터 읽으면 막대 60의 왼쪽 절반을 놓칩니다.

| 계산 | '60 이상'의 경계 |
|---|---|
| 이항 `sf` | 59 (그보다 큰 값) |
| 정규, 보정 | 59.5 |
| 정규, 보정 없음 | 60 |""",
        "title": "동전 100번에 앞면 60번",
        "level": "중",
        "prompt": "- 공정한 동전 100번에서 앞면이 **60번 이상**일 정확한 확률 `exact5`를 `stats.binom.sf`로 구하시오. (빈칸 1개)\n- 보정 없는 정규 어림 `plain5`(작성되어 있음)와 연속성 보정을 한 정규 어림 `cc5`를 구하시오. (빈칸 1개)\n- 정확히 50번일 확률 `p50`을 구하시오. (빈칸 1개)",
        **_mk(P5),
        "wrong": _wrong(P5, "stats.binom.sf(59,", "stats.binom.sf(60,"),
        "check": 'check("정확한 P(X ≥ 60)", round(float(exact5), 4), 0.0284)\ncheck("정규, 보정 없음", round(float(plain5), 4), 0.0228)\ncheck("정규, 연속성 보정", round(float(cc5), 4), 0.0287)\ncheck("보정 어림 / 정확", round(float(cc5 / exact5), 2), 1.01)\ncheck("정확히 50번", round(float(p50), 4), 0.0796)\n',
        "explain": "정확한 값은 2.84%로 35번에 한 번쯤 있는 일입니다. 연속성 보정 어림 2.87%는 정확한 값과 1% 차이뿐이지만, 보정 없이 60부터 읽으면 2.28%로 20%나 작게 나옵니다. 가장 그럴듯한 50번조차 7.96%라는 것도 눈여겨보세요. `binom.sf(60)`은 $P(X > 60) = P(X \\ge 61)$이라 2.84%가 1.76%로 줄어듭니다. 이산분포에서 `sf(k)`가 'k 초과'라는 것을 기억하세요. 이론 글 1절과 6절의 숫자입니다.",
        "hints": [
            "이산분포의 `sf(k)`는 'k보다 큰' 확률입니다. 60 이상이면 몇보다 큰가요? 보정한 경계는 60에서 반 칸 왼쪽입니다. 한 점의 확률은 `pmf`입니다.",
            "빈칸은 차례로 `59`, `59.5`, `pmf`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 종합: 작은 n에서 연속성 보정
n이 크면 막대 하나의 폭(1)이 표준편차에 비해 아주 작아서 보정을 하든 안 하든 차이가 작습니다. n이 작으면 막대가 굵어서 반 칸이 큰 차이를 만듭니다.

공정한 동전 20번: 평균 10, 표준편차 $\\sqrt{5} \\approx 2.236$. 평균 ± 1σ(7.76~12.24) 안의 정수는 8, 9, 10, 11, 12입니다. 이 막대 다섯 개의 넓이는 7.5부터 12.5까지입니다.

일반적인 함수로 만들어 두면 n과 범위를 바꿔 가며 비교할 수 있습니다.
- `exact_between(a, b, n, p)`: $P(a \\le X \\le b)$를 이항분포로 정확히
- `normal_between(a, b, n, p)`: 같은 확률을 평균 np, 표준편차 $\\sqrt{np(1-p)}$인 정규분포로, **연속성 보정을 해서**""",
        "title": "동전 20번과 10번에서 보정의 효과",
        "level": "상",
        "prompt": "- 정수 a 이상 b 이하일 확률을 이항분포로 정확히 돌려주는 함수 `exact_between(a, b, n, p)`를 작성하시오(float).\n- 같은 확률을 연속성 보정을 한 정규 어림으로 돌려주는 함수 `normal_between(a, b, n, p)`를 작성하시오(float).\n- 동전 20번에서 8~12번: `res20 = (exact_between(8, 12, 20, 0.5), normal_between(8, 12, 20, 0.5))`\n- 동전 10번에서 4~6번: `res10 = (exact_between(4, 6, 10, 0.5), normal_between(4, 6, 10, 0.5))`",
        "stub": "from scipy import stats\n\n# 직접 작성\n",
        "solution": P6_SOL,
        "wrong": P6_SOL.replace("cdf(a - 0.5, mu, sd)", "cdf(a + 0.5, mu, sd)"),
        "check": 'check("동전 20번, 8~12번 (정확, 어림)", tuple(round(v, 4) for v in res20), (0.7368, 0.7364))\ncheck("동전 10번, 4~6번 (정확, 어림)", tuple(round(v, 5) for v in res10), (0.65625, 0.65722))\ncheck("동전 3600번, 1770~1830번 어림", round(normal_between(1770, 1830, 3600, 0.5), 6), 0.690688)\ncheck("한 점: 동전 100번에 정확히 50번 어림", round(normal_between(50, 50, 100, 0.5), 4), 0.0797)\n',
        "explain": "동전 20번에서 8~12번의 정확한 확률은 0.7368이고, 보정한 어림은 0.7364로 거의 같습니다. 보정 없이 ±1σ 넓이를 읽으면 0.6827이라 0.054나 모자랍니다. 10번에서는 정확 0.65625, 보정 0.65722입니다. 보정을 하면 한 점의 확률(정확히 50번)도 곡선으로 어림할 수 있습니다(폭 1짜리 넓이). 아래 경계를 `a + 0.5`로 쓰면 맨 왼쪽 막대를 통째로 빼서 20번 예가 약 0.62가 됩니다. '막대 k는 k − ½부터 k + ½까지'라는 그림 하나로 양쪽 부호가 정해집니다. 이론 글 5절의 n = 20, n = 10 숫자를 다시 얻었습니다.",
        "hints": [
            "정확한 값은 `stats.binom.cdf(b, n, p) - stats.binom.cdf(a - 1, n, p)`, 어림은 `stats.norm.cdf(b + 0.5, mu, sd) - stats.norm.cdf(a - 0.5, mu, sd)`입니다. 둘 다 `float(...)`로 감싸세요.",
            "`def exact_between(a, b, n, p): return float(stats.binom.cdf(b, n, p) - stats.binom.cdf(a - 1, n, p))`, `def normal_between(a, b, n, p):` 안에서 `mu = n * p`, `sd = (n * p * (1 - p)) ** 0.5`, `return float(stats.norm.cdf(b + 0.5, mu, sd) - stats.norm.cdf(a - 0.5, mu, sd))`. 그다음 `res20`, `res10`을 문제대로 구합니다.",
        ],
    },
]
