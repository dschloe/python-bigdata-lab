"""회귀 트랙 8: 엘라스틱넷 (창작 문제, 가상 자료 + 짝이 되는 daylang 이론 글의 장난감 숫자)"""
import re

import numpy as np
import pandas as pd

SLUG = "rg08_elastic_net"
TITLE = "8. 엘라스틱넷"
PACKAGES = ["numpy", "pandas"]
PAPER = {
    "slug": "elastic-net-zou-hastie",
    "title": "엘라스틱넷: 릿지와 라쏘를 섞으면 닮은 변수가 함께 들어오는 이유",
    "date": "2026-12-24",
}
INTRO = """\
**목표:** 라쏘의 절댓값 벌점과 릿지의 제곱 벌점을 함께 쓰는 엘라스틱넷을 numpy로 직접 풉니다. 상관 0.9 장난감의 정확한 해, 똑같은 열을 두 번 넣었을 때 계수를 반반 나누는 모습, 두 벌점이 함께 들어간 좌표하강 갱신식, λ₁을 줄여 가는 경로, 닮은 두 변수의 계수를 묶어 주는 그룹 효과, 그리고 늘린 자료로 라쏘 문제로 바꿔 푸는 방법을 확인합니다.
**유형:** 회귀 트랙 · **도구:** numpy, pandas
**진행 방식:**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 직접 작성` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다.

> 이 수업의 규약(이론 글, glmnet과 같음): 열은 평균 0, 평균제곱 1로 표준화하고 `(1/2N)·‖y − Xb‖² + λ₁·‖b‖₁ + (λ₂/2)·‖b‖²`을 최소로 합니다. R = XᵀX/N, c = Xᵀy/N으로 쓰면 이것은 `½·bᵀ(R + λ₂I)b − cᵀb + λ₁·‖b‖₁`과 같습니다. glmnet의 (λ, α)와는 λ₁ = λα, λ₂ = λ(1 − α)로 바뀝니다. 상관 0.9 장난감은 이론 글의 숫자이고, `icecream_days.csv`는 직접 만든 **가상 자료**입니다.

**예상 시간:** 55분"""


def _mk(t):
    return {"solution": re.sub(r"«(.*?)»", r"\1", t), "stub": re.sub(r"«(.*?)»", "____", t)}


def _wrong(t, a, b):
    """정답 코드에서 한 곳을 바꾼 그럴듯한 오답."""
    s = re.sub(r"«(.*?)»", r"\1", t)
    assert a in s, a
    return s.replace(a, b, 1)


def generate(outdir):
    rng = np.random.default_rng(2412)
    n = 80
    temp = rng.normal(24, 5, n)
    temp_a = (temp + rng.normal(0, 0.6, n)).round(1)
    temp_b = (temp + rng.normal(0, 0.6, n)).round(1)
    humidity = rng.normal(60, 12, n).round(0)
    wind = rng.normal(3, 1.2, n).clip(0).round(1)
    sales = (20 + 6.0 * temp - 0.4 * humidity + rng.normal(0, 14, n)).round(0)
    pd.DataFrame(
        {"day": np.arange(1, n + 1), "temp_a": temp_a, "temp_b": temp_b, "humidity": humidity, "wind": wind, "sales": sales}
    ).to_csv(outdir / "icecream_days.csv", index=False, encoding="utf-8")


DATA_DESC = "제공된 데이터(icecream_days.csv)는 어느 아이스크림 가게의 80일 기록(가상)이다. `temp_a`, `temp_b`(가게 앞과 뒤에 단 온도계 두 개의 기온, ℃), `humidity`(습도, %), `wind`(풍속, m/s), `sales`(그날 판매 개수) 열이 있다. 두 온도계는 같은 기온을 재므로 거의 같은 값이다."
CSV = (
    "import numpy as np\nimport pandas as pd\n\n"
    'ice{k} = pd.read_csv("data/icecream_days.csv")\n'
    'X{k} = ice{k}[["temp_a", "temp_b", "humidity", "wind"]].to_numpy(dtype=float)\n'
    'y{k} = ice{k}["sales"].to_numpy(dtype=float)\n'
    "N{k} = len(y{k})\n"
)
SOFT = "def soft(z, g):\n    return np.sign(z) * np.maximum(np.abs(z) - g, 0.0)\n"
CD = (
    "def enet_cd(R, c, l1, l2, sweeps):\n"
    "    b = np.zeros(len(c))\n"
    "    for _ in range(sweeps):\n"
    "        for j in range(len(c)):\n"
    "            z = c[j] - R[j] @ b + R[j, j] * b[j]\n"
    "            b[j] = soft(z, l1) / (R[j, j] + l2)\n"
    "    return b\n"
)
TOY = (
    "import numpy as np\n\n"
    "R{k} = np.array([[1.0, 0.9], [0.9, 1.0]])   # 두 변수의 상관행렬 XᵀX/N\n"
    "c{k} = np.array([0.7, 0.6])                 # Xᵀy/N\n"
)

