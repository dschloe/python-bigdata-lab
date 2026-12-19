"""통계 트랙 3: 이항분포와 큰수의 법칙 (창작 문제, 가상 숫자)"""
import re

SLUG = "st03_binomial_lln"
TITLE = "3. 이항분포와 큰수의 법칙"
PACKAGES = ["numpy"]
PAPER = {
    "slug": "bernoulli-1713-law-of-large-numbers",
    "title": "이항분포와 큰수의 법칙: 몇 번 해 봐야 믿을 수 있을까, Bernoulli의 시행 수 25550",
    "date": "2026-12-03",
}
INTRO = """\
**목표:** 성공·실패 두 결과뿐인 시행을 n번 했을 때 성공 횟수의 분포(이항분포)를 `math.comb`로 직접 계산하고, 평균 np와 분산 np(1 − p)를 확인합니다. 전환율 6%짜리 광고를 100명에게 보였을 때 관찰값이 얼마나 흔들리는지 계산하고, 시행을 늘리면 비율이 참값으로 모이는 모습(큰수의 법칙)과 그 속도(√n 규칙)를 봅니다.
**유형:** 통계 트랙 · **도구:** numpy, math
**진행 방식:**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 직접 작성` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다.

> 짝이 되는 이론 글 **「이항분포와 큰수의 법칙」**(daylang 논문 읽기)에 나온 숫자(n = 4, p = 0.6의 분포표, 전환율 예의 29%, 제곱근 규칙의 표준편차)를 코드로 다시 계산합니다. 숫자는 모두 가상의 예입니다.

**예상 시간:** 45분"""


def _mk(t):
    return {"solution": re.sub(r"«(.*?)»", r"\1", t), "stub": re.sub(r"«(.*?)»", "____", t)}


def _wrong(t, a, b):
    """정답 코드에서 한 곳을 바꾼 그럴듯한 오답."""
    s = re.sub(r"«(.*?)»", r"\1", t)
    assert a in s, a
    return s.replace(a, b, 1)


P1 = 'import math\n\n\ndef binom_pmf(k, n, p):\n    return math.«comb»(n, k) * p ** k * (1 - p) ** («n - k»)\n\n\ntable1 = [round(binom_pmf(k, 4, 0.6), 4) for k in range(«5»)]\ntotal1 = sum(binom_pmf(k, 4, 0.6) for k in range(5))\n'
P2 = 'import math\n\nimport numpy as np\n\nn2, p2 = 4, 0.6\nk2 = np.arange(n2 + 1)\npmf2 = np.array([math.comb(n2, k) * p2 ** k * (1 - p2) ** (n2 - k) for k in k2])\n\nmean2 = (k2 * pmf2).«sum»()\nvar2 = ((k2 - «mean2») ** 2 * pmf2).sum()\nformula2 = (n2 * p2, n2 * p2 * («1 - p2»))\n'
P3 = 'import math\n\n\ndef binom_pmf(k, n, p):\n    return math.comb(n, k) * p ** k * (1 - p) ** (n - k)\n\n\nn3, p3 = 100, 0.06\nexactly6 = binom_pmf(6, n3, p3)\nlow3 = sum(binom_pmf(k, n3, p3) for k in range(0, «4»))         # 3명 이하\nhigh3 = sum(binom_pmf(k, n3, p3) for k in range(«9», n3 + 1))   # 9명 이상\nfar3 = low3 «+» high3\nwithin3 = sum(binom_pmf(k, n3, p3) for k in range(5, 8))        # 5~7명\n'
P4 = 'import numpy as np\n\nrng4 = np.random.default_rng(3104)\nN4 = 10000\nbuy = (rng4.random(N4) «<» 0.06).astype(int)   # 1이면 구매\n\nrunning4 = np.cumsum(buy) / np.arange(1, N4 + 1)\nat4 = {n: float(running4[«n - 1»]) for n in (10, 100, 1000, 10000)}\n'
P5 = 'import math\n\nimport numpy as np\n\np5 = 0.6\nns5 = [100, 400, 1600, 6400]\nsd_theory = [math.sqrt(p5 * (1 - p5) / «n») for n in ns5]\n\nrng5 = np.random.default_rng(3105)\nprops100 = rng5.binomial(100, p5, size=20000) / 100\nprops400 = rng5.binomial(«400», p5, size=20000) / 400\nshrink = float(props100.std() / props400.«std»())\n'
P6_SOL = 'import math\n\n\ndef log_pmf(k, n, p):\n    return (math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)\n            + k * math.log(p) + (n - k) * math.log(1 - p))\n\n\ndef p_between(n, lo, hi, p):\n    return sum(math.exp(log_pmf(k, n, p)) for k in range(lo, hi + 1))\n\n\ninside = [p_between(n, 5 * n // 100, 7 * n // 100, 0.06) for n in (100, 1000, 10000)]\noutside_10000 = 1 - inside[2]\n'

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 이항분포: 성공 횟수의 분포
성공 확률이 $p$인 시행을 **서로 독립으로** $n$번 할 때 성공 횟수 $X$가 $k$일 확률은

