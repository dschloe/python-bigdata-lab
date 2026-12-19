"""통계 트랙 5: 표본분포와 중심극한정리 (창작 문제, 가상 숫자)"""
import re

SLUG = "st05_clt"
TITLE = "5. 표본분포와 중심극한정리"
PACKAGES = ["numpy", "scipy"]
PAPER = {
    "slug": "central-limit-theorem-laplace-1820",
    "title": "중심극한정리: 무엇을 더해도 종이 된다는 말의 뜻, Laplace(1820)의 합의 분포와 그 한계",
    "date": "2026-12-14",
}
INTRO = """\
**목표:** 표본을 여러 번 뽑아 표본평균이 어떻게 흩어지는지(표본분포)를 시뮬레이션으로 보고, 그 퍼짐이 σ/√n(표준오차)이라는 것을 확인합니다. 한쪽으로 치우친 지수분포도 여러 개 더하면 종 모양에 가까워지는 것(중심극한정리)을 정확한 분포(감마분포)와 비교해 보고, 가운데는 빨리 맞지만 꼬리는 늦게 맞는다는 한계도 숫자로 봅니다.
**유형:** 통계 트랙 · **도구:** numpy, scipy.stats
**진행 방식:**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 직접 작성` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다.

> 짝이 되는 이론 글 **「중심극한정리: 무엇을 더해도 종이 된다는 말의 뜻」**(daylang 논문 읽기)의 숫자(대기 시간 30명의 합이 25분 이하일 확률 0.18210 대 0.18066, 40분 초과 0.04323 대 0.03394, 균등분포 합의 가운데 밀도)를 코드로 다시 계산합니다.
> 시뮬레이션은 seed를 고정합니다. 배열이 수백만 칸이라 실행에 몇 초 걸릴 수 있습니다.

**예상 시간:** 50분"""


def _mk(t):
    return {"solution": re.sub(r"«(.*?)»", r"\1", t), "stub": re.sub(r"«(.*?)»", "____", t)}


def _wrong(t, a, b):
    """정답 코드에서 한 곳을 바꾼 그럴듯한 오답."""
    s = re.sub(r"«(.*?)»", r"\1", t)
    assert a in s, a
    return s.replace(a, b, 1)


P1 = 'import numpy as np\n\nrng1 = np.random.default_rng(5101)\nsamples1 = rng1.exponential(scale=2.0, size=(20000, 25))   # 크기 25인 표본 2만 개 (한 행 = 표본 하나)\n\nmeans1 = samples1.mean(axis=«1»)        # 표본마다 평균 → 2만 개\ncenter1 = float(means1.«mean»())\nse_sim1 = float(«means1».std())          # 표본평균들의 표준편차\nspread_data1 = float(samples1.std())     # 자료 값 하나하나의 표준편차\n'
P2 = 'import numpy as np\n\nsigma2 = 2.0\nns2 = [4, 16, 64, 256]\nse_theory = [sigma2 / np.«sqrt»(n) for n in ns2]\n\nrng2 = np.random.default_rng(5102)\nmeans16 = rng2.exponential(scale=2.0, size=(20000, «16»)).mean(axis=1)\nse16 = float(means16.«std»())\n'
P3 = 'import numpy as np\nfrom scipy import stats\n\nn3 = 30\nexact3 = float(stats.gamma.cdf(25, a=«n3»))                          # 지수(평균 1) 30개의 합 ~ 감마(30, 1)\nnormal3 = float(stats.norm.cdf(25, loc=n3, scale=np.sqrt(«n3»)))     # 평균 30, 분산 30인 정규\n\nrng3 = np.random.default_rng(5103)\nsums3 = rng3.exponential(1.0, size=(100000, n3)).sum(axis=1)\nsim3 = float((sums3 «<=» 25).mean())\n'
P4 = 'import numpy as np\nfrom scipy import stats\n\nn4 = 30\nexact4 = float(stats.gamma.«sf»(40, a=n4))\nnormal4 = float(stats.norm.sf(40, loc=n4, scale=np.sqrt(n4)))\nratio4 = exact4 / normal4\n\ncut2 = n4 + «2» * np.sqrt(n4)              # 평균보다 표준편차 2개만큼 위\ntail2_exact = float(stats.gamma.sf(cut2, a=n4))\ntail2_normal = float(stats.norm.«sf»(2))\n'
P5 = 'import numpy as np\nfrom scipy import stats\n\nrng5 = np.random.default_rng(5105)\nh = 0.01\ndens_sim, dens_normal = [], []\nfor n in (1, 2, 3):\n    s = rng5.random((400000, n)).sum(axis=1)           # 0~1 균등한 수 n개의 합\n    inwin = np.abs(s - n / 2) < h                       # 가운데 n/2 근처 폭 2h 안\n    dens_sim.append(float(inwin.mean() / («2 * h»)))\n    dens_normal.append(float(stats.norm.pdf(n / 2, loc=n / 2, scale=np.sqrt(n / «12»))))\n'
P6_SOL = 'import numpy as np\n\n\ndef skewness(x):\n    z = (x - x.mean()) / x.std()\n    return float((z ** 3).mean())\n\n\nrng6 = np.random.default_rng(5106)\nskews = []\nfor n in (1, 4, 16, 64):\n    sums = rng6.exponential(1.0, size=(50000, n)).sum(axis=1)\n    skews.append(skewness(sums))\ntheory6 = [2 / np.sqrt(n) for n in (1, 4, 16, 64)]\n'

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 표본분포: 표본평균도 흔들린다
모집단에서 크기 n인 표본을 뽑아 평균 $\\bar x$를 구하면 하나의 숫자가 나옵니다. 그런데 표본을 다시 뽑으면 $\\bar x$도 달라집니다. 표본을 아주 많이 다시 뽑았다고 상상할 때 $\\bar x$들이 이루는 분포를 **표본평균의 표본분포**라 합니다.