P1 = TOY.format(k=1) + (
    "l1, l2 = 0.1, 0.1\n"
    "I1 = np.eye(2)\n\n"
    "# 두 계수가 모두 양수라고 놓으면: (R + λ₂I) b = c − λ₁·(1, 1)\n"
    "enet1 = np.linalg.solve(R1 + «l2» * I1, c1 - «l1» * np.ones(2))\n"
    "lasso1 = np.array([c1[0] - l1, 0.0])                 # 같은 λ₁의 라쏘 해 (라쏘 수업)\n"
    "ridge1 = np.linalg.solve(R1 + l2 * I1, c1)            # 같은 λ₂의 릿지 해\n"
    "corrected1 = («1 + l2») * enet1                         # 보정한 엘라스틱넷\n"
    "kkt1 = c1 - (R1 + l2 * I1) @ enet1                    # 해인지 확인: 둘 다 λ₁이어야\n"
)
P2 = (
    "import numpy as np\n\n"
    "R2 = np.array([[1.0, 1.0], [1.0, 1.0]])   # 똑같은 열 두 개: 상관 1\n"
    "c2 = np.array([0.7, 0.7])\n\n\n"
    + SOFT +
    "\n\ndef enet_cd(R, c, l1, l2, sweeps):\n"
    "    b = np.zeros(len(c))\n"
    "    for _ in range(sweeps):\n"
    "        for j in range(len(c)):\n"
    "            z = c[j] - R[j] @ b + R[j, j] * b[j]\n"
    "            b[j] = soft(z, l1) / (R[j, j] + «l2»)\n"
    "    return b\n\n\n"
    "enet2 = enet_cd(R2, c2, 0.3, 0.1, 200)      # λ₁ = 0.3, λ₂ = 0.1\n"
    "lasso2 = enet_cd(R2, c2, 0.3, 0.0, 200)     # 비교: λ₂ = 0 (라쏘)\n\n"
    "# 같은 열이 k개일 때 각 계수: (c − λ₁) / (k + λ₂)\n"
    "copies2 = [(0.7 - 0.3) / («k» + 0.1) for k in (1, 2, 3, 5)]\n"
)
P3 = TOY.format(k=3) + "\n\n" + SOFT + (
    "\n\ndef enet_sweeps(R, c, l1, l2, sweeps):\n"
    "    b = np.zeros(len(c))\n"
    "    for _ in range(sweeps):\n"
    "        for j in range(len(c)):\n"
    "            z = c[j] - R[j] @ b + R[j, j] * b[j]\n"
    "            b[j] = «soft»(z, l1) / (R[j, j] + «l2»)\n"
    "    return b\n\n\n"
    "one3 = enet_sweeps(R3, c3, 0.1, 0.1, 1)\n"
    "two3 = enet_sweeps(R3, c3, 0.1, 0.1, 2)\n"
    "sol3 = enet_sweeps(R3, c3, 0.1, 0.1, 200)\n"
    "gap3 = [float(np.abs(enet_sweeps(R3, c3, 0.1, 0.1, s) - sol3).max()) for s in (5, 6)]\n"
    "ratio3 = gap3[1] / gap3[0]                    # 바퀴마다 남은 거리의 비\n"
)
P4 = TOY.format(k=4) + (
    "r4, l2 = R4[0, 1], 0.1\n\n"
    "# 둘째 변수가 (양수로) 들어오는 λ₁: c₂ − r·(c₁ − λ₁)/(1 + λ₂) = λ₁ 을 풀면\n"
    "l1_in4 = (c4[1] * (1 + l2) - r4 * c4[0]) / («(1 + l2) - r4»)\n\n\n"
    "def path(l1):\n"
    "    if l1 >= np.abs(c4).max():\n"
    "        return np.zeros(2)\n"
    "    if l1 >= l1_in4:\n"
    "        return np.array([(c4[0] - l1) / («1 + l2»), 0.0])\n"
    "    return np.linalg.solve(R4 + l2 * np.eye(2), c4 - l1 * np.ones(2))\n\n\n"
    "l1s4 = [0.5, 0.2, 0.15, 0.1, 0.05, 0.0]\n"
    "path4 = [path(l) for l in l1s4]\n"
    "l2_min4 = r4 * c4[0] / c4[1] - 1             # 이보다 λ₂가 커야 둘째 변수가 양수로 들어온다\n"
)
P5 = CSV.format(k=5) + (
    "\nXs5 = (X5 - X5.mean(axis=0)) / X5.std(axis=0)\n"
    "ys5 = (y5 - y5.«mean»()) / y5.«std»()                 # y도 평균 0, 평균제곱 1\n"
    "R5, c5 = Xs5.T @ Xs5 / N5, Xs5.T @ ys5 / N5\n"
    "r5 = R5[0, 1]                                         # 두 온도계의 상관\n\n"
    + SOFT + "\n\n" + CD +
    "\n\nlasso5 = enet_cd(R5, c5, 0.05, 0.0, 1000)\n"
    "enet5 = enet_cd(R5, c5, 0.05, 0.2, 1000)\n"
    "gap_lasso5 = abs(lasso5[0] - lasso5[1])\n"
    "gap_enet5 = abs(enet5[0] - enet5[1])\n"
    "bound5 = np.sqrt(2 * (1 - «r5»)) / 0.2                 # 그룹 효과의 상한 (λ₂ = 0.2)\n"
)
P6_SOL = CSV.format(k=6) + "\n\n" + SOFT + "\n\n" + CD + (
    "\n\nXs6 = (X6 - X6.mean(axis=0)) / X6.std(axis=0)\n"
    "yc6 = y6 - y6.mean()\n"
    "R6, c6 = Xs6.T @ Xs6 / N6, Xs6.T @ yc6 / N6\n"
    "l1, l2 = 1.0, 0.5\n\n"
    "naive6 = enet_cd(R6, c6, l1, l2, 1000)\n"
    "corrected6 = (1 + l2) * naive6\n\n"
    "p6 = X6.shape[1]\n"
    "X_aug6 = np.vstack([Xs6, np.sqrt(N6 * l2) * np.eye(p6)])   # 가짜 관측 p개\n"
    "y_aug6 = np.concatenate([yc6, np.zeros(p6)])\n"
    "R_aug6 = X_aug6.T @ X_aug6 / N6                              # 손실의 1/(2N)은 원래 N 그대로\n"
    "c_aug6 = X_aug6.T @ y_aug6 / N6\n"
    "aug6 = enet_cd(R_aug6, c_aug6, l1, 0.0, 1000)               # 늘린 자료의 라쏘\n"
)

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 두 벌점의 합
라쏘는 닮은 두 변수 중 하나만 골라 나머지를 0으로 두는 경향이 있고, 릿지는 0을 만들지 못합니다. 엘라스틱넷은 두 벌점을 더합니다.

