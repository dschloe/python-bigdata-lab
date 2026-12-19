"""통계 트랙 2: 확률을 세어 보기, 시뮬레이션 (창작 문제)"""
import re

SLUG = "st02_probability_sim"
TITLE = "2. 확률을 세어 보기: 시뮬레이션"
PACKAGES = ["numpy"]
INTRO = """\
**목표:** 확률을 두 가지 방법으로 구하고 서로 맞춰 봅니다. 하나는 **경우를 빠짐없이 세는** 정확한 계산, 다른 하나는 **실험을 많이 반복해 비율을 재는** 시뮬레이션입니다. 상대도수가 확률로 다가가는 모습, 두 주사위의 합, 여사건, 조건부확률, 생일 문제를 차례로 다룹니다.
**유형:** 통계 트랙 · **도구:** numpy
**진행 방식:**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 직접 작성` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다.

> numpy 트랙 5강에서 주사위 두 개의 합이 7일 비율을 시뮬레이션으로 구해 봤습니다. 이 수업은 그 비율이 **왜** 1/6인지 세어서 보이고, 세기 어려운 문제에서 시뮬레이션이 어떻게 답을 확인해 주는지 봅니다.
> 시뮬레이션은 seed를 고정해서 언제 실행해도 같은 결과가 나옵니다. 채점은 이론값과 '충분히 가까운지'로 합니다.

**예상 시간:** 45분"""


def _mk(t):
    return {"solution": re.sub(r"«(.*?)»", r"\1", t), "stub": re.sub(r"«(.*?)»", "____", t)}


def _wrong(t, a, b):
    """정답 코드에서 한 곳을 바꾼 그럴듯한 오답."""
    s = re.sub(r"«(.*?)»", r"\1", t)
    assert a in s, a
    return s.replace(a, b, 1)


P1 = 'import numpy as np\n\nrng1 = np.random.default_rng(2101)\nN1 = 100000\nrolls1 = rng1.integers(1, 7, size=N1)\n\nis_six = (rolls1 == «6»)\nrunning1 = np.«cumsum»(is_six) / np.arange(«1», N1 + 1)   # k번째까지 던졌을 때 6의 비율\n'
P2 = 'import numpy as np\n\nfaces = np.arange(1, 7)\ngrid2 = faces[:, None] + faces[None, :]   # 6×6 표: 첫째 눈(행) + 둘째 눈(열)\nsums2 = np.arange(2, 13)\n\ncounts2 = np.array([(grid2 == s).«sum»() for s in sums2])\nexact2 = counts2 / «36»\np7_exact = float(exact2[sums2 == «7»][0])\n'
P3 = 'import numpy as np\n\nfaces = np.arange(1, 7)\ngrid3 = faces[:, None] + faces[None, :]\nexact3 = np.array([(grid3 == s).sum() for s in range(2, 13)]) / 36\n\nrng3 = np.random.default_rng(2103)\ndice3 = rng3.integers(1, 7, size=(100000, 2))\nsums3 = dice3.sum(axis=«1»)\nsim3 = np.array([(sums3 == s).«mean»() for s in range(«2», 13)])   # 합 2~12의 상대도수\nmax_gap3 = float(np.abs(sim3 - exact3).«max»())\n'
P4 = 'import numpy as np\n\np_none = («5» / 6) ** 4          # 네 번 모두 6이 아닐 확률\np_atleast = 1 - p_none          # 적어도 한 번 6\n\nrng4 = np.random.default_rng(2104)\nrolls4 = rng4.integers(1, 7, size=(200000, 4))\nsim4 = float((rolls4 == 6).«any»(axis=1).mean())\n\np_pair = 1 - (35 / 36) ** «24»   # 두 주사위 24번, 적어도 한 번 (6, 6)\n'
P5 = 'import numpy as np\n\nrng5 = np.random.default_rng(2105)\nd5 = rng5.integers(1, 7, size=(300000, 2))\n\nfirst6 = d5[:, 0] == 6\nany6 = (d5[:, 0] == 6) «|» (d5[:, 1] == 6)\nboth6 = (d5[:, 0] == 6) & (d5[:, 1] == 6)\n\np_given_first = float(both6[«first6»].mean())\np_given_any = float(both6[any6].«mean»())\n'
P6_SOL = 'import numpy as np\n\n\ndef p_shared(k):\n    p_all_diff = 1.0\n    for i in range(k):\n        p_all_diff *= (365 - i) / 365\n    return 1 - p_all_diff\n\n\nexact23 = p_shared(23)\nfirst_over_half = min(k for k in range(1, 100) if p_shared(k) > 0.5)\n\nrng6 = np.random.default_rng(2106)\nbdays = rng6.integers(0, 365, size=(20000, 23))\nsrt = np.sort(bdays, axis=1)\nhas_pair = (np.diff(srt, axis=1) == 0).any(axis=1)\nsim23 = float(has_pair.mean())\n'

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 상대도수는 확률로 다가간다
같은 실험을 $n$번 해서 사건 A가 $n_A$번 일어났을 때 $n_A / n$을 A의 **상대도수**라 합니다. 공정한 주사위에서 '6이 나온다'의 확률은 1/6인데, 이 말은 "던질수록 상대도수가 1/6에 가까워진다"는 뜻으로 읽을 수 있습니다(3강의 큰수의 법칙이 이것을 정확히 말합니다).