두 가지 퍼짐을 구별해야 합니다.
- **자료의 퍼짐** σ: 값 하나하나가 얼마나 흩어지나 (한 사람의 대기 시간)
- **표본평균의 퍼짐**: 평균 하나하나가 얼마나 흩어지나 (25명 평균 대기 시간). 이 값을 **표준오차**(SE)라 부릅니다.

시뮬레이션으로는 2차원 배열의 한 행을 표본 하나로 두고, 행마다 평균을 낸 뒤(`axis=1`) 그 평균들의 표준편차를 재면 됩니다.

여기서 쓰는 모집단은 평균 2분인 **지수분포**입니다. 0 근처가 가장 많고 오른쪽으로 길게 늘어진 모양이며, 표준편차도 평균과 같은 2분입니다.""",
        "title": "25명 평균 대기 시간의 흔들림",
        "level": "하",
        "prompt": "- `samples1`은 평균 2분인 지수분포에서 뽑은 크기 25인 표본 2만 개입니다.\n- 표본마다 평균을 구해 `means1`(길이 2만)에 저장하시오. (빈칸 1개)\n- 표본평균들의 평균 `center1`과 표준편차 `se_sim1`을 구하시오. (빈칸 2개)\n- 자료 값 하나하나의 표준편차 `spread_data1`과 비교합니다. (작성되어 있음)",
        **_mk(P1),
        "wrong": _wrong(P1, "se_sim1 = float(means1.std())", "se_sim1 = float(samples1.std())"),
        "check": 'check("means1 모양", means1.shape, (20000,))\ncheck("표본평균들의 평균이 2 근처", bool(abs(center1 - 2.0) < 0.02), True)\ncheck("표본평균의 표준편차가 0.4 근처", bool(abs(se_sim1 - 0.4) < 0.01), True)\ncheck("자료의 표준편차가 2 근처", bool(abs(spread_data1 - 2.0) < 0.02), True)\n',
        "explain": "한 사람의 대기 시간은 표준편차 2분으로 크게 흩어지지만, 25명의 평균은 표준편차 약 0.4분으로 훨씬 덜 흔들립니다. 0.4 = 2 / √25이고, 다음 문제가 이 관계를 다룹니다. `samples1.std()`는 자료 50만 개 전체의 퍼짐이라 2가 나옵니다. '평균이 얼마나 정확한가'를 물을 때 자료의 표준편차를 답하는 것은 아주 흔한 혼동입니다.",
        "hints": [
            "행 하나가 표본 하나이니 행마다 평균을 내는 축 번호를 쓰세요. 표준오차는 자료가 아니라 **표본평균들**의 표준편차입니다.",
            "빈칸은 차례로 `1`, `mean`, `means1`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 표준오차 SE = σ/√n
서로 독립인 값 n개를 더하면 분산이 더해져 합의 분산은 $n\\sigma^2$입니다. 평균은 합을 n으로 나눈 것이라 분산이 $n^2$으로 나뉩니다.

$$Var(\\bar X) = \\frac{n\\sigma^2}{n^2} = \\frac{\\sigma^2}{n}, \\qquad SE = SD(\\bar X) = \\frac{\\sigma}{\\sqrt n}$$

3강의 비율 $\\hat p$(0과 1의 평균)에서 본 √n 규칙과 같은 식입니다. 표본을 4배로 늘리면 표준오차는 절반이 됩니다. 이 식은 모집단 모양과 관계없이 성립합니다(독립이고 분산이 있으면).""",
        "title": "n을 4배씩 늘리면",
        "level": "하",
        "prompt": "- σ = 2일 때 n = 4, 16, 64, 256에서 표준오차를 리스트 `se_theory`로 구하시오. (빈칸 1개)\n- seed 5102로 평균 2분인 지수분포에서 크기 16인 표본을 2만 번 뽑아 표본평균 `means16`을 구하시오. (빈칸 1개)\n- 그 표준편차 `se16`이 이론값과 맞는지 보시오. (빈칸 1개)",
        **_mk(P2),
        "wrong": _wrong(P2, "sigma2 / np.sqrt(n)", "sigma2 / n"),
        "check": 'check("이론 표준오차", [round(float(v), 4) for v in se_theory], [1.0, 0.5, 0.25, 0.125])\ncheck("시뮬레이션 n=16이 0.5 근처", bool(abs(se16 - 0.5) < 0.01), True)\ncheck("이론과 시뮬레이션의 차이", bool(abs(se16 - float(se_theory[1])) < 0.01), True)\n',
        "explain": "n이 4배가 될 때마다 표준오차가 1 → 0.5 → 0.25 → 0.125로 절반이 되고, 시뮬레이션의 n = 16도 0.5 근처입니다. σ/n으로 쓰면 4배마다 1/4로 줄어 0.5, 0.125, …가 되고, 시뮬레이션(약 0.5)과 n = 16에서 네 배나 어긋납니다. 분산은 n으로, 표준편차는 √n으로 나뉜다는 것이 핵심입니다.",
        "hints": [
            "표준오차의 분모는 n의 제곱근입니다. 표본 크기는 열의 개수이고, 퍼짐은 표준편차 메서드로 잽니다.",
            "빈칸은 차례로 `sqrt`, `16`, `std`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 중심극한정리: 치우친 것도 더하면 종이 된다
**중심극한정리**: 서로 독립이고 같은 분포(평균 μ, 분산 σ² 유한)를 따르는 값 n개의 합 $S_n$은 n이 클 때 근사적으로 $N(n\\mu, n\\sigma^2)$을 따릅니다. 원래 분포가 종 모양이 아니어도 그렇습니다.

예: 한 손님의 대기 시간이 평균 1분인 지수분포라고 합시다(가상). 평균 1, 분산 1입니다. 30명의 대기 시간을 더한 $S_{30}$은
- **정확한 분포**: 지수분포 n개의 합은 **감마분포**(모양 a = n, 척도 1) → `stats.gamma.cdf(x, a=30)`
- **정규 어림**: 평균 30, 분산 30, 곧 표준편차 $\\sqrt{30} \\approx 5.477$ → `stats.norm.cdf(x, loc=30, scale=np.sqrt(30))`

정확한 분포를 아는 예라서 정규 어림이 얼마나 맞는지 직접 잴 수 있습니다. 시뮬레이션은 세 번째 확인입니다.""",
        "title": "30명의 대기 시간 합이 25분 이하",
        "level": "중",
        "prompt": "- 30명의 대기 시간 합이 25분 이하일 확률을 감마분포로 정확히 구해 `exact3`에 저장하시오. (빈칸 1개)\n- 같은 확률을 정규 어림으로 구해 `normal3`에 저장하시오. (빈칸 1개)\n- seed 5103으로 30명 합을 10만 번 시뮬레이션한 `sums3`에서 25분 이하인 비율 `sim3`를 구하시오. (빈칸 1개)",
        **_mk(P3),
        "wrong": _wrong(P3, "scale=np.sqrt(n3)", "scale=n3"),
        "check": 'check("정확 (감마)", round(exact3, 5), 0.1821)\ncheck("정규 어림", round(normal3, 5), 0.18066)\ncheck("정규 어림이 정확한 값과 0.002 안", bool(abs(normal3 - exact3) < 0.002), True)\ncheck("시뮬레이션이 정확한 값 근처", bool(abs(sim3 - exact3) < 0.005), True)\n',
        "explain": "한 사람의 대기 시간은 종과 거리가 먼 모양인데도, 30명 합이 25분 이하일 확률은 정확 0.18210, 정규 어림 0.18066으로 거의 같습니다. 시뮬레이션도 0.18 근처입니다. `scale=n3`으로 쓰면 분산 30을 표준편차 자리에 넣은 셈이라 분포가 지나치게 넓어져 0.43이 나옵니다. 4강의 `scale` 실수와 같은 종류입니다. 이론 글 1절의 숫자입니다.",
        "hints": [
            "지수분포 30개의 합은 모양 a = 30인 감마분포입니다. 정규 어림의 표준편차는 분산 30의 제곱근이고, '25분 이하'의 비교 연산자를 쓰세요.",
            "빈칸은 차례로 `n3`, `n3`, `<=`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 꼬리는 늦게 맞는다
중심극한정리는 분포의 **가운데**가 종에 가까워진다는 말입니다. 아주 드문 사건의 확률(꼬리)은 **비율로 보면** 훨씬 늦게 맞습니다.

지수분포는 오른쪽으로 치우쳐 있어서, 30개를 더해도 오른쪽 꼬리가 정규분포보다 두껍게 남습니다. 그래서 '합이 아주 클 확률'을 정규로 어림하면 실제보다 작게 나옵니다. 위험·고장·대기처럼 드문 큰 값이 중요한 문제에서 정규 어림이 가장 약한 곳입니다.

오른쪽 꼬리 확률 $P(S > x)$는 `sf(x)`입니다. `cdf(x)`는 왼쪽(이하)입니다.""",
        "title": "합이 40분을 넘을 확률",
        "level": "중",
        "prompt": "- 30명의 대기 시간 합이 40분을 **넘을** 확률을 감마분포로 정확히 구해 `exact4`에 저장하시오. (빈칸 1개)\n- 정규 어림 `normal4`와의 비 `ratio4`를 봅니다. (작성되어 있음)\n- 평균보다 표준편차 2개만큼 위(`cut2`)를 넘을 확률을 감마분포(`tail2_exact`)와 표준정규분포(`tail2_normal`)로 각각 구하시오. (빈칸 2개)",
        **_mk(P4),
        "wrong": _wrong(P4, "stats.gamma.sf(40, a=n4)", "stats.gamma.cdf(40, a=n4)"),
        "check": 'check("정확한 P(S > 40)", round(exact4, 5), 0.04323)\ncheck("정규 어림 P(S > 40)", round(normal4, 5), 0.03394)\ncheck("정확 / 어림", round(ratio4, 2), 1.27)\ncheck("평균 + 2σ 넘을 확률 (정확, 정규)", (round(tail2_exact, 5), round(tail2_normal, 5)), (0.03163, 0.02275))\n',
        "explain": "40분 초과는 정확 0.04323, 정규 0.03394로 정규 어림이 실제의 약 4/5밖에 안 됩니다. 평균 + 2σ 초과도 정확 0.0316 대 정규 0.0228로 1.39배 차이입니다. 앞 문제의 가운데(25분 이하)는 0.002 차이였던 것과 비교해 보세요. `gamma.cdf(40)`을 쓰면 40분 **이하**의 확률 0.957이 나옵니다. '넘을 확률'은 오른쪽 넓이이므로 `sf`입니다. 이론 글 1절과 8절의 숫자입니다.",
        "hints": [
            "'넘을 확률'은 오른쪽 넓이를 주는 함수입니다. 평균 + 2σ의 배수, 그리고 표준정규분포에서 z = 2의 오른쪽 넓이를 구하는 함수를 쓰세요.",
            "빈칸은 차례로 `sf`, `2`, `sf`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 균등한 수를 더하면: 가운데 밀도로 보기
0~1 균등분포는 평균 1/2, 분산 1/12입니다. 이런 수 n개를 더하면 평균 n/2, 분산 n/12입니다. 모양은 이렇게 바뀝니다.
- n = 1: 평평한 직사각형 (가운데 밀도 1)
- n = 2: 삼각형 (가운데 밀도 1)
- n = 3: 이차곡선 조각을 이은 종 모양 (가운데 밀도 0.75)

같은 평균·분산의 정규분포의 가운데 밀도 $1/\\sqrt{2\\pi n/12}$와 비교하면 n이 커질수록 가까워집니다.

시뮬레이션으로 한 점의 **밀도**를 어림하려면, 그 점 근처 폭 $2h$짜리 구간에 들어간 **비율**을 폭으로 나눕니다(밀도 × 폭 ≈ 확률이므로).

$$f(c) \\approx \\frac{P(|S - c| < h)}{2h}$$""",
        "title": "더할수록 종에 가까워지는 가운데",
        "level": "중",
        "prompt": "- seed 5105로 n = 1, 2, 3 각각 0~1 균등한 수 n개의 합을 40만 번 뽑습니다(작성되어 있음).\n- 가운데 n/2에서의 밀도를 폭 2h 구간의 비율로 어림해 `dens_sim`에 넣으시오. (빈칸 1개)\n- 같은 평균·분산의 정규분포의 가운데 밀도를 `dens_normal`에 넣으시오. (빈칸 1개)",
        **_mk(P5),
        "wrong": _wrong(P5, "inwin.mean() / (2 * h)", "inwin.mean() / h"),
        "check": 'check("정규의 가운데 밀도", [round(v, 5) for v in dens_normal], [1.38198, 0.97721, 0.79788])\ncheck("시뮬레이션 가운데 밀도 ≈ 1, 1, 0.75", all(abs(a - b) < 0.04 for a, b in zip(dens_sim, [1.0, 1.0, 0.75])), True)\ncheck("n=3에서 정규와의 차이가 n=1보다 작다", bool(abs(dens_sim[2] - dens_normal[2]) < abs(dens_sim[0] - dens_normal[0])), True)\n',
        "explain": "균등분포 하나(n = 1)는 가운데 밀도 1인데 같은 분산의 정규는 1.38로 크게 다르고, n = 2에서는 1 대 0.977, n = 3에서는 0.75 대 0.798로 빠르게 가까워집니다. 균등분포는 좌우 대칭이라 수렴이 빠른 편입니다(지수분포처럼 치우친 분포는 느립니다, 다음 문제). 비율을 h로만 나누면 구간 폭 2h의 절반으로 나눈 셈이라 모든 밀도가 두 배로 나옵니다. 이론 글 2절의 숫자 1, 1, 0.75와 1.38198, 0.97721, 0.79788입니다.",
        "hints": [
            "구간 |S − c| < h의 폭은 얼마인가요? 균등분포 하나의 분산은 1/12이니 n개 합의 분산은 n/12입니다.",
            "빈칸은 차례로 `2 * h`, `12`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 종합: 치우침(왜도)이 사라지는 속도
**왜도**(skewness)는 분포가 한쪽으로 얼마나 치우쳤는지를 재는 수로, 표준화한 값의 세제곱 평균입니다.

$$\\text{왜도} = \\frac{1}{n}\\sum_i z_i^3, \\qquad z_i = \\frac{x_i - \\bar x}{s}\\ \\ (s\\text{는 ddof=0 표준편차})$$

세제곱은 부호를 살리므로 오른쪽 꼬리가 길면 양수, 왼쪽이면 음수, 대칭이면 0입니다. 정규분포의 왜도는 0입니다.

지수분포의 왜도는 2이고, 독립인 지수분포 n개의 합의 왜도는 정확히 $2/\\sqrt n$입니다. n이 4배가 되면 치우침이 절반이 되는, 여기서도 √n 규칙입니다. 이것이 치우친 분포의 합이 종에 **천천히** 다가가는 이유입니다. n = 30이어도 왜도가 0.37이나 남아서 앞 문제들의 꼬리가 어긋났습니다.

> z를 만들 때 분모는 **표준편차**입니다. 분산으로 나누면 단위가 지워지지 않아 값이 자료의 크기에 따라 달라집니다.""",
        "title": "지수분포 합의 왜도",
        "level": "상",
        "prompt": "- 배열 `x`의 왜도(표준화한 값의 세제곱 평균, 표준편차는 ddof=0)를 float로 돌려주는 함수 `skewness(x)`를 작성하시오.\n- seed 5106으로 `rng6`을 만들고, n = 1, 4, 16, 64 **순서대로** 평균 1인 지수분포 n개의 합을 5만 번 뽑아(`rng6.exponential(1.0, size=(50000, n)).sum(axis=1)`) 각각의 왜도를 리스트 `skews`에 넣으시오.\n- 이론값 $2/\\sqrt n$을 리스트 `theory6`에 넣으시오.",
        "stub": "import numpy as np\n\n# 직접 작성\n",
        "solution": P6_SOL,
        "wrong": P6_SOL.replace("/ x.std()", "/ x.var()"),
        "check": 'check("작은 예 [1, 2, 3, 10]의 왜도", round(skewness(np.array([1.0, 2.0, 3.0, 10.0])), 4), 1.0182)\ncheck("대칭인 [1, 2, 3]의 왜도", round(skewness(np.array([1.0, 2.0, 3.0])), 6), 0.0)\ncheck("이론값", [round(float(v), 4) for v in theory6], [2.0, 1.0, 0.5, 0.25])\ncheck("시뮬레이션 왜도가 이론값 근처", all(abs(a - float(b)) < 0.1 for a, b in zip(skews, theory6)), True)\ncheck("n이 4배일 때마다 줄어드는가", all(skews[i] > skews[i + 1] for i in range(3)), True)\n',
        "explain": "지수분포 하나는 왜도가 2로 크게 치우쳐 있고, 4개 합은 1, 16개는 0.5, 64개는 0.25로 n이 4배일 때마다 절반이 됩니다. 시뮬레이션도 이 값 근처입니다. 왜도가 0.1 아래로 내려가려면 n이 400개쯤 필요하니, '30개면 정규'라는 어림은 가운데에서만 통하고 꼬리에서는 통하지 않습니다. 분모를 `x.var()`로 쓰면 n = 1에서는 분산과 표준편차가 둘 다 1이라 우연히 맞지만, n = 4부터는 값이 1/8, 1/64, …로 줄어 엉뚱해집니다. 작은 예로 함수를 먼저 시험해 보면 이런 실수를 바로 잡을 수 있습니다. 이론 글 4·8절의 '왜도는 1/√n로 사라진다'를 숫자로 본 것입니다.",
        "hints": [
            "`z = (x - x.mean()) / x.std()`이고 왜도는 `(z ** 3).mean()`입니다. 반복문에서 n마다 합을 만들고 `skewness`를 `append`하세요.",
            "`def skewness(x):` 안에서 `z = (x - x.mean()) / x.std()`, `return float((z ** 3).mean())`. 그다음 `rng6 = np.random.default_rng(5106)`, `skews = []`, `for n in (1, 4, 16, 64): skews.append(skewness(rng6.exponential(1.0, size=(50000, n)).sum(axis=1)))`, `theory6 = [2 / np.sqrt(n) for n in (1, 4, 16, 64)]`",
        ],
    },
]
