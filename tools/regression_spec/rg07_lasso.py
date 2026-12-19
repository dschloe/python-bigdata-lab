"""회귀 트랙 7: 라쏘 회귀 (창작 문제, 가상 자료 + 짝이 되는 daylang 이론 글의 장난감 숫자)"""
import re

import numpy as np
import pandas as pd

SLUG = "rg07_lasso"
TITLE = "7. 라쏘 회귀"
PACKAGES = ["numpy", "pandas"]
PAPER = {
    "slug": "lasso-regression-tibshirani",
    "title": "라쏘 회귀: 벌점을 절댓값으로 바꾸면 약한 계수가 정확히 0이 되는 이유",
    "date": "2026-12-17",
}
INTRO = """\
**목표:** 계수의 절댓값 합에 벌점을 주는 라쏘 회귀를 numpy로 직접 풉니다. 변수 하나일 때의 답인 소프트 임계 S(z, λ), 열이 서로 직교할 때의 닫힌 꼴, 한 좌표씩 푸는 좌표하강, 해인지 확인하는 조건(KKT), λ를 줄여 가며 계수가 하나씩 0에서 깨어나는 경로를 차례로 계산합니다.
**유형:** 회귀 트랙 · **도구:** numpy, pandas
**진행 방식:**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 직접 작성` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다.

> 이 수업의 규약(이론 글, glmnet과 같음): 관측 N개, 설명변수의 열은 **평균 0, 평균제곱 1**로 표준화하고 반응변수는 평균만 뺀 뒤 `(1/2N)·‖y − Xb‖² + λ·‖b‖₁`을 최소로 합니다. 그러면 R = XᵀX/N이 상관행렬, c = Xᵀy/N입니다. 지난 수업 릿지의 k와는 크기 규약이 다르니 섞지 마세요. 상관 0.9 장난감은 이론 글의 숫자이고, `exam_habits.csv`는 직접 만든 **가상 자료**입니다.

**예상 시간:** 55분"""


def _mk(t):
    return {"solution": re.sub(r"«(.*?)»", r"\1", t), "stub": re.sub(r"«(.*?)»", "____", t)}


def _wrong(t, a, b):
    """정답 코드에서 한 곳을 바꾼 그럴듯한 오답."""
    s = re.sub(r"«(.*?)»", r"\1", t)
    assert a in s, a
    return s.replace(a, b, 1)


def generate(outdir):
    rng = np.random.default_rng(1707)
    n = 60
    phone = rng.normal(3, 1.2, n).clip(0.2).round(1)
    study = (10 - 1.3 * phone + rng.normal(0, 2.0, n)).clip(0).round(1)
    attend = (70 + 2.2 * study + rng.normal(0, 4, n)).clip(0, 100).round(0)
    sleep = rng.normal(6.5, 0.9, n).round(1)
    commute = rng.normal(40, 15, n).clip(5).round(0)
    club = rng.normal(3, 1.5, n).clip(0).round(1)
    score = (40 + 2.0 * study - 6.0 * phone + 0.15 * attend + 1.0 * sleep + rng.normal(0, 5, n)).round(1)
    pd.DataFrame(
        {"student": np.arange(1, n + 1), "study_h": study, "phone_h": phone, "attend_pct": attend,
         "sleep_h": sleep, "commute_min": commute, "club_h": club, "score": score}
    ).to_csv(outdir / "exam_habits.csv", index=False, encoding="utf-8")


DATA_DESC = "제공된 데이터(exam_habits.csv)는 어느 과목 수강생 60명의 생활 기록과 기말 점수(가상)이다. 설명변수는 `study_h`(하루 공부 시간), `phone_h`(하루 휴대폰 시간), `attend_pct`(출석률, %), `sleep_h`(수면 시간), `commute_min`(통학 시간, 분), `club_h`(동아리 시간)이고 반응변수는 `score`(기말 점수)이다."
COLS = '["study_h", "phone_h", "attend_pct", "sleep_h", "commute_min", "club_h"]'
CSV = (
    "import numpy as np\nimport pandas as pd\n\n"
    'exam{k} = pd.read_csv("data/exam_habits.csv")\n'
    "cols{k} = " + COLS + "\n"
    "X{k} = exam{k}[cols{k}].to_numpy(dtype=float)\n"
    'y{k} = exam{k}["score"].to_numpy(dtype=float)\n'
    "N{k} = len(y{k})\n"
)
SOFT = "def soft(z, g):\n    return np.sign(z) * np.maximum(np.abs(z) - g, 0.0)\n"
TOY = (
    "import numpy as np\n\n"
    "R{k} = np.array([[1.0, 0.9], [0.9, 1.0]])   # 두 변수의 상관행렬 XᵀX/N\n"
    "c{k} = np.array([0.7, 0.6])                 # Xᵀy/N\n"
)