던질 때마다 상대도수를 갱신하려면 '지금까지 몇 번 나왔나'를 누적합으로 세고, '지금까지 몇 번 던졌나'로 나눕니다.

```python
hit = np.array([0, 1, 1, 0])          # 사건이 일어났으면 1 (True도 1로 셉니다)
np.cumsum(hit)                         # [0 1 2 2]  지금까지 일어난 횟수
np.cumsum(hit) / np.arange(1, 5)       # [0. 0.5 0.667 0.5]  지금까지의 비율
```
던진 횟수는 1부터 셉니다. `np.arange(4)`는 0부터 시작하므로 분모로 쓰면 첫 칸이 0으로 나누기가 됩니다.""",
        "title": "6이 나오는 비율의 흐름",
        "level": "하",
        "prompt": "- `rolls1`은 seed 2101로 주사위를 10만 번 던진 결과입니다.\n- 매번 6이 나왔는지를 `is_six`에 저장하시오. (빈칸 1개)\n- k번째까지 던졌을 때 6의 비율 `running1`(길이 10만)을 구하시오. (빈칸 2개)",
        **_mk(P1),
        "wrong": _wrong(P1, "np.arange(1, N1 + 1)", "np.arange(N1)"),
        "check": 'check("길이", len(running1), 100000)\ncheck("모든 값이 유한한가 (0으로 나누지 않았나)", bool(np.isfinite(running1).all()), True)\ncheck("10번째의 비율", round(float(running1[9]), 4), round(float(is_six[:10].sum()) / 10, 4))\ncheck("10만 번 뒤의 비율이 1/6 근처", bool(abs(float(running1[-1]) - 1 / 6) < 0.005), True)\n',
        "explain": "`np.cumsum(is_six)`가 지금까지 나온 6의 개수이고, `np.arange(1, N1 + 1)`이 지금까지 던진 횟수 1, 2, …, N1입니다. 앞쪽 몇십 번에서는 비율이 크게 흔들리다가 10만 번이면 1/6 ≈ 0.1667에 아주 가까워집니다. `np.arange(N1)`로 쓰면 분모가 0, 1, 2, …로 하나씩 밀려 첫 칸은 0으로 나누기(무한대나 nan)가 되고, 모든 비율이 조금씩 커집니다. 끝부분만 보면 차이가 거의 없어 놓치기 쉬운 실수입니다.",
        "hints": [
            "6과 같은지 비교한 True/False 배열을 누적합(`np.cumsum`)으로 세고, 분모는 1부터 N1까지입니다.",
            "빈칸은 차례로 `6`, `cumsum`, `1`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 빠짐없이 세기: 두 주사위의 합
모든 결과가 **똑같이 그럴듯할 때**, 사건 A의 확률은

$$P(A) = \\frac{\\text{A에 속하는 결과의 수}}{\\text{전체 결과의 수}}$$

입니다. 여기서 핵심은 '결과'를 똑같이 그럴듯한 단위로 잡는 것입니다. 두 주사위의 합은 2부터 12까지 11가지이지만, 이 11가지는 똑같이 그럴듯하지 않습니다. 똑같이 그럴듯한 단위는 (첫째 눈, 둘째 눈)의 **순서쌍 36개**입니다. 합 2는 (1, 1) 하나뿐이고, 합 7은 (1, 6), (2, 5), …, (6, 1) 여섯 개입니다.

numpy 브로드캐스팅으로 36칸 표를 한 번에 만들 수 있습니다.
```python
a = np.arange(1, 4)
a[:, None] + a[None, :]   # 3×3 표: 행 + 열
```""",
        "title": "36칸 표로 세기",
        "level": "하",
        "prompt": "- `grid2`는 두 주사위 눈의 합을 담은 6×6 표입니다.\n- 합이 2, 3, …, 12인 칸의 개수를 `counts2`에 저장하시오. (빈칸 1개)\n- 각 합의 정확한 확률 `exact2`를 구하시오. (빈칸 1개)\n- 합이 7일 확률을 `p7_exact`에 꺼내시오. (빈칸 1개)",
        **_mk(P2),
        "wrong": _wrong(P2, "counts2 / 36", "counts2 / len(sums2)"),
        "check": 'check("표 모양", grid2.shape, (6, 6))\ncheck("합별 개수", [int(c) for c in counts2], [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1])\ncheck("확률의 합", round(float(exact2.sum()), 10), 1.0)\ncheck("P(합 = 7)", round(p7_exact, 4), 0.1667)\n',
        "explain": "36칸 중 합이 7인 칸이 6개라 확률은 6/36 = 1/6이고, 합 2와 12는 1/36입니다. 결과를 '합 11가지'로 잡고 11로 나누면 확률의 합이 36/11이 되어 1을 넘습니다. 합 11가지는 똑같이 그럴듯한 결과가 아니라서 그렇습니다. 17세기 도박사들도 같은 혼동을 했고, 순서쌍으로 세는 것이 이를 바로잡은 방법입니다.",
        "hints": [
            "True/False 표에서 True의 개수는 `sum()`입니다. 똑같이 그럴듯한 결과(순서쌍)는 모두 몇 개인가요?",
            "빈칸은 차례로 `sum`, `36`, `7`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 센 값과 실험한 값 맞춰 보기
시뮬레이션의 상대도수를 정확한 확률과 나란히 놓으면 두 가지를 동시에 확인합니다. 세기가 맞았는지, 그리고 시뮬레이션 코드가 맞았는지.

값마다 상대도수를 구하는 방법은 앞 문제의 세기와 같습니다. 합이 s인지 비교한 True/False 배열의 **평균**이 합 s의 상대도수입니다.
```python
r = np.array([2, 2, 5, 7])
[(r == v).mean() for v in (2, 5, 9)]   # [0.5, 0.25, 0.0]
```
두 주사위의 합은 **각각 던진 두 눈을 더한 것**입니다. 주사위 하나를 던져 두 배로 하는 것과는 전혀 다른 분포입니다(합 7이 나올 수 없고, 2·4·…·12가 모두 1/6).""",
        "title": "합의 분포를 시뮬레이션과 비교",
        "level": "중",
        "prompt": "- `exact3`은 앞 문제에서 센 합 2~12의 정확한 확률입니다.\n- seed 2103으로 두 주사위를 10만 번 던진 `dice3`에서 매번의 합 `sums3`를 구하시오. (빈칸 1개)\n- 합 2~12의 상대도수 `sim3`(길이 11)을 구하시오. (빈칸 2개)\n- 정확한 값과의 차이 중 가장 큰 것을 `max_gap3`에 저장하시오. (빈칸 1개)",
        **_mk(P3),
        "wrong": _wrong(P3, "sums3 = dice3.sum(axis=1)", "sums3 = dice3[:, 0] * 2"),
        "check": 'check("sim3 길이", len(sim3), 11)\ncheck("상대도수의 합", round(float(sim3.sum()), 10), 1.0)\ncheck("가장 큰 차이가 0.005 미만", bool(max_gap3 < 0.005), True)\ncheck("합 7의 상대도수가 1/6 근처", bool(abs(float(sim3[5]) - 1 / 6) < 0.005), True)\n',
        "explain": "10만 번이면 11개 칸 모두 정확한 확률과 0.005 안쪽으로 맞습니다. 차이의 크기는 대략 $\\sqrt{p(1-p)/n}$ 정도라서(3강에서 다룹니다) 합 7 칸이면 약 0.001입니다. `dice3[:, 0] * 2`처럼 주사위 하나를 두 배로 하면 합이 짝수만 나와 홀수 칸이 모두 0이 됩니다. 'X + Y'와 '2X'는 평균은 7로 같지만 분포가 다르다는 것을 기억하세요.",
        "hints": [
            "행마다(던질 때마다) 두 눈을 더하는 축 번호, True의 비율을 내는 메서드, 합의 시작값, 그리고 가장 큰 값을 고르는 메서드입니다.",
            "빈칸은 차례로 `1`, `mean`, `2`, `max`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 여사건: '적어도 한 번'은 뒤집어서
'적어도 한 번 일어난다'의 반대는 '한 번도 일어나지 않는다'입니다. 사건 A의 **여사건** $A^c$에 대해

$$P(A) = 1 - P(A^c)$$

이고, 서로 독립인 시행이 여러 번이면 '한 번도 안 일어날 확률'은 곱하면 됩니다. 동전 3번에서 적어도 한 번 앞면: $1 - (1/2)^3 = 7/8$.

흔한 실수는 '한 번에 1/6이니 네 번이면 4/6'처럼 **더하는** 것입니다. 이 셈이면 일곱 번 던질 때 확률이 7/6으로 1을 넘습니다. 여러 번 일어나는 경우를 중복해서 세었기 때문입니다.

2차원 시뮬레이션에서 '한 행에 하나라도 True'는 `any(axis=1)`입니다.""",
        "title": "네 번 던져 적어도 한 번 6",
        "level": "중",
        "prompt": "- 주사위를 4번 던져 **적어도 한 번** 6이 나올 확률을 여사건으로 구해 `p_atleast`에 저장하시오. (빈칸 1개)\n- seed 2104로 4번 던지기를 20만 번 반복한 `rolls4`에서 같은 확률을 시뮬레이션으로 구해 `sim4`에 저장하시오. (빈칸 1개)\n- 두 주사위를 **24번** 던져 적어도 한 번 (6, 6)이 나올 확률 `p_pair`도 구하시오. (빈칸 1개)",
        **_mk(P4),
        "wrong": _wrong(P4, "p_atleast = 1 - p_none", "p_atleast = 4 * (1 / 6)"),
        "check": 'check("P(4번 중 적어도 한 번 6)", round(p_atleast, 4), 0.5177)\ncheck("시뮬레이션이 정확한 값 근처", bool(abs(sim4 - p_atleast) < 0.005), True)\ncheck("P(24번 중 적어도 한 번 (6, 6))", round(p_pair, 4), 0.4914)\ncheck("어느 쪽이 1/2보다 큰가", (p_atleast > 0.5, p_pair > 0.5), (True, False))\n',
        "explain": "$1 - (5/6)^4 \\approx 0.5177$이라 네 번 던지면 6이 나오는 쪽에 걸 만합니다. 두 주사위 24번에서 (6, 6)은 $1 - (35/36)^{24} \\approx 0.4914$로 절반에 조금 못 미칩니다. 한 번의 확률을 횟수만큼 곱해 더하는 셈($4 \\times 1/6 = 0.667$, $24 \\times 1/36 = 0.667$)으로는 두 내기가 같아 보이지만 실제로는 다릅니다. 17세기 도박사 드 메레가 경험으로 느낀 이 차이를 파스칼과 페르마가 여사건으로 설명했습니다.",
        "hints": [
            "한 번 던져 6이 아닐 확률의 분자, 행 안에 하나라도 True인지 보는 메서드, 그리고 던지는 횟수입니다.",
            "빈칸은 차례로 `5`, `any`, `24`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 조건부확률: 걸러 낸 다음 비율 재기
B가 일어났다는 것을 알 때 A의 확률을 **조건부확률** $P(A \\mid B)$라 하고

$$P(A \\mid B) = \\frac{P(A \\cap B)}{P(B)}$$

입니다. 말로 하면 "**B인 경우만 남기고**, 그 안에서 A의 비율". 시뮬레이션에서는 이 말을 그대로 코드로 옮깁니다. B를 만족하는 행만 마스크로 걸러 내고, 그 안에서 A의 평균을 냅니다.

```python
A = np.array([1, 0, 1, 0], dtype=bool)
B = np.array([1, 1, 0, 0], dtype=bool)
A[B].mean()        # 0.5   P(A | B)
(A & B).mean()     # 0.25  P(A ∩ B)  ← 다른 질문
```
'적어도 하나'는 `|`(또는), '둘 다'는 `&`(그리고)입니다.""",
        "title": "둘 다 6일 확률, 무엇을 알았느냐에 따라",
        "level": "중",
        "prompt": "- seed 2105로 두 주사위를 30만 번 던졌습니다(`d5`).\n- '적어도 하나가 6'인 마스크 `any6`를 만드시오. (빈칸 1개)\n- 첫째가 6이라는 것을 알 때 둘 다 6일 확률 `p_given_first`를 구하시오. (빈칸 1개)\n- 적어도 하나가 6이라는 것을 알 때 둘 다 6일 확률 `p_given_any`를 구하시오. (빈칸 1개)",
        **_mk(P5),
        "wrong": _wrong(P5, "both6[any6].mean()", "(both6 & any6).mean()"),
        "check": 'check("P(적어도 하나 6) ≈ 11/36", bool(abs(float(any6.mean()) - 11 / 36) < 0.005), True)\ncheck("P(둘 다 6 | 첫째가 6) ≈ 1/6", bool(abs(p_given_first - 1 / 6) < 0.01), True)\ncheck("P(둘 다 6 | 적어도 하나 6) ≈ 1/11", bool(abs(p_given_any - 1 / 11) < 0.005), True)\n',
        "explain": "36칸 표로 세면 '첫째가 6'은 6칸, 그중 (6, 6)은 1칸이라 1/6입니다. '적어도 하나가 6'은 11칸이고 그중 (6, 6)은 1칸이라 1/11입니다. 아는 정보가 달라지면 남는 칸이 달라져 확률도 달라집니다. `(both6 & any6).mean()`은 '둘 다 6이면서 적어도 하나 6'의 확률, 곧 $P(A \\cap B) = 1/36$이라 조건부확률이 아닙니다. 분모를 전체 시행 수로 둔 것이 틀린 곳입니다.",
        "hints": [
            "'적어도 하나'는 또는(`|`)입니다. 조건부확률은 조건 마스크로 먼저 걸러 낸 뒤 평균을 냅니다.",
            "빈칸은 차례로 `|`, `first6`, `mean`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 종합: 생일 문제
23명이 모이면 생일이 같은 두 사람이 있을 확률은 얼마일까요? (윤년은 빼고 365일이 똑같이 그럴듯하다고 둡니다.) 직관은 23/365 ≈ 6%쯤이라 말하지만, 여사건으로 세면 다릅니다.

**모두 다를 확률**: 첫 사람은 아무 날이나(365/365), 둘째는 첫 사람과 다른 날(364/365), 셋째는 앞 두 사람과 다른 날(363/365), … k번째는 $(365 - (k-1))/365$. 곱하면

$$P(\\text{모두 다름}) = \\prod_{i=0}^{k-1} \\frac{365 - i}{365}, \\qquad P(\\text{같은 쌍 있음}) = 1 - P(\\text{모두 다름})$$

직관이 틀리는 이유는 '나와 같은 사람'이 아니라 '**어떤 두 사람이든**' 같으면 되기 때문입니다. 23명이면 두 사람 짝이 $\\binom{23}{2} = 253$개나 됩니다.

시뮬레이션에서 한 행(한 모임)에 같은 값이 있는지는 **정렬한 뒤** 이웃끼리 비교하면 됩니다. 같은 값은 정렬하면 반드시 붙어 서기 때문입니다.
```python
r = np.array([5, 2, 9, 2])
np.diff(np.sort(r))        # [0 3 4]  → 0이 있으면 같은 값이 있다
```""",
        "title": "23명의 생일",
        "level": "상",
        "prompt": "- k명의 모임에서 생일이 같은 쌍이 있을 정확한 확률을 돌려주는 함수 `p_shared(k)`를 작성하시오.\n- `exact23 = p_shared(23)`, 그리고 이 확률이 처음으로 0.5를 넘는 가장 작은 k를 `first_over_half`에 저장하시오(1~99에서 찾기).\n- seed 2106으로 `rng6`을 만들고, 23명 모임 2만 개의 생일 `bdays = rng6.integers(0, 365, size=(20000, 23))`를 뽑으시오.\n- 모임마다 같은 생일이 있는지(`has_pair`, 길이 2만)를 정렬과 `np.diff`로 판정하고, 그 비율을 `sim23`(float)에 저장하시오.",
        "stub": "import numpy as np\n\n# 직접 작성\n",
        "solution": P6_SOL,
        "wrong": P6_SOL.replace("srt = np.sort(bdays, axis=1)", "srt = bdays"),
        "check": 'check("P(23명 중 같은 생일)", round(exact23, 4), 0.5073)\ncheck("처음 0.5를 넘는 인원", first_over_half, 23)\ncheck("P(50명 중 같은 생일)", round(p_shared(50), 4), 0.9704)\ncheck("has_pair 길이", len(has_pair), 20000)\ncheck("시뮬레이션이 정확한 값 근처", bool(abs(sim23 - 0.5073) < 0.015), True)\n',
        "explain": "23명이면 약 50.7%로 같은 생일이 있는 쪽이 더 그럴듯하고, 50명이면 97%입니다. 시뮬레이션 2만 번도 0.507 근처를 냅니다. 정렬하지 않고 `np.diff`를 쓰면 **나란히 서 있는 두 사람**만 비교하게 되어 22개 짝만 보고 나머지 231개 짝을 놓칩니다. 그러면 비율이 $1-(364/365)^{22} \\approx 6\\%$ 근처로 떨어지는데, 공교롭게 처음의 잘못된 직관과 비슷한 숫자라서 틀린 코드가 맞는 것처럼 보일 수 있습니다. 세기와 시뮬레이션을 둘 다 해 보는 이유가 이것입니다.",
        "hints": [
            "`p_all_diff`를 1에서 시작해 `for i in range(k)`로 `(365 - i) / 365`를 곱해 가세요. 시뮬레이션은 `np.sort(bdays, axis=1)` 뒤 `np.diff(..., axis=1) == 0`이 행에 하나라도 있는지(`any(axis=1)`) 봅니다.",
            "`exact23 = p_shared(23)`, `first_over_half = min(k for k in range(1, 100) if p_shared(k) > 0.5)`, `rng6 = np.random.default_rng(2106)`, `bdays = rng6.integers(0, 365, size=(20000, 23))`, `srt = np.sort(bdays, axis=1)`, `has_pair = (np.diff(srt, axis=1) == 0).any(axis=1)`, `sim23 = float(has_pair.mean())`",
        ],
    },
]