```
(1/2N)·‖y − Xb‖²  +  λ₁·‖b‖₁  +  (λ₂/2)·‖b‖²
```

R = XᵀX/N, c = Xᵀy/N으로 정리하면 `½·bᵀ(R + λ₂I)b − cᵀb + λ₁·‖b‖₁`입니다. 말로 하면 **상관행렬의 대각선에 λ₂를 더해 놓고 푸는 라쏘**입니다.

제곱 벌점에 ½이 붙은 까닭: 미분하면 λ₂·b가 되어 깔끔합니다. 그래서 해의 조건은 (b가 모두 양수일 때)

```
(R + λ₂I)·b = c − λ₁·(1, …, 1)
```

입니다. ½을 잊고 λ₂/2를 더하면 다른 문제를 풉니다.

**naive와 보정:** 이 해를 그대로 쓰는 것을 naive 엘라스틱넷이라 하고, 두 번 줄인 것을 되돌리려고 (1 + λ₂)배 한 것을 보정판이라 부릅니다. 이 수업은 naive를 기본으로 하고 보정판은 따로 계산합니다.""",
        "title": "상관 0.9 장난감: 라쏘와 릿지 사이",
        "level": "하",
        "prompt": "- 상관 0.9 장난감 `R1`, `c1`에서 λ₁ = λ₂ = 0.1이다.\n- 두 계수가 모두 양수라고 놓고 엘라스틱넷 해 `enet1`을 구하시오. (빈칸 2개)\n- 같은 λ₁의 라쏘 해 `lasso1`, 같은 λ₂의 릿지 해 `ridge1`은 작성되어 있다. 보정판 `corrected1`을 구하시오. (빈칸 1개)\n- 해의 조건 확인 `kkt1`도 작성되어 있다.",
        **_mk(P1),
        "wrong": _wrong(P1, "R1 + l2 * I1, c1 - l1", "R1 + l2 / 2 * I1, c1 - l1"),
        "check": 'check("엘라스틱넷 (21/40, 1/40)", [round(float(v), 6) for v in enet1], [0.525, 0.025])\ncheck("라쏘", [round(float(v), 6) for v in lasso1], [0.6, 0.0])\ncheck("릿지", [round(float(v), 6) for v in ridge1], [0.575, 0.075])\ncheck("보정판", [round(float(v), 6) for v in corrected1], [0.5775, 0.0275])\ncheck("해의 조건: 둘 다 λ₁", [round(float(v), 6) for v in kkt1], [0.1, 0.1])\n',
        "explain": "엘라스틱넷 해는 (0.525, 0.025)로, 라쏘 (0.6, 0)처럼 첫째 변수가 대부분을 갖지만 둘째 변수도 작은 양수로 들어옵니다. 두 계수가 모두 양수이고 남은 상관이 둘 다 정확히 λ₁ = 0.1이라 해의 조건을 만족합니다. λ₂/2를 더하면 (0.615, −0.051)이 나와 '둘 다 양수'라는 가정부터 깨집니다. 벌점이 (λ₂/2)‖b‖²이면 그 미분이 λ₂·b라는 것, 곧 ½은 미분에서 사라진다는 것을 기억하세요.",
        "hints": [
            "대각선에 더하는 것은 λ₂, 오른쪽에서 빼는 것은 λ₁입니다. 보정판은 (1 + λ₂)배입니다.",
            "빈칸은 차례로 `l2`, `l1`, `1 + l2`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 똑같은 열 두 개: 반반으로 나눈다
두 열이 완전히 같으면 예측 Xb는 합 s = b₁ + b₂에만 달려 있습니다. 둘 다 0 이상이면 절댓값 몫 |b₁| + |b₂|도 s입니다. 그래서

- **라쏘**: 합이 같은 모든 나눔(0.4와 0, 0.2와 0.2, …)이 목적함수 값이 같습니다. 해가 하나로 정해지지 않고, 좌표하강은 먼저 갱신한 쪽에 몫을 다 줍니다.
- **엘라스틱넷**: 제곱 몫 b₁² + b₂² = s²/2 + (b₁ − b₂)²/2가 남아, 합이 같다면 **b₁ = b₂일 때 가장 작습니다.** 해가 하나이고 정확히 반반입니다.

숫자(이론 글): c = (0.7, 0.7), λ₁ = 0.3, λ₂ = 0.1이면 조건 0.7 − 2b − 0.1b = 0.3에서 b = 0.4/2.1 ≈ 0.1905씩입니다. 같은 열이 k개면 각 (c − λ₁)/(k + λ₂)입니다.

좌표하강 갱신은 라쏘와 같되 분모에 λ₂가 더해집니다: `b[j] = S(z, λ₁) / (R[j, j] + λ₂)`.""",
        "title": "같은 열을 두 번 넣으면",
        "level": "하",
        "prompt": "- 똑같은 열 두 개의 `R2`, `c2`가 있다.\n- 두 벌점을 모두 쓰는 좌표하강 `enet_cd`의 분모를 완성하시오. (빈칸 1개)\n- λ₁ = 0.3, λ₂ = 0.1의 해 `enet2`와 λ₂ = 0(라쏘)의 해 `lasso2`는 작성되어 있다.\n- 같은 열이 k = 1, 2, 3, 5개일 때의 각 계수 `copies2`를 구하시오. (빈칸 1개)",
        **_mk(P2),
        "wrong": _wrong(P2, "soft(z, l1) / (R[j, j] + l2)", "soft(z, l1) / R[j, j]"),
        "check": 'check("엘라스틱넷: 반반 (4/21씩)", [round(float(v), 6) for v in enet2], [round(4 / 21, 6), round(4 / 21, 6)])\ncheck("라쏘: 먼저 갱신한 쪽이 다 가져감", [round(float(v), 6) for v in lasso2], [0.4, 0.0])\ncheck("같은 열 k개의 각 계수", [round(v, 4) for v in copies2], [0.3636, 0.1905, 0.129, 0.0784])\n',
        "explain": "엘라스틱넷은 두 열에 정확히 4/21 = 0.1905씩 줍니다. 라쏘는 첫 열에 0.4를 몰아주고 둘째 열은 0인데, (0.2, 0.2)도 목적함수 값이 같아서 '어느 쪽을 고를지'가 갱신 순서라는 우연에 달려 있습니다. 분모에 λ₂를 빼먹으면 엘라스틱넷 코드가 라쏘가 되어 바로 이 (0.4, 0)이 나옵니다. 같은 열 k개의 각 계수는 혼자일 때의 (1 + λ₂)/(k + λ₂)배로, λ₂가 작을 때만 1/k에 가깝습니다.",
        "hints": [
            "릿지 몫은 분모에 λ₂를 더하는 것으로 들어갑니다. 같은 열 k개면 분모가 k + λ₂입니다.",
            "빈칸은 차례로 `l2`, `k`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 좌표하강: 먼저 임계, 그다음 나누기
나머지 계수를 고정하면 bⱼ 하나의 식은 `½(Rⱼⱼ + λ₂)bⱼ² − zⱼ·bⱼ + λ₁|bⱼ|`이고(zⱼ는 부분 잔차와의 상관), 그 답은

```
bⱼ ← S(zⱼ, λ₁) / (Rⱼⱼ + λ₂)
```

입니다. **소프트 임계를 먼저**(라쏘 몫), **그다음 나누기**(릿지 몫)입니다. 순서를 바꿔 S(zⱼ/(1 + λ₂), λ₁)로 쓰면 문턱이 사실상 λ₁(1 + λ₂)로 커져 다른 답이 됩니다.

장난감(이론 글), λ₁ = λ₂ = 0.1, (0, 0)에서 출발:
1. b₁ = S(0.7, 0.1)/1.1 = 6/11 ≈ 0.5455
2. b₂에 들어가는 값 0.6 − 0.9·6/11 ≈ 0.1091이 문턱 0.1을 넘으므로 b₂ = 0.0091/1.1 = 1/121

라쏘에서는 첫 바퀴에 b₁ = 0.6이 되어 b₂에 0.06만 남았습니다. 릿지 몫이 먼저 들어온 변수의 몫을 줄여 닮은 변수에게 자리를 남깁니다.""",
        "title": "두 벌점의 좌표하강",
        "level": "중",
        "prompt": "- 같은 장난감 `R3`, `c3`에서 λ₁ = λ₂ = 0.1이다.\n- 좌표하강 함수 `enet_sweeps`의 갱신식을 완성하시오. (빈칸 2개)\n- 한 바퀴 `one3`, 두 바퀴 `two3`, 200바퀴 `sol3`, 바퀴마다 남은 거리의 비 `ratio3`은 작성되어 있다.",
        **_mk(P3),
        "wrong": _wrong(P3, "soft(z, l1) / (R[j, j] + l2)", "soft(z / (R[j, j] + l2), l1)"),
        "check": 'check("한 바퀴 (6/11, 1/121)", [round(float(v), 6) for v in one3], [round(6 / 11, 6), round(1 / 121, 6)])\ncheck("두 바퀴", [round(float(v), 4) for v in two3], [0.5387, 0.0138])\ncheck("수렴한 해", [round(float(v), 6) for v in sol3], [0.525, 0.025])\ncheck("남은 거리의 비 = (0.9/1.1)²", round(float(ratio3), 4), round((0.9 / 1.1) ** 2, 4))\n',
        "explain": "첫 바퀴 (6/11, 1/121), 둘째 바퀴 (0.5387, 0.0138)을 지나 (0.525, 0.025)로 다가갑니다. 바퀴마다 남은 거리는 0.6694 = (0.9/1.1)²배로, 라쏘의 0.81 = 0.9²보다 빨리 줄어듭니다. λ₂가 '보이는 상관'을 0.9/1.1로 낮춘 효과입니다. 나누기를 임계보다 먼저 하면 첫 바퀴 b₁이 0.536이 되고 수렴점도 (0.52, 0.02)로 달라집니다. 두 연산은 순서를 바꿀 수 없습니다.",
        "hints": [
            "부분 잔차의 상관 z에 먼저 소프트 임계(문턱 λ₁)를 하고, 그 결과를 Rⱼⱼ + λ₂로 나눕니다.",
            "빈칸은 차례로 `soft`, `l2`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 λ₂를 고정하고 λ₁을 줄이면
0이 되는 문턱은 λ₁만 정합니다(bⱼ = 0이면 λ₂·bⱼ = 0이므로). 그래서 λ₁ ≥ max|cⱼ| = 0.7이면 라쏘처럼 모두 0입니다. λ₂ = 0.1로 두고 λ₁을 줄이면(이론 글의 경로):

1. **b₁만 양수**: 0.7 − 1.1·b₁ = λ₁에서 b₁ = (0.7 − λ₁)/1.1. 라쏘보다 1.1배 작습니다.
2. 둘째 변수의 남은 상관 0.6 − 0.9·b₁이 λ₁에 닿는 곳에서 들어옵니다. 정리하면 일반 식은

```
λ₁(진입) = ( c₂·(1 + λ₂) − r·c₁ ) / ( (1 + λ₂) − r )
```

장난감에서는 0.03/0.2 = 0.15입니다.
3. 그 아래에서는 둘 다 양수: (R + λ₂I)b = c − λ₁(1, 1).

라쏘에서는 둘째 변수가 λ₁ < 3/190에서 **음수로** 들어왔습니다. 엘라스틱넷에서는 λ₁ < 0.15에서 **양수로** 들어옵니다. 그러려면 진입 식의 분자가 양수, 곧 λ₂ > r·c₁/c₂ − 1 = 1/20이어야 합니다.""",
        "title": "엘라스틱넷 경로 (λ₂ = 0.1)",
        "level": "중",
        "prompt": "- 같은 장난감 `R4`, `c4`, λ₂ = 0.1이다.\n- 둘째 변수가 들어오는 λ₁ `l1_in4`를 구하시오. (빈칸 1개)\n- 구간마다 해를 주는 `path(l1)`의 둘째 구간(b₁만 양수)을 완성하시오. (빈칸 1개)\n- λ₁ = 0.5, 0.2, 0.15, 0.1, 0.05, 0의 경로 `path4`와 `l2_min4`는 작성되어 있다.",
        **_mk(P4),
        "wrong": _wrong(P4, "/ ((1 + l2) - r4)", "/ ((1 + l2) + r4)"),
        "check": 'check("둘째 변수가 들어오는 λ₁", round(float(l1_in4), 6), 0.15)\ncheck("경로", [[round(float(v), 4) for v in b] for b in path4], [[0.1818, 0.0], [0.4545, 0.0], [0.5, 0.0], [0.525, 0.025], [0.55, 0.05], [0.575, 0.075]])\ncheck("λ₁ = 0이면 릿지 해", [round(float(v), 6) for v in path4[-1]], [0.575, 0.075])\ncheck("양수로 들어오는 λ₂의 하한", round(float(l2_min4), 6), 0.05)\n',
        "explain": "λ₁이 0.7에서 0.15까지는 b₁만 (0.7 − λ₁)/1.1로 자라고, 0.15 아래에서 둘째 변수가 양수로 들어와 λ₁ = 0에서 릿지 해 (0.575, 0.075)에 닿습니다. 분모를 (1 + λ₂) + r로 쓰면 진입점이 0.015가 되어 λ₁ = 0.1, 0.05에서도 b₂ = 0이라고 잘못 계산합니다. 1.1b₁ 꼴의 부등식에서 λ₁의 계수를 정리하면 (1 + λ₂) − r이 나오는데, 라쏘 수업의 1 + r과 헷갈리기 쉬운 자리입니다. λ₂의 하한 1/20은 릿지 수업에서 둘째 계수가 0을 지나던 k와 같은 값입니다.",
        "hints": [
            "c₂ − r(c₁ − λ₁)/(1 + λ₂) = λ₁의 양변에 1 + λ₂를 곱해 λ₁을 모으면 분모는 (1 + λ₂) − r입니다. 둘째 구간의 b₁은 (c₁ − λ₁)/(1 + λ₂).",
            "빈칸은 차례로 `(1 + l2) - r4`, `1 + l2`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 그룹 효과: 닮은 두 변수의 계수는 가깝다
열과 y를 모두 평균 0, 평균제곱 1로 표준화하고, 상관이 r인 두 변수 i, j가 같은 부호로 들어왔다면

```
|bᵢ − bⱼ|  ≤  √(2(1 − r)) / λ₂
```

입니다(이론 글이 해의 조건, 코시–슈바르츠 부등식, 잔차의 크기 ≤ y의 크기로 유도). 말로 하면: **r이 1에 가까울수록, λ₂가 클수록 두 계수가 묶입니다.** λ₂ = 0인 라쏘에는 이런 보장이 없어서, 거의 같은 두 변수의 몫을 들쭉날쭉하게 나눕니다.

상한은 y를 표준화했다는 가정 위의 식입니다. y를 평균만 빼고 그대로 쓰면 계수의 단위가 y의 표준편차만큼 커지고, 상한에도 그만큼을 곱해야 합니다.""",
        "title": "온도계 두 개의 계수",
        "level": "중",
        "prompt": DATA_DESC + "\n- 설명변수는 평균 0, 평균제곱 1로 표준화되어 있다. y도 같은 방식으로 표준화해 `ys5`를 만드시오. (빈칸 2개)\n- λ₁ = 0.05에서 라쏘(λ₂ = 0)와 엘라스틱넷(λ₂ = 0.2)을 풀고 두 온도계 계수의 차 `gap_lasso5`, `gap_enet5`는 작성되어 있다.\n- 그룹 효과의 상한 `bound5`를 구하시오. (빈칸 1개)",
        **_mk(P5),
        "wrong": _wrong(P5, "ys5 = (y5 - y5.mean()) / y5.std()", "ys5 = y5 - y5.mean()"),
        "check": 'check("두 온도계의 상관", round(float(r5), 4), 0.9887)\ncheck("라쏘 (temp_a, temp_b)", [round(float(v), 3) for v in lasso5[:2]], [0.158, 0.703])\ncheck("엘라스틱넷 (temp_a, temp_b)", [round(float(v), 3) for v in enet5[:2]], [0.376, 0.405])\ncheck("상한", round(float(bound5), 4), 0.7512)\ncheck("엘라스틱넷의 차는 상한 아래", bool(gap_enet5 <= bound5), True)\ncheck("라쏘의 차가 훨씬 크다", bool(gap_lasso5 > 10 * gap_enet5), True)\n',
        "explain": "두 온도계는 상관 0.989로 거의 같은데, 라쏘는 (0.158, 0.703)으로 한쪽에 몫을 몰아줍니다. 엘라스틱넷(λ₂ = 0.2)은 (0.376, 0.405)로 거의 반반이고, 차 0.029는 상한 0.751보다 한참 작습니다(상한은 느슨하지만 r → 1이면 0으로 갑니다). y를 표준화하지 않으면 계수가 판매 개수 단위가 되어 13, 14처럼 커지고 상한 식과 비교할 수 없게 됩니다. 같은 λ₁도 y의 단위에 따라 세기가 달라진다는 점이 함께 드러납니다.",
        "hints": [
            "y에서 평균을 빼고 (n으로 나눈) 표준편차로 나눕니다. 상한에는 두 온도계의 상관을 넣습니다.",
            "빈칸은 차례로 `mean`, `std`, `r5`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 늘린 자료: 엘라스틱넷을 라쏘로 바꿔 푼다
릿지 수업에서 가짜 행을 붙이면 제곱 벌점이 생겼습니다. 여기서도 같은 일을 합니다. 표준화한 X 아래에 √(N·λ₂)·I를 붙이고 y 아래에 0을 붙인 자료로 **손실의 1/(2N)은 원래 N 그대로** 라쏘를 풀면

```
(1/2N)·‖y* − X*b‖² = (1/2N)·‖y − Xb‖² + (1/2N)·N·λ₂·‖b‖² = (1/2N)·‖y − Xb‖² + (λ₂/2)·‖b‖²
```

이 되어 naive 엘라스틱넷과 정확히 같은 문제입니다. 가짜 행의 무게가 √λ₂가 아니라 √(N·λ₂)인 것은 손실이 N으로 나뉘어 있기 때문입니다(라쏘 수업의 'λ와 Nλ'와 같은 이야기).

이 동치 덕분에 라쏘 소프트웨어 하나로 엘라스틱넷을 풀 수 있고, 관측보다 변수가 많아도(p > N) 가짜 행 p개가 붙어 늘 풀립니다.""",
        "title": "naive, 보정, 늘린 자료",
        "level": "상",
        "prompt": DATA_DESC + "\n- 설명변수를 평균 0, 평균제곱 1로 표준화하고 y는 평균만 빼서 `R6`, `c6`를 만드시오(y의 단위는 판매 개수 그대로).\n- 앞 문제들의 `soft`, `enet_cd(R, c, l1, l2, sweeps)`를 정의하고, λ₁ = 1.0, λ₂ = 0.5의 naive 해 `naive6`(1000바퀴)와 보정판 `corrected6`을 구하시오.\n- 늘린 자료 `X_aug6`, `y_aug6`를 만들고 그 R, c(둘 다 원래 N6으로 나눔)로 λ₂ = 0인 라쏘를 풀어 `aug6`에 저장하시오.",
        "stub": CSV.format(k=6) + "\n# 직접 작성\n",
        "solution": P6_SOL,
        "wrong": P6_SOL.replace("np.sqrt(N6 * l2) * np.eye(p6)", "np.sqrt(l2) * np.eye(p6)"),
        "check": 'check("naive 해", [round(float(v), 3) for v in naive6], [11.282, 11.661, 0.0, -0.439])\ncheck("보정판", [round(float(v), 3) for v in corrected6], [16.923, 17.491, 0.0, -0.658])\ncheck("늘린 자료의 라쏘 = naive 엘라스틱넷", round(float(np.abs(aug6 - naive6).max()), 8), 0.0)\n',
        "explain": "늘린 자료의 라쏘는 naive 엘라스틱넷과 소수점 여덟째 자리까지 같습니다. 가짜 행의 무게를 √λ₂로 두면 제곱 벌점이 λ₂/N, 곧 80분의 1로 약해져 라쏘에 가까운 답이 나옵니다. 보정판은 naive를 1.5배 한 것으로, 두 벌점이 계수를 '두 번' 줄인 것을 되돌린 값입니다. 어느 판을 보고하는지는 소프트웨어마다 다르므로(glmnet과 scikit-learn은 naive) 비교할 때 먼저 확인합니다.",
        "hints": [
            "`Xs6 = (X6 - X6.mean(axis=0)) / X6.std(axis=0)`, `R6, c6 = Xs6.T @ Xs6 / N6, Xs6.T @ yc6 / N6`, `naive6 = enet_cd(R6, c6, 1.0, 0.5, 1000)`, `corrected6 = 1.5 * naive6`.",
            "`X_aug6 = np.vstack([Xs6, np.sqrt(N6 * 0.5) * np.eye(4)])`, `y_aug6 = np.concatenate([yc6, np.zeros(4)])`, `aug6 = enet_cd(X_aug6.T @ X_aug6 / N6, X_aug6.T @ y_aug6 / N6, 1.0, 0.0, 1000)`",
        ],
    },
]