P1 = (
    "import numpy as np\n\n\n"
    "def soft(z, g):\n"
    "    return np.«sign»(z) * np.maximum(np.«abs»(z) - g, 0.0)\n\n\n"
    "z1 = np.array([2.0, 1.0, 0.6, 0.5, 0.3, -1.0])   # 최소제곱 계수 (열 하나)\n"
    "lam1 = 0.5\n"
    "lasso1 = soft(z1, lam1)\n"
    "ridge1 = z1 / (1 + «lam1»)                         # 같은 규약의 릿지: 비율로 줄인다\n"
)
P2 = (
    "import numpy as np\n\n"
    "# 서로 직교하는 ±1 열 네 개 (각 열의 평균 0, 평균제곱 1)\n"
    "X2 = np.array([[1, 1, 1, 1], [-1, 1, -1, 1], [1, -1, -1, 1], [-1, -1, 1, 1],\n"
    "               [1, 1, 1, -1], [-1, 1, -1, -1], [1, -1, -1, -1], [-1, -1, 1, -1]], dtype=float)\n"
    "y2 = np.array([4.45, 0.65, 4.85, 2.25, 3.55, 1.35, 3.95, 2.95])\n"
    "N2 = len(y2)\n\n"
    + SOFT +
    "\nR2 = X2.T @ X2 / N2                       # 단위행렬이어야 한다\n"
    "z2 = X2.T @ (y2 - y2.«mean»()) / «N2»        # 최소제곱 계수 = c\n"
    "lasso2 = «soft»(z2, 0.4)\n"
)
P3 = TOY.format(k=3) + "\n\n" + SOFT + (
    "\n\ndef lasso_cd(R, c, lam, sweeps):\n"
    "    b = np.zeros(len(c))\n"
    "    for _ in range(sweeps):\n"
    "        for j in range(len(c)):\n"
    "            z = c[j] - R[j] @ b + «R[j, j] * b[j]»   # 나머지 변수로 설명하고 남은 상관\n"
    "            b[j] = soft(z, lam) / «R[j, j]»\n"
    "    return b\n\n\n"
    "one3 = lasso_cd(R3, c3, 0.1, 1)          # λ = 0.1, 한 바퀴\n"
    "two3 = lasso_cd(R3, c3, 0.1, 2)          # 두 바퀴\n"
    "small3 = lasso_cd(R3, c3, 0.01, «300»)     # λ = 0.01, 오래\n"
)
P4 = TOY.format(k=4) + (
    "r4 = R4[0, 1]\n\n"
    "lam_max4 = np.abs(c4).max()                         # 이 이상이면 모두 0\n"
    "lam_in4 = (r4 * c4[0] - c4[1]) / («1 + r4»)            # 둘째 변수가 (음수로) 들어오는 λ\n\n\n"
    "def toy(lam):\n"
    "    if lam >= lam_max4:\n"
    "        return np.zeros(2)\n"
    "    if lam >= lam_in4:\n"
    "        return np.array([c4[0] - «lam», 0.0])\n"
    "    return np.linalg.solve(R4, c4 - lam * np.array([1.0, -1.0]))   # 부호 (+, -)\n\n\n"
    "lams4 = [0.5, 0.1, 0.02, 0.01, 0.0]\n"
    "path4 = [toy(l) for l in lams4]\n"
    "kkt4 = [c4 - R4 @ b for b in path4]                 # 남은 상관 c − Rb\n"
)
P5 = CSV.format(k=5) + (
    "\nXs5 = (X5 - X5.mean(axis=0)) / X5.std(axis=0)   # 평균 0, 평균제곱 1\n"
    "yc5 = y5 - y5.mean()\n"
    "R5, c5 = Xs5.T @ Xs5 / N5, Xs5.T @ yc5 / N5\n\n"
    + SOFT +
    "\n\ndef lasso_cd(R, c, lam, b, sweeps=200):\n"
    "    b = b.copy()\n"
    "    for _ in range(sweeps):\n"
    "        for j in range(len(c)):\n"
    "            b[j] = soft(c[j] - R[j] @ b + R[j, j] * b[j], lam) / R[j, j]\n"
    "    return b\n\n\n"
    "lam_max5 = np.«abs»(c5).max()\n"
    "lams5 = lam_max5 * 0.01 ** (np.arange(20) / 19)   # λ_max에서 그 1/100까지 20단계\n"
    "b5 = np.zeros(6)\n"
    "path5 = []\n"
    "for lam in lams5:\n"
    "    b5 = lasso_cd(R5, c5, lam, «b5»)                # 직전 해에서 출발 (warm start)\n"
    "    path5.append(b5)\n"
    "path5 = np.array(path5)\n"
    "nonzero5 = (path5 «!=» 0).sum(axis=1)               # 단계마다 0이 아닌 계수 수\n"
)
P6_SOL = CSV.format(k=6) + "\n\n" + SOFT + (
    "\n\ndef lasso_fit(X, y, lam, sweeps=300):\n"
    "    N = len(y)\n"
    "    mean, sd = X.mean(axis=0), X.std(axis=0)      # 평균제곱 1: n으로 나눈 표준편차\n"
    "    Xs = (X - mean) / sd\n"
    "    yc = y - y.mean()\n"
    "    R = Xs.T @ Xs / N\n"
    "    c = Xs.T @ yc / N\n"
    "    b = np.zeros(X.shape[1])\n"
    "    for _ in range(sweeps):\n"
    "        for j in range(len(c)):\n"
    "            b[j] = soft(c[j] - R[j] @ b + R[j, j] * b[j], lam) / R[j, j]\n"
    "    slope = b / sd\n"
    "    icpt = y.mean() - mean @ slope\n"
    "    return icpt, slope\n\n\n"
    "icpt6, slope6 = lasso_fit(X6, y6, 1.0)\n"
    "kept6 = [name for name, s in zip(cols6, slope6) if s != 0]\n"
)

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 소프트 임계: 변수 하나일 때의 라쏘
표준화한 열이 하나뿐이면 최소제곱 계수는 z = c = xᵀy/N이고, 라쏘가 최소로 하는 식은 (상수를 빼면)