$$P(X = k) = \\binom{n}{k}\\, p^k (1-p)^{n-k}, \\qquad k = 0, 1, \\dots, n$$

입니다. 말로 풀면: 성공 $k$번·실패 $n-k$번이 **특정한 순서로** 나올 확률은 $p^k(1-p)^{n-k}$이고, 그런 순서가 $\\binom{n}{k}$가지(n자리 중 성공 자리 k개를 고르는 방법 수) 있으므로 곱합니다. 이것을 $X \\sim B(n, p)$라 씁니다.

작은 예: 동전 3번($p = 1/2$)에서 앞면 2번은 (앞앞뒤, 앞뒤앞, 뒤앞앞) 3가지 × $(1/2)^3$ = 3/8.

`math.comb(n, k)`는 순서를 따지지 않는 조합의 수, `math.perm(n, k)`는 순서까지 따지는 순열의 수입니다. 자리를 '고르기'만 하므로 조합입니다.
```python
import math
math.comb(3, 2), math.perm(3, 2)   # (3, 6)
```""",
        "title": "n = 4, p = 0.6의 분포표",
        "level": "하",
        "prompt": "- 이항분포의 확률 $P(X=k)$를 돌려주는 함수 `binom_pmf(k, n, p)`를 완성하시오. (빈칸 2개)\n- n = 4, p = 0.6에서 k = 0, 1, 2, 3, 4의 확률을 소수 넷째 자리로 반올림한 리스트 `table1`을 만드시오. (빈칸 1개)\n- 다섯 확률의 합 `total1`이 1인지 확인합니다. (작성되어 있음)",
        **_mk(P1),
        "wrong": _wrong(P1, "math.comb(n, k)", "math.perm(n, k)"),
        "check": 'check("분포표", table1, [0.0256, 0.1536, 0.3456, 0.3456, 0.1296])\ncheck("확률의 합", round(total1, 10), 1.0)\ncheck("P(X=3), n=10, p=0.5", round(binom_pmf(3, 10, 0.5), 4), 0.1172)\n',
        "explain": "k = 2와 3이 0.3456으로 같고 가장 큽니다. 평균 2.4가 그 사이에 있기 때문입니다. 모두 더하면 1이 되는 것은 이항정리 $(p + (1-p))^n = 1$ 그대로입니다. `math.perm`을 쓰면 같은 성공 자리 집합을 순서만 바꿔 여러 번 세어 합이 1을 크게 넘습니다. 확률표를 만들면 합이 1인지부터 확인하는 습관이 이런 실수를 잡아 줍니다.",
        "hints": [
            "n자리 중 성공 자리 k개를 고르는 조합의 수 함수와, 실패 횟수인 지수입니다. k는 0부터 4까지 다섯 개입니다.",
            "빈칸은 차례로 `comb`, `n - k`, `5`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 평균 np, 분산 np(1 − p)
확률분포의 **평균**(기댓값)은 값에 확률을 곱해 더한 것 $E[X] = \\sum k\\,P(X=k)$이고, **분산**은 평균에서 떨어진 거리의 제곱을 확률로 평균한 것 $Var(X) = \\sum (k - E[X])^2 P(X=k)$입니다. 1강의 표본분산과 같은 생각인데, 자료의 개수 대신 확률을 가중치로 씁니다.

이항분포에서는 이 합이 간단한 식이 됩니다.

$$E[X] = np, \\qquad Var(X) = np(1-p)$$

이유를 말로 하면: $X$는 '한 번 시행에서 성공이면 1, 아니면 0'인 값 $n$개의 합이고, 그 하나하나의 평균이 $p$, 분산이 $p(1-p)$이며, 독립인 값의 합은 평균도 분산도 더해집니다.

분산을 계산할 때 $\\sum k^2 P(X=k)$로 멈추면 그것은 $E[X^2]$이지 분산이 아닙니다. 분산 $= E[X^2] - (E[X])^2$입니다.""",
        "title": "분포표에서 평균과 분산",
        "level": "하",
        "prompt": "- `pmf2`는 n = 4, p = 0.6의 확률 다섯 개입니다.\n- 분포표로 평균 `mean2`와 분산 `var2`를 구하시오. (빈칸 2개)\n- 식 np와 np(1 − p)로 구한 값을 `formula2`에 튜플로 저장하시오. (빈칸 1개)",
        **_mk(P2),
        "wrong": _wrong(P2, "((k2 - mean2) ** 2 * pmf2)", "(k2 ** 2 * pmf2)"),
        "check": 'check("평균", round(float(mean2), 4), 2.4)\ncheck("분산", round(float(var2), 4), 0.96)\ncheck("식으로 구한 값", tuple(round(float(v), 4) for v in formula2), (2.4, 0.96))\ncheck("표준편차", round(float(var2) ** 0.5, 4), 0.9798)\n',
        "explain": "분포표에서 직접 더한 평균 2.4와 분산 0.96이 식 $np = 4 \\times 0.6$, $np(1-p) = 4 \\times 0.6 \\times 0.4$와 정확히 맞습니다. 평균을 빼지 않고 $k^2$에 확률을 곱해 더하면 $E[X^2] = 6.72$가 나옵니다. 여기서 $2.4^2 = 5.76$을 빼야 0.96이 됩니다. 이름은 둘 다 '제곱의 평균'처럼 들려서 헷갈리기 쉽습니다.",
        "hints": [
            "평균은 값 × 확률의 합, 분산은 (값 − 평균)² × 확률의 합입니다. 실패 확률은 1 − p입니다.",
            "빈칸은 차례로 `sum`, `mean2`, `1 - p2`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 '이하'와 '이상'을 정확한 범위로
광고 하나의 진짜 전환율이 6%라고 합시다(가상의 숫자). 100명에게 보였을 때 구매자 수 $X \\sim B(100, 0.06)$이고 평균은 6명입니다. 그런데 관찰값이 6%에서 꽤 멀리 떨어질 확률은 얼마나 될까요?

- '관찰 전환율 3% 이하' = $X \\le 3$ = $X \\in \\{0, 1, 2, 3\\}$
- '9% 이상' = $X \\ge 9$ = $X \\in \\{9, 10, \\dots, 100\\}$

정수 범위를 `range`로 옮길 때가 실수가 가장 잦은 곳입니다. `range(a, b)`는 a부터 **b − 1까지**이므로 'k 이하'는 `range(0, k + 1)`입니다.

```python
list(range(0, 3))   # [0, 1, 2]  ← '2 이하'
```""",
        "title": "전환율 6%, 100명에게 보이면",
        "level": "중",
        "prompt": "- n = 100, p = 0.06입니다.\n- 정확히 6명이 살 확률 `exactly6`은 작성되어 있습니다.\n- 3명 이하일 확률 `low3`, 9명 이상일 확률 `high3`를 구하시오. (빈칸 2개)\n- 관찰 전환율이 3% 이하이거나 9% 이상일 확률 `far3`를 구하시오. (빈칸 1개)\n- 5~7명일 확률 `within3`도 함께 봅니다. (작성되어 있음)",
        **_mk(P3),
        "wrong": _wrong(P3, "range(0, 4)", "range(0, 3)"),
        "check": 'check("정확히 6명", round(exactly6, 4), 0.1657)\ncheck("3명 이하", round(low3, 4), 0.1430)\ncheck("9명 이상", round(high3, 4), 0.1463)\ncheck("3% 이하 또는 9% 이상", round(far3, 4), 0.2893)\ncheck("5~7명", round(within3, 4), 0.4716)\n',
        "explain": "진짜 전환율이 6%여도 100명만 보면 약 29%의 확률로 3% 이하이거나 9% 이상인 숫자가 나옵니다. 정확히 6명일 확률은 16.6%뿐이고, 5~7명 안에 들 확률도 절반이 안 됩니다(47.2%). 그러니 100명짜리 실험의 '9%'를 보고 광고가 좋아졌다고 판단하기는 이릅니다. `range(0, 3)`으로 쓰면 3명인 경우를 빠뜨려 '3 미만'을 계산하게 되고 확률이 약 0.21로 줄어듭니다. 이론 글의 1절이 이 숫자들을 씁니다.",
        "hints": [
            "`range`는 끝값을 포함하지 않습니다. 0~3명을 모두 넣으려면 끝을 몇으로 써야 할까요? 9명 이상은 9부터 시작합니다. '또는'인 두 사건은 겹치지 않으니 확률을 더합니다.",
            "빈칸은 차례로 `4`, `9`, `+`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 큰수의 법칙: 비율이 참값으로 모인다
성공 확률 $p$인 시행을 독립으로 되풀이하면, 시행 수 $n$이 커질수록 성공 비율 $X/n$이 $p$ 근처에 머물 확률이 1로 갑니다. 이것이 (약한) **큰수의 법칙**입니다. Jacob Bernoulli가 1713년 책에서 처음 증명했습니다.

두 가지를 구별하세요.
- 법칙이 말하는 것: **비율**의 차이 $|X/n - p|$가 작아진다.
- 말하지 않는 것: **횟수**의 차이 $|X - np|$가 작아진다. 오히려 보통 $\\sqrt n$ 정도로 커집니다. 앞에서 적게 나왔다고 뒤에서 '보충'되는 것도 아닙니다(도박사의 오류). 앞의 들쭉날쭉함이 큰 n에 묻혀 희석될 뿐입니다.

확률 $p$로 1이 나오는 값은 0~1 균등 난수가 $p$보다 **작은지**로 만들 수 있습니다. `rng.random() < 0.06`이 True일 확률이 정확히 0.06이기 때문입니다.""",
        "title": "방문자 1만 명의 누적 전환율",
        "level": "중",
        "prompt": "- seed 3104로 방문자 1만 명이 각각 6% 확률로 구매하는 상황을 만들어 `buy`(0 또는 1)에 저장하시오. (빈칸 1개)\n- 누적 전환율 `running4`는 작성되어 있습니다.\n- 방문자 10, 100, 1000, 10000명 시점의 누적 전환율을 dict `at4`에 저장하시오. (빈칸 1개)",
        **_mk(P4),
        "wrong": _wrong(P4, "rng4.random(N4) < 0.06", "rng4.random(N4) > 0.06"),
        "check": 'check("구매 비율이 6% 근처", bool(abs(float(buy.mean()) - 0.06) < 0.01), True)\ncheck("1만 명 시점이 6%에서 0.6%p 안", bool(abs(at4[10000] - 0.06) < 0.006), True)\ncheck("10명·100명 시점 (seed 3104)", (round(at4[10], 4), round(at4[100], 4)), (0.0, 0.05))\ncheck("5000명 이후 가장 크게 벗어난 정도가 1%p 미만", bool(float(abs(running4[4999:] - 0.06).max()) < 0.01), True)\n',
        "explain": "이 seed에서는 10명 시점의 누적 전환율이 0%, 100명 시점이 5%로 크게 흔들리지만, 5000명을 넘으면 6% 근처 1%p 안에 머뭅니다. `> 0.06`으로 쓰면 구매 확률이 94%인 광고가 되어 누적 전환율이 0.94로 모입니다. 큰수의 법칙은 그대로 작동하지만 엉뚱한 참값으로 모이므로, 시뮬레이션이 '수렴했다'는 것만으로는 코드가 맞다는 보장이 없습니다. 처음 n번째 값은 `running4[n - 1]`입니다(0부터 세므로).",
        "hints": [
            "0~1 균등 난수가 0.06보다 작을 확률이 0.06입니다. n명 시점은 0부터 센 인덱스로 몇 번인가요?",
            "빈칸은 차례로 `<`, `n - 1`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 √n 규칙: 4배로 늘리면 흔들림은 절반
성공 비율 $\\hat p = X/n$의 분산은 $Var(X)/n^2 = p(1-p)/n$이므로 표준편차는

$$SD(\\hat p) = \\sqrt{\\frac{p(1-p)}{n}}$$

입니다. **분모의 n이 제곱근 안에 있다**는 것이 핵심입니다. n을 4배로 늘리면 흔들림은 1/4이 아니라 1/2로 줄고, 흔들림을 1/10로 줄이려면 n이 100배 필요합니다. 여론조사의 오차를 절반으로 줄이는 데 표본이 4배 드는 이유입니다.

numpy의 `rng.binomial(n, p, size)`는 $B(n, p)$에서 성공 횟수를 바로 뽑습니다. 이것을 n으로 나누면 관찰 비율이 됩니다.""",
        "title": "제곱근 규칙 확인하기",
        "level": "중",
        "prompt": "- p = 0.6일 때 n = 100, 400, 1600, 6400에서 비율의 표준편차 $\\sqrt{p(1-p)/n}$을 리스트 `sd_theory`로 구하시오. (빈칸 1개)\n- seed 3105로 n = 100과 n = 400의 관찰 비율을 각각 2만 번 뽑아 `props100`, `props400`에 저장하시오. (빈칸 1개)\n- 두 표준편차의 비 `shrink`를 구하시오. (빈칸 1개)",
        **_mk(P5),
        "wrong": _wrong(P5, "math.sqrt(p5 * (1 - p5) / n)", "math.sqrt(p5 * (1 - p5)) / n"),
        "check": 'check("이론 표준편차", [round(v, 5) for v in sd_theory], [0.04899, 0.02449, 0.01225, 0.00612])\ncheck("n이 4배일 때 비", round(sd_theory[0] / sd_theory[1], 6), 2.0)\ncheck("시뮬레이션 n=100의 표준편차", bool(abs(float(props100.std()) - 0.04899) < 0.001), True)\ncheck("시뮬레이션 비가 2 근처", bool(abs(shrink - 2) < 0.05), True)\n',
        "explain": "표준편차가 0.049 → 0.024 → 0.012 → 0.006으로 n이 4배가 될 때마다 정확히 절반이 됩니다. 시뮬레이션도 n = 100과 400의 흔들림 비가 2 근처로 나옵니다. `math.sqrt(p5 * (1 - p5)) / n`으로 쓰면 n을 제곱근 밖으로 꺼낸 셈이라 4배마다 1/4로 줄어, 표본을 조금만 늘려도 오차가 확 줄어드는 것처럼 과장됩니다. 이론 글 7절의 제곱근 규칙이 이 숫자들입니다.",
        "hints": [
            "분산 $p(1-p)/n$ 전체에 제곱근을 씌웁니다. 두 번째 표본의 시행 수, 그리고 표준편차 메서드입니다.",
            "빈칸은 차례로 `n`, `400`, `std`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 종합: n = 10000은 로그로 계산한다
n = 10000이면 `math.comb(10000, 600)`이 10의 수백 제곱이 넘는 정수라 실수로 바꾸는 순간 넘칩니다(OverflowError). 반대로 $0.06^{600}$은 너무 작아 0이 됩니다. 이럴 때는 **로그로 계산하고 마지막에 지수**를 씌웁니다.

$$\\log P(X=k) = \\log n! - \\log k! - \\log (n-k)! + k\\log p + (n-k)\\log(1-p)$$

`math.lgamma(x)`는 감마함수의 로그 $\\log\\Gamma(x)$이고, 양의 정수에서 $\\Gamma(m+1) = m!$입니다. 그래서 $\\log m! = $ `math.lgamma(m + 1)`입니다. **+1을 잊으면 $(m-1)!$이 됩니다.**

```python
import math
math.lgamma(5), math.log(math.factorial(4))   # 둘 다 log 24
```""",
        "title": "100명, 1000명, 1만 명",
        "level": "상",
        "prompt": "- `math.lgamma`로 이항분포 확률의 로그를 돌려주는 함수 `log_pmf(k, n, p)`를 작성하시오.\n- 성공 횟수가 lo 이상 hi 이하일 확률을 돌려주는 함수 `p_between(n, lo, hi, p)`를 작성하시오.\n- p = 0.06, n = 100, 1000, 10000 각각에서 관찰 전환율이 5% 이상 7% 이하일 확률을 리스트 `inside`에 저장하시오. (lo = `5 * n // 100`, hi = `7 * n // 100`)\n- n = 10000에서 그 범위 밖일 확률을 `outside_10000`에 저장하시오.",
        "stub": "import math\n\n# 직접 작성\n",
        "solution": P6_SOL,
        "wrong": P6_SOL.replace("math.lgamma(n + 1)", "math.lgamma(n)"),
        "check": 'check("P(X=6), n=100", round(math.exp(log_pmf(6, 100, 0.06)), 4), 0.1657)\ncheck("5%~7% 안", [round(v, 4) for v in inside], [0.4716, 0.8385, 1.0])\ncheck("n=10000에서 범위 밖 (×10만)", round(outside_10000 * 1e5, 2), 2.48)\ncheck("범위 밖이 0.003% 미만", bool(outside_10000 < 3e-5), True)\n',
        "explain": "관찰 전환율이 5%~7% 안에 들 확률이 100명 47.2%, 1000명 83.9%, 1만 명 99.9975%입니다. 1만 명이면 범위 밖일 확률이 약 0.0025%(10만 번에 2.5번)뿐이라 관찰값을 믿을 만해집니다. 이것이 큰수의 법칙을 숫자로 본 모습입니다. `math.lgamma(n)`으로 쓰면 $\\log n!$ 대신 $\\log (n-1)!$이 되어 모든 확률이 1/n배가 되고, n = 100에서 0.4716이 0.0047로 줄어듭니다. 이론 글 1절의 '47.2%, 83.9%, 0.003%도 안 됨'을 이렇게 다시 얻을 수 있습니다.",
        "hints": [
            "`log_pmf`는 `math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1) + k * math.log(p) + (n - k) * math.log(1 - p)`입니다. `p_between`은 `range(lo, hi + 1)`에서 `math.exp(log_pmf(...))`를 더합니다.",
            "위 두 함수를 정의한 뒤 `inside = [p_between(n, 5 * n // 100, 7 * n // 100, 0.06) for n in (100, 1000, 10000)]`, `outside_10000 = 1 - inside[2]`",
        ],
    },
]