```
g(b) = ½(b − z)² + λ|b|
```

입니다. |b|가 b = 0에서 꺾여 있으므로 세 경우로 나눕니다.
- b > 0: 미분해 0으로 놓으면 b = z − λ. 양수이려면 z > λ.
- b < 0: b = z + λ. 음수이려면 z < −λ.
- |z| ≤ λ: 왼쪽은 내려가고 오른쪽은 올라가므로 꺾인 점 b = 0이 바닥.

세 경우를 한 식으로 쓰면

```
S(z, λ) = sign(z) · max(|z| − λ, 0)
```

말로 하면 '**절댓값을 λ만큼 깎고, 0 아래로 내려가면 0, 원래 부호는 되살린다.**' 같은 규약의 릿지는 z/(1 + λ)로 비율만 줄이므로 정확히 0이 되지 않습니다.

작은 예: λ = 0.5에서 z = 0.3 → 0, z = 1 → 0.5, z = −1 → −0.5.""",
        "title": "소프트 임계 함수",
        "level": "하",
        "prompt": "- 소프트 임계 함수 `soft(z, g)`를 완성하시오. (빈칸 2개)\n- 최소제곱 계수 `z1` 여섯 개에 λ = 0.5를 적용한 라쏘 해 `lasso1`과, 같은 규약의 릿지 해 `ridge1` = z/(1 + λ)를 구하시오. (빈칸 1개)",
        **_mk(P1),
        "wrong": _wrong(P1, "np.sign(z) * np.maximum", "np.maximum"),
        "check": 'check("라쏘", [round(float(v), 6) for v in lasso1], [1.5, 0.5, 0.1, 0.0, 0.0, -0.5])\ncheck("릿지", [round(float(v), 6) for v in ridge1], [round(4 / 3, 6), round(2 / 3, 6), 0.4, round(1 / 3, 6), 0.2, round(-2 / 3, 6)])\ncheck("라쏘에서 정확히 0인 개수", int((lasso1 == 0).sum()), 2)\ncheck("릿지에서 정확히 0인 개수", int((ridge1 == 0).sum()), 0)\n',
        "explain": "라쏘는 |z| ≤ 0.5인 두 계수를 정확히 0으로 두고, 나머지는 0.5만큼 0 쪽으로 평행이동합니다(2 → 1.5, −1 → −0.5). 릿지는 모두 3분의 2를 남겨 0이 하나도 없습니다. z = 2에서는 라쏘(1.5)가 릿지(1.33)보다 덜 줄인다는 점도 눈여겨보세요. `sign`을 빠뜨리면 z = −1이 +0.5가 되어 음의 효과가 양의 효과로 뒤집힙니다. 양수만 넣어 시험하면 이 실수를 놓칩니다.",
        "hints": [
            "부호를 되살리는 함수와 절댓값 함수입니다. 릿지는 1 + λ로 나눕니다.",
            "빈칸은 차례로 `sign`, `abs`, `lam1`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 열이 직교하면: 좌표마다 소프트 임계
설명변수들의 상관이 모두 0이어서 R = XᵀX/N = I이면, 라쏘의 목적함수가 좌표마다 따로 떨어집니다. 그래서 답이 바로 나옵니다.

```
b̂ⱼ = S(zⱼ, λ),    zⱼ = xⱼᵀ(y − ȳ) / N   (최소제곱 계수)
```

이 규약에서 c = Xᵀy/N의 **N으로 나누기**가 중요합니다. 목적함수에 1/(2N)이 붙어 있어서 λ가 '평균제곱 오차 한 단위'에 맞춰져 있기 때문입니다. N으로 나누지 않으면 z가 N배가 되어 같은 λ가 N배 약해집니다.

비교: **하드 임계**는 |z| > λ인 계수를 그대로 두고 나머지만 0으로 만듭니다(변수 선택 후 최소제곱). 라쏘는 0으로 만드는 것에 더해 남는 계수도 λ만큼 줄입니다.""",
        "title": "직교 설계의 닫힌 꼴",
        "level": "하",
        "prompt": "- ±1로 된 서로 직교하는 열 네 개 `X2`(관측 8개)와 반응 `y2`가 있다.\n- 최소제곱 계수 `z2` = Xᵀ(y − ȳ)/N을 구하시오. (빈칸 2개)\n- λ = 0.4의 라쏘 해 `lasso2`를 구하시오. (빈칸 1개)",
        **_mk(P2),
        "wrong": _wrong(P2, "lasso2 = soft(z2, 0.4)", "lasso2 = np.where(np.abs(z2) > 0.4, z2, 0.0)"),
        "check": 'check("R2는 단위행렬", [[float(v) for v in row] for row in R2], [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0]])\ncheck("최소제곱 계수", [round(float(v), 6) for v in z2], [1.2, -0.5, 0.3, 0.05])\ncheck("최소제곱과 같다", [round(float(v), 6) for v in np.linalg.lstsq(np.c_[np.ones(N2), X2], y2, rcond=None)[0][1:]], [1.2, -0.5, 0.3, 0.05])\ncheck("라쏘 λ = 0.4", [round(float(v), 6) for v in lasso2], [0.8, -0.1, 0.0, 0.0])\n',
        "explain": "직교 설계에서는 최소제곱 계수가 (1.2, −0.5, 0.3, 0.05)로 각 열과 y의 내적을 N으로 나눈 값이고, 라쏘는 그 각각에 소프트 임계를 적용한 (0.8, −0.1, 0, 0)입니다. 하드 임계(`np.where`)는 0이 되는 자리는 같지만 남은 계수를 (1.2, −0.5)로 그대로 둡니다. 라쏘의 '줄이기'를 빠뜨린 것으로, 선택과 수축을 한꺼번에 하는 것이 라쏘라는 점을 놓친 답입니다.",
        "hints": [
            "y에서 평균을 빼고, 열과의 내적을 관측 수로 나눕니다. 라쏘 해는 앞 문제의 함수입니다.",
            "빈칸은 차례로 `mean`, `N2`, `soft`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 좌표하강: 한 번에 한 좌표씩
변수가 여럿이고 서로 상관이 있으면 닫힌 꼴이 없습니다. 그래도 **나머지 계수를 고정하면** 목적함수는 bⱼ 하나의 함수이고 그 모양은 앞의 ½(b − z)² + λ|b|입니다. 그래서

```
bⱼ ← S( cⱼ − Σ_{l≠j} Rⱼₗ bₗ ,  λ ) / Rⱼⱼ
```

를 j = 1, 2, …에 대해 돌아가며 되풀이합니다(한 바퀴 = 모든 좌표를 한 번씩). 괄호 안은 '나머지 변수로 설명하고 남은 잔차와 xⱼ의 상관'입니다.

코드로는 Σ_{l≠j}를 따로 만들지 않고 `R[j] @ b`(자기 자신까지 포함한 합)를 쓴 뒤 **자기 몫 `R[j, j] * b[j]`를 다시 더해** 빼 줍니다.

장난감(이론 글): λ = 0.1, (0, 0)에서 출발하면 b₁ = S(0.7, 0.1) = 0.6, 그다음 b₂에 들어가는 값은 0.6 − 0.9·0.6 = 0.06이 문턱 0.1을 넘지 못해 b₂ = 0. 첫째 변수가 몫을 먼저 가져가 닮은 둘째 변수에게 남은 상관이 부족한 것입니다.""",
        "title": "장난감에서 좌표하강",
        "level": "중",
        "prompt": "- 상관 0.9 장난감 `R3`, `c3`가 있다.\n- 좌표하강 함수 `lasso_cd(R, c, lam, sweeps)`의 갱신식을 완성하시오. (빈칸 2개)\n- λ = 0.1로 한 바퀴(`one3`)와 두 바퀴(`two3`), λ = 0.01로 오래(`small3`) 돌리시오. (빈칸 1개: 바퀴 수 300)",
        **_mk(P3),
        "wrong": _wrong(P3, "z = c[j] - R[j] @ b + R[j, j] * b[j]", "z = c[j] - R[j] @ b"),
        "check": 'check("λ = 0.1, 한 바퀴", [round(float(v), 6) for v in one3], [0.6, 0.0])\ncheck("λ = 0.1, 두 바퀴 (그대로)", [round(float(v), 6) for v in two3], [0.6, 0.0])\ncheck("λ = 0.01의 해 (141/190, −11/190)", [round(float(v), 6) for v in small3], [round(141 / 190, 6), round(-11 / 190, 6)])\n',
        "explain": "λ = 0.1에서는 한 바퀴 만에 (0.6, 0)에 닿고 둘째 바퀴에서 아무것도 바뀌지 않습니다. λ = 0.01에서는 두 계수가 모두 0이 아닌 (141/190, −11/190) = (0.7421, −0.0579)로 지그재그를 그리며 천천히 다가갑니다(이론 글은 바퀴마다 남은 거리가 0.81 = 0.9²배라고 측정했습니다). 자기 몫을 다시 더하지 않으면 bⱼ의 현재 값까지 빼 버려, 두 번째 바퀴부터 계수가 0과 다른 값 사이를 오락가락하며 엉뚱한 곳에 멈춥니다.",
        "hints": [
            "`R[j] @ b`에는 자기 자신 Rⱼⱼbⱼ가 들어 있으니 다시 더해 줍니다. 나누는 값은 대각 성분입니다.",
            "빈칸은 차례로 `R[j, j] * b[j]`, `R[j, j]`, `300`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 해인지 확인하는 조건과 장난감의 경로
라쏘 해 b에서 '남은 상관' c − Rb는 다음을 만족합니다(KKT 조건).

- bⱼ ≠ 0인 변수: (c − Rb)ⱼ = λ·sign(bⱼ)  (들어온 변수는 남은 상관이 정확히 ±λ)
- bⱼ = 0인 변수: |(c − Rb)ⱼ| ≤ λ  (문턱을 넘지 못해 들어올 자격이 없음)

이 조건으로 장난감의 경로를 손으로 풀 수 있습니다.
1. b = 0이면 남은 상관이 c 자체이므로 λ ≥ λ_max = max|cⱼ| = 0.7에서 모두 0.
2. b₁만 양수: 첫 조건 0.7 − b₁ = λ에서 b₁ = 0.7 − λ. 둘째 변수의 조건 |0.6 − 0.9(0.7 − λ)| ≤ λ는 −λ ≤ −0.03 + 0.9λ, 곧 λ ≥ 0.03/1.9 = 3/190일 때 성립.
3. λ < 3/190: b₂가 음수로 들어와 R·b = c − λ·(1, −1)을 풉니다.

일반 식으로 쓰면 둘째 변수가 들어오는 λ는 (r·c₁ − c₂)/(1 + r)입니다.""",
        "title": "장난감의 라쏘 경로와 KKT",
        "level": "중",
        "prompt": "- 같은 장난감 `R4`, `c4`가 있다.\n- `lam_max4`는 작성되어 있다. 둘째 변수가 들어오는 λ `lam_in4`를 구하시오. (빈칸 1개)\n- 구간마다 해를 주는 함수 `toy(lam)`의 둘째 구간을 완성하시오. (빈칸 1개)\n- λ = 0.5, 0.1, 0.02, 0.01, 0의 해 `path4`와 남은 상관 `kkt4`는 작성되어 있다.",
        **_mk(P4),
        "wrong": _wrong(P4, "(r4 * c4[0] - c4[1]) / (1 + r4)", "(r4 * c4[0] - c4[1]) / (1 - r4)"),
        "check": 'check("λ_max", round(float(lam_max4), 6), 0.7)\ncheck("둘째 변수가 들어오는 λ = 3/190", round(float(lam_in4), 6), round(3 / 190, 6))\ncheck("경로", [[round(float(v), 4) for v in b] for b in path4], [[0.2, 0.0], [0.6, 0.0], [0.68, 0.0], [0.7421, -0.0579], [0.8421, -0.1579]])\ncheck("λ = 0.1의 남은 상관", [round(float(v), 6) for v in kkt4[1]], [0.1, 0.06])\ncheck("λ = 0.01의 남은 상관", [round(float(v), 6) for v in kkt4[3]], [0.01, -0.01])\n',
        "explain": "둘째 계수는 3/190 ≤ λ < 0.7의 넓은 구간에서 정확히 0이고, λ가 0.0158 밑으로 내려가야 음수로 들어옵니다. λ = 0.1에서 남은 상관 (0.1, 0.06)은 '들어온 b₁은 정확히 λ, 0인 b₂는 λ 이하'라는 조건을 그대로 보여 줍니다. 분모를 1 − r로 쓰면 λ_in = 0.3이 되어 λ = 0.02에서 b₂가 이미 들어온 것으로 잘못 계산됩니다. 부등식 −λ ≤ −0.03 + 0.9λ를 정리하면 λ에 붙는 계수가 1 + 0.9입니다.",
        "hints": [
            "−λ ≤ r·λ − (r·c₁ − c₂)를 정리하면 (1 + r)λ ≥ r·c₁ − c₂입니다. 둘째 구간에서 b₁ = c₁ − λ.",
            "빈칸은 차례로 `1 + r4`, `lam`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 라쏘 경로: λ를 줄여 가며 변수가 깨어난다
실제로는 λ 하나가 아니라 큰 λ에서 작은 λ까지 격자 위에서 차례로 풉니다.
- **λ_max = max|cⱼ|**: 이 이상이면 모든 계수가 0입니다(b = 0에서 남은 상관이 c이므로). **절댓값**의 최대라는 점에 주의하세요. 음의 상관이 가장 강한 변수가 가장 먼저 들어올 수도 있습니다.
- 격자: λ_max에서 그 1/100까지 로그 간격(비율이 일정한 간격).
- **warm start**: 이웃한 λ의 해는 서로 가까우므로 직전 해에서 출발하면 바퀴 수가 줄어듭니다.

λ가 작아질수록 0이 아닌 계수가 하나둘 늘어납니다. 어떤 변수가 먼저 깨어나는지가 '그 변수가 얼마나 강하게, 다른 변수와 겹치지 않게 y를 설명하는지'를 보여 줍니다.""",
        "title": "기말 점수의 라쏘 경로",
        "level": "중",
        "prompt": DATA_DESC + "\n- 열을 평균 0, 평균제곱 1로 표준화한 `R5`, `c5`가 준비되어 있다.\n- `lam_max5`를 구하시오. (빈칸 1개)\n- 20단계 격자에서 직전 해로 출발하는 좌표하강으로 경로 `path5`를 만들고, 단계마다 0이 아닌 계수 수 `nonzero5`를 세시오. (빈칸 2개)",
        **_mk(P5),
        "wrong": _wrong(P5, "lam_max5 = np.abs(c5).max()", "lam_max5 = c5.max()"),
        "check": 'check("λ_max", round(float(lam_max5), 4), 11.4236)\ncheck("λ_max에서 0이 아닌 계수 수", int(nonzero5[0]), 0)\ncheck("단계마다 0이 아닌 계수 수", [int(v) for v in nonzero5], [0, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 4, 4, 4, 5, 6, 6, 6, 6, 6])\ncheck("마지막 단계 계수 (study, phone)", [round(float(v), 3) for v in path5[-1][:2]], [5.605, -8.209])\n',
        "explain": "λ_max = 11.42는 휴대폰 시간(음의 상관)이 정합니다. 바로 다음 단계에서 공부 시간과 휴대폰 시간이 들어오고, 출석률은 공부 시간과 상관이 0.84로 높아 한참 뒤(10단계)에야 들어옵니다. 닮은 변수 중 먼저 들어온 쪽이 몫을 가져가기 때문입니다. `c5.max()`를 쓰면 가장 큰 양의 상관(10.62)을 λ_max로 잡아, 첫 단계에서 이미 휴대폰 시간이 0이 아닙니다. '모두 0에서 출발한다'는 경로의 전제가 깨집니다.",
        "hints": [
            "λ_max는 c의 절댓값의 최댓값, warm start는 직전 해 `b5`에서 출발, 0이 아닌지는 `!=`로 셉니다.",
            "빈칸은 차례로 `abs`, `b5`, `!=`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 라쏘를 처음부터 끝까지
지금까지의 조각을 한 함수로 묶습니다.

1. 열을 표준화: 평균을 빼고 **n으로 나눈 표준편차**(`X.std(axis=0)`)로 나눠 평균제곱 1.
2. y의 평균을 뺍니다(절편은 벌점에서 빠집니다).
3. R = XₛᵀXₛ/N, c = Xₛᵀyc/N. **둘 다 N으로 나눕니다.**
4. 좌표하강으로 b를 구합니다.
5. 원래 단위의 기울기 = b / (표준편차), 절편 = ȳ − x̄ᵀ(기울기).

규약을 지키는 것이 왜 중요할까요? λ = 1.0이라는 숫자는 '평균제곱 오차 ½ 단위당 계수 절댓값 1'이라는 뜻입니다. c만 N으로 나누지 않으면 같은 λ가 사실상 N배 약해져 거의 최소제곱이 됩니다. 다른 소프트웨어의 λ와 비교할 때도 이 규약이 같은지 먼저 확인합니다.""",
        "title": "lasso_fit 함수",
        "level": "상",
        "prompt": DATA_DESC + "\n- 함수 `lasso_fit(X, y, lam, sweeps=300)`을 위 1~5의 순서로 작성하고 `(절편, 원래 단위 기울기 배열)`을 돌려주시오. 앞에 정의된 `soft`를 써도 된다.\n- λ = 1.0의 결과를 `icpt6, slope6`에 저장하고, 기울기가 0이 아닌 변수 이름의 리스트 `kept6`(원래 열 순서)을 만드시오.",
        "stub": CSV.format(k=6) + "\n\n" + SOFT + "\n# 직접 작성\n",
        "solution": P6_SOL,
        "wrong": P6_SOL.replace("c = Xs.T @ yc / N", "c = Xs.T @ yc"),
        "check": 'check("남은 변수", kept6, ["study_h", "phone_h", "attend_pct"])\ncheck("절편", round(float(icpt6), 2), 53.88)\ncheck("기울기 (study, phone, attend)", [round(float(v), 3) for v in slope6[:3]], [2.412, -5.666, 0.025])\n',
        "explain": "λ = 1.0에서는 공부 시간, 휴대폰 시간, 출석률 세 변수만 남고 수면·통학·동아리 시간은 정확히 0입니다(이 가상 자료의 참모형에는 수면도 들어 있지만 효과가 작아 이 λ에서는 빠집니다). c를 N으로 나누지 않으면 c가 60배가 되어 λ = 1.0이 문턱 노릇을 거의 못 하고 여섯 변수가 모두 남으며 계수도 60배 가까이 커집니다. 규약 하나가 '변수 선택' 결과를 통째로 바꿉니다.",
        "hints": [
            "`Xs = (X - mean) / sd`, `R = Xs.T @ Xs / N`, `c = Xs.T @ yc / N`, 갱신은 `b[j] = soft(c[j] - R[j] @ b + R[j, j] * b[j], lam) / R[j, j]`를 300바퀴.",
            "`slope = b / sd`, `icpt = y.mean() - mean @ slope`. 그리고 `icpt6, slope6 = lasso_fit(X6, y6, 1.0)`, `kept6 = [name for name, s in zip(cols6, slope6) if s != 0]`",
        ],
    },
]
