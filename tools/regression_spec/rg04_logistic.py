"""회귀 트랙 4: 로지스틱 회귀 (창작 문제, 가상 자료 + 짝이 되는 daylang 이론 글의 장난감 숫자)"""
import re

import numpy as np
import pandas as pd

SLUG = "rg04_logistic"
TITLE = "4. 로지스틱 회귀"
PACKAGES = ["numpy", "pandas"]
PAPER = {
    "slug": "logistic-regression-odds-and-metrics",
    "title": "로지스틱 회귀: 0과 1 사이에 머무는 직선, 그리고 오즈·가능도·뉴턴법",
    "date": "2026-11-23",
}
INTRO = """\
**목표:** 결과가 0 또는 1인 자료(이탈했나, 합격했나)에 쓰는 로지스틱 회귀를 numpy로 직접 맞춥니다. 확률 → 오즈 → 로그오즈의 변환과 그 역함수인 시그모이드, 계수에 지수를 씌운 오즈비, 로그가능도와 그 기울기·헤세 행렬, 몇 번 만에 수렴하는 뉴턴법을 차례로 계산합니다. 마지막으로 확률을 임계값으로 잘라 혼동행렬을 만들고 정확도·정밀도·재현율을 구합니다.
**유형:** 회귀 트랙 · **도구:** numpy, pandas
**진행 방식:**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 직접 작성` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다.

> 6명 이탈 자료, 8명의 점수와 실제 결과, 1,000명 불균형 예의 숫자는 짝이 되는 daylang 이론 글에 나온 가상 숫자이고, `app_churn.csv`는 이 수업을 위해 직접 만든 **가상 자료**입니다. scikit-learn 없이 행렬 계산만으로 모형을 맞춥니다.

**예상 시간:** 55분"""


def _mk(t):
    return {"solution": re.sub(r"«(.*?)»", r"\1", t), "stub": re.sub(r"«(.*?)»", "____", t)}


def _wrong(t, a, b):
    """정답 코드에서 한 곳을 바꾼 그럴듯한 오답."""
    s = re.sub(r"«(.*?)»", r"\1", t)
    assert a in s, a
    return s.replace(a, b, 1)


def generate(outdir):
    rng = np.random.default_rng(1838)
    n = 200
    hours = np.round(rng.uniform(0.5, 15, n), 1)
    tenure = rng.integers(1, 37, n)
    eta = 1.6 - 0.32 * hours - 0.05 * tenure
    churn = (rng.uniform(0, 1, n) < 1 / (1 + np.exp(-eta))).astype(int)
    pd.DataFrame(
        {"user": np.arange(1, n + 1), "weekly_hours": hours, "tenure_months": tenure, "churn": churn}
    ).to_csv(outdir / "app_churn.csv", index=False, encoding="utf-8")


DATA_DESC = "제공된 데이터(app_churn.csv)는 어느 학습 앱 사용자 200명의 기록(가상)이다. `weekly_hours`(주당 사용 시간), `tenure_months`(가입 기간, 개월), `churn`(다음 달에 떠났으면 1, 남았으면 0) 열이 있다."
TOY = (
    "import numpy as np\n\n"
    "x{k} = np.array([1, 2, 3, 4, 5, 6], dtype=float)   # 주당 사용 시간\n"
    "y{k} = np.array([1, 1, 0, 1, 0, 0], dtype=float)   # 1 = 이탈\n"
    "X{k} = np.c_[np.ones(6), x{k}]                     # 첫 열은 절편용 1\n"
)

P1 = (
    "import numpy as np\n\n\n"
    "def sigmoid1(z):\n"
    "    return 1 / (1 + np.«exp(-z)»)\n\n\n"
    "p1 = 0.75\n"
    "odds1 = p1 / («1 - p1»)\n"
    "logit1 = np.«log»(odds1)            # 로그오즈\n"
    "back1 = sigmoid1(logit1)           # 로그오즈를 다시 확률로\n"
    "vals1 = [round(float(sigmoid1(z)), 4) for z in (-2, 0, 2)]\n"
)
P2 = (
    "import numpy as np\n\n"
    "sig2 = lambda z: 1 / (1 + np.exp(-z))\n"
    "b0, b1 = 4.2491, -1.2140            # 6명 자료에 맞춘 계수 (절편, 사용 시간)\n\n"
    "or2 = np.«exp»(b1)                   # 사용 시간 1시간당 오즈비\n"
    "p_at2 = sig2(b0 + b1 * 2)            # 주 2시간 사용자의 이탈 확률\n"
    "odds_at2 = p_at2 / (1 - p_at2)\n"
    "odds_at3 = «odds_at2 * or2»           # 한 시간 늘면 오즈가 오즈비만큼 곱해진다\n"
    "p_at3 = odds_at3 / («1 + odds_at3»)   # 오즈를 확률로\n"
)
P3 = TOY.format(k=3) + (
    "sig3 = lambda z: 1 / (1 + np.exp(-z))\n\n"
    "beta3 = np.zeros(2)                  # 출발점: 모든 계수 0\n"
    "p3 = sig3(X3 @ beta3)\n"
    "loglik3 = float(np.sum(y3 * np.log(p3) + («1 - y3») * np.log(1 - p3)))\n"
    "grad3 = X3.T @ («y3 - p3»)            # 로그가능도의 기울기\n"
    "w3 = p3 * (1 - p3)\n"
    "info3 = X3.T @ (X3 * «w3»[:, None])    # XᵀWX (헤세 행렬에 −를 붙인 것)\n"
)
P4 = TOY.format(k=4) + (
    "sig4 = lambda z: 1 / (1 + np.exp(-z))\n\n"
    "beta4 = np.zeros(2)\n"
    "path4 = []\n"
    "for it in range(8):\n"
    "    p = sig4(X4 @ beta4)\n"
    "    w = p * (1 - p)\n"
    "    grad = X4.T @ (y4 - p)\n"
    "    H = «X4.T @ (X4 * w[:, None])»\n"
    "    beta4 = beta4 + np.linalg.«solve»(H, grad)     # 뉴턴 한 걸음\n"
    "    path4.append([round(float(v), 4) for v in beta4])\n\n"
    "p4 = sig4(X4 @ beta4)\n"
    "loglik4 = float(np.sum(y4 * np.log(p4) + (1 - y4) * np.log(1 - p4)))\n"
    "or4 = float(np.exp(beta4[«1»]))\n"
)
P5 = (
    "import numpy as np\n\n"
    "s5 = np.array([0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2])   # 모형이 낸 이탈 확률\n"
    "t5 = np.array([1, 1, 0, 1, 0, 1, 0, 0])                   # 실제 이탈\n\n\n"
    "def confusion5(score, truth, tau):\n"
    "    pred = score «>=» tau                                 # 확률이 tau 이상이면 '이탈' 판정\n"
    "    TP = int(np.sum(pred & (truth == 1)))\n"
    "    FP = int(np.sum(pred & (truth == 0)))\n"
    "    FN = int(np.sum(~pred & (truth == 1)))\n"
    "    TN = int(np.sum(~pred & (truth == 0)))\n"
    "    return TP, FP, FN, TN\n\n\n"
    "def metrics5(TP, FP, FN, TN):\n"
    "    acc = (TP + TN) / (TP + FP + FN + TN)\n"
    "    precision = TP / («TP + FP»)                           # '이탈'이라 한 것 중 진짜\n"
    "    recall = TP / («TP + FN»)                              # 진짜 이탈 중 잡아낸 것\n"
    "    return round(acc, 4), round(precision, 4), round(recall, 4)\n\n\n"
    "cm_half5 = confusion5(s5, t5, 0.5)\n"
    "m_half5 = metrics5(*cm_half5)\n"
    "table5 = [metrics5(*confusion5(s5, t5, tau)) for tau in (0.75, 0.55, 0.35)]\n"
    "rare5 = metrics5(12, 49, 8, 931)                       # 1,000명 중 이탈 20명인 자료\n"
)
P6_SOL = (
    "import numpy as np\nimport pandas as pd\n\n"
    'churn6 = pd.read_csv("data/app_churn.csv")\n'
    'y6 = churn6["churn"].to_numpy(dtype=float)\n'
    'X6 = np.c_[np.ones(len(y6)), churn6["weekly_hours"], churn6["tenure_months"]]\n\n'
    "beta6 = np.zeros(3)\n"
    "for _ in range(25):\n"
    "    p = 1 / (1 + np.exp(-(X6 @ beta6)))\n"
    "    H = X6.T @ (X6 * (p * (1 - p))[:, None])\n"
    "    beta6 = beta6 + np.linalg.solve(H, X6.T @ (y6 - p))\n\n"
    "p6 = 1 / (1 + np.exp(-(X6 @ beta6)))\n"
    "or6 = np.exp(beta6[1:])\n"
    "pred6 = p6 >= 0.5\n"
    "TP = int(np.sum(pred6 & (y6 == 1)))\n"
    "FP = int(np.sum(pred6 & (y6 == 0)))\n"
    "FN = int(np.sum(~pred6 & (y6 == 1)))\n"
    "TN = int(np.sum(~pred6 & (y6 == 0)))\n"
    "cm6 = (TP, FP, FN, TN)\n"
    "precision6 = TP / (TP + FP)\n"
    "recall6 = TP / (TP + FN)\n"
)

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 확률 → 오즈 → 로그오즈, 그리고 시그모이드
확률 p는 0과 1 사이에 갇혀 있어서 직선 `b₀ + b₁·x`(어떤 실수든 나옴)로 바로 맞출 수 없습니다. 그래서 두 번 바꿉니다.

- **오즈** `p / (1 − p)`: '일어날 쪽 대 안 일어날 쪽'. p = 0.75면 0.75/0.25 = 3, 곧 3 대 1. 0부터 무한대까지.
- **로그오즈**(로짓) `ln(p / (1 − p))`: 오즈에 자연로그. 이제 −∞부터 +∞까지 모든 실수가 됩니다. p = 0.5면 오즈 1, 로그오즈 0.

로지스틱 회귀는 **로그오즈를 직선으로** 둡니다. 거꾸로 직선 값 z에서 확률로 돌아가는 함수가 **시그모이드**입니다.

`σ(z) = 1 / (1 + e^(−z))`

σ(0) = 0.5이고, z가 크면 1에, 작으면 0에 가까워집니다. 또 σ(−z) = 1 − σ(z)로 0.5를 중심으로 대칭입니다.""",
        "title": "오즈, 로그오즈, 시그모이드",
        "level": "하",
        "prompt": "- 시그모이드 함수 `sigmoid1(z)`를 완성하시오. (빈칸 1개)\n- 확률 `p1 = 0.75`의 오즈 `odds1`과 로그오즈 `logit1`을 구하시오. (빈칸 2개)\n- 로그오즈를 다시 확률로 바꾼 `back1`과 z = −2, 0, 2에서의 시그모이드 값 `vals1`은 작성되어 있다.",
        **_mk(P1),
        "wrong": _wrong(P1, "np.exp(-z)", "np.exp(z)"),
        "check": 'check("오즈", round(float(odds1), 4), 3.0)\ncheck("로그오즈", round(float(logit1), 4), 1.0986)\ncheck("다시 확률로", round(float(back1), 4), 0.75)\ncheck("σ(−2), σ(0), σ(2)", vals1, [0.1192, 0.5, 0.8808])\ncheck("대칭 σ(−z) = 1 − σ(z)", round(float(sigmoid1(-1.3) + sigmoid1(1.3)), 8), 1.0)\n',
        "explain": "0.75는 오즈 3, 로그오즈 ln 3 ≈ 1.0986이고, 시그모이드에 넣으면 0.75로 정확히 돌아옵니다. 지수의 부호를 빼먹으면 σ(z)가 아니라 σ(−z) = 1 − σ(z)를 계산하게 되어 0.75가 0.25로 뒤집힙니다. 곡선 모양은 똑같이 S자라 그림으로는 못 알아채니, σ(2)가 0.5보다 큰지 같은 값 하나로 점검하세요.",
        "hints": [
            "시그모이드의 분모는 1 + e의 (−z)제곱입니다. 오즈는 p를 (안 일어날 확률)로 나누고, 로그오즈는 오즈에 자연로그를 씌웁니다.",
            "빈칸은 차례로 `exp(-z)`, `1 - p1`, `log`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 계수 읽기: exp(b)는 오즈비
모형이 `ln(오즈) = b₀ + b₁·x`이면, x가 1 늘 때 로그오즈가 b₁만큼 **더해지고**, 오즈는 e^(b₁)배로 **곱해집니다.**

`오즈(x + 1) / 오즈(x) = e^(b₁)` → 이 비를 **오즈비**(odds ratio)라고 부릅니다.

주의: 곱해지는 것은 **오즈**이지 확률이 아닙니다. 확률의 변화는 출발점에 따라 다릅니다. 순서는 늘 '확률 → 오즈 → 오즈비를 곱함 → 다시 확률(o / (1 + o))'입니다.

이론 글의 6명 자료(주당 사용 시간과 이탈)에 맞춘 계수는 b₀ = 4.2491, b₁ = −1.2140입니다. b₁이 음수라 오즈비는 1보다 작고, 많이 쓸수록 이탈 오즈가 줄어듭니다.""",
        "title": "한 시간 더 쓰면 이탈 확률은?",
        "level": "하",
        "prompt": "- 계수 `b0`, `b1`과 시그모이드 `sig2`가 있다.\n- 사용 시간 1시간당 오즈비 `or2`를 구하시오. (빈칸 1개)\n- 주 2시간 사용자의 오즈 `odds_at2`에 오즈비를 곱해 주 3시간의 오즈 `odds_at3`를 구하고(빈칸 1개), 확률 `p_at3`로 바꾸시오. (빈칸 1개)",
        **_mk(P2),
        "wrong": _wrong(P2, "odds_at3 = odds_at2 * or2", "odds_at3 = p_at2 * or2"),
        "check": 'check("오즈비", round(float(or2), 4), 0.297)\ncheck("주 2시간의 이탈 확률", round(float(p_at2), 4), 0.8607)\ncheck("주 3시간의 이탈 확률", round(float(p_at3), 4), 0.6473)\ncheck("직접 넣은 값과 같다", round(float(p_at3), 6), round(float(sig2(b0 + b1 * 3)), 6))\n',
        "explain": "오즈비 0.297은 '한 시간 더 쓰면 이탈 오즈가 약 30%로 줄어든다'는 뜻이고, 확률로는 0.861에서 0.647로 내려갑니다. 확률에 오즈비를 바로 곱하면 0.256이 나오는데, 확률이 0.86에서 0.26으로 떨어지는 것으로 읽혀 효과를 크게 부풀립니다. 오즈비는 오즈에만 곱하고, 확률은 마지막에 o / (1 + o)로 되돌리세요.",
        "hints": [
            "오즈비는 계수에 지수를 씌운 값입니다. 곱하는 대상은 확률이 아니라 오즈이고, 오즈 o의 확률은 o / (1 + o)입니다.",
            "빈칸은 차례로 `exp`, `odds_at2 * or2`, `1 + odds_at3`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 로그가능도와 그 기울기
계수 b가 주어지면 사람 i의 이탈 확률은 `pᵢ = σ(xᵢ·b)`입니다. 실제로 일어난 일(yᵢ = 1이면 이탈, 0이면 유지)의 확률은 yᵢ = 1이면 pᵢ, 0이면 1 − pᵢ이고, 한 식으로 `pᵢ^yᵢ · (1 − pᵢ)^(1 − yᵢ)`입니다. 모두 곱한 것이 **가능도**, 로그를 씌워 더한 것이 **로그가능도**입니다.

`ℓ(b) = Σ [ yᵢ·ln pᵢ + (1 − yᵢ)·ln(1 − pᵢ) ]`

ℓ을 가장 크게 하는 b를 찾습니다. 미분하면 아주 깔끔한 꼴이 나옵니다.

- 기울기: `Xᵀ(y − p)` (실제 − 예측 확률을 각 열과 내적)
- 헤세 행렬: `−XᵀWX`, W는 대각성분이 pᵢ(1 − pᵢ)인 대각행렬

작은 예: b = 0이면 모든 p가 0.5라 ℓ = 6 · ln 0.5 = −4.1589입니다.""",
        "title": "출발점 b = 0에서의 ℓ, 기울기, 정보행렬",
        "level": "중",
        "prompt": "- 6명의 설계행렬 `X3`(절편 열 포함), 이탈 여부 `y3`가 있고, b = 0에서의 확률 `p3`가 계산되어 있다.\n- 로그가능도 `loglik3`를 완성하시오. (빈칸 1개)\n- 기울기 `grad3 = Xᵀ(y − p)`를 구하시오. (빈칸 1개)\n- 가중치 `w3`로 XᵀWX를 `info3`에 구하시오. (빈칸 1개)",
        **_mk(P3),
        "wrong": _wrong(P3, "X3.T @ (y3 - p3)", "X3.T @ (p3 - y3)"),
        "check": 'check("로그가능도 = 6·ln 0.5", round(loglik3, 4), -4.1589)\ncheck("기울기", [round(float(v), 4) for v in grad3], [0.0, -3.5])\ncheck("XᵀWX", [[round(float(v), 4) for v in row] for row in info3], [[1.5, 5.25], [5.25, 22.75]])\n',
        "explain": "b = 0에서 기울기는 (0, −3.5)입니다. 절편 성분 0은 '실제 이탈 3명 = 예측 확률의 합 3'이라는 뜻이고, 사용 시간 성분이 음수라 b₁을 음수 쪽으로 옮기면 ℓ이 커집니다. y − p를 p − y로 뒤집으면 손실(−ℓ)의 기울기가 되어, 그 방향으로 가면 가능도가 오히려 줄어듭니다. 최대화인지 최소화인지에 따라 부호가 바뀐다는 점을 늘 확인하세요.",
        "hints": [
            "로그가능도의 둘째 항은 (1 − y)·ln(1 − p)입니다. 기울기는 X의 전치와 (실제 − 예측)의 곱이고, XᵀWX는 각 행에 가중치 w를 곱한 뒤 Xᵀ를 곱합니다.",
            "빈칸은 차례로 `1 - y3`, `y3 - p3`, `w3`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 뉴턴법: 이차함수로 근사해서 꼭짓점으로 뛰기
ℓ(b)을 지금 위치에서 이차함수로 근사하면 그 꼭짓점은 한 번에 구해집니다. 그 꼭짓점으로 옮기는 것이 **뉴턴 한 걸음**입니다.

`b_new = b + (XᵀWX)⁻¹ · Xᵀ(y − p)`

코드에서는 역행렬을 만들지 않고 `np.linalg.solve(XᵀWX, 기울기)`로 걸음을 구합니다. W가 b에 따라 바뀌므로 매 걸음마다 p, W를 다시 계산합니다. 로지스틱 회귀의 ℓ은 위로 볼록(꼭대기가 하나)이라 몇 걸음이면 수렴합니다.

수렴한 뒤에는 절편 열 덕분에 `Σ(yᵢ − pᵢ) = 0`, 곧 **예측 확률의 합 = 실제 1의 개수**가 됩니다(선형회귀에서 잔차 합이 0이던 것과 같은 성질).""",
        "title": "뉴턴법 여덟 걸음",
        "level": "중",
        "prompt": "- 6명의 `X4`, `y4`가 있다. b = 0에서 출발해 뉴턴법을 8번 반복한다.\n- 반복문 안에서 XᵀWX `H`를 구하고(빈칸 1개), 뉴턴 걸음을 `np.linalg`로 푸시오. (빈칸 1개)\n- 수렴한 계수로 사용 시간의 오즈비 `or4`를 구하시오. (빈칸 1개)",
        **_mk(P4),
        "wrong": _wrong(P4, "H = X4.T @ (X4 * w[:, None])", "H = X4.T @ X4"),
        "check": 'check("첫 걸음", path4[0], [2.8, -0.8])\ncheck("수렴한 계수", [round(float(v), 4) for v in beta4], [4.2491, -1.214])\ncheck("최대 로그가능도", round(loglik4, 4), -2.478)\ncheck("예측 확률의 합 = 이탈 수", round(float(p4.sum()), 6), 3.0)\ncheck("오즈비", round(or4, 4), 0.297)\n',
        "explain": "첫 걸음에 (2.8, −0.8)로 뛰고 다섯 걸음 만에 (4.2491, −1.2140)에 닿아 더 움직이지 않습니다. 가중치 W를 빼고 선형회귀처럼 XᵀX를 쓰면 걸음이 4배 넘게 작아져(pᵢ(1 − pᵢ) ≤ 0.25), 8번 뒤에도 (2.79, −0.80) 근처에 머뭅니다. 오류 없이 '수렴한 것처럼' 보이니 기울기가 0에 가까운지, 예측 확률의 합이 이탈 수와 같은지로 확인하세요.",
        "hints": [
            "H는 앞 문제의 XᵀWX와 같은 식(가중치 `w` 사용)이고, A·d = g를 푸는 함수를 씁니다. 사용 시간의 계수는 `beta4`의 두 번째 원소입니다.",
            "빈칸은 차례로 `X4.T @ (X4 * w[:, None])`, `solve`, `1`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 확률을 자르면 표가 생긴다: 혼동행렬
모형은 확률을 내놓습니다. '이탈한다/안 한다'로 답하려면 **임계값** τ를 정해 `확률 ≥ τ`면 이탈로 판정합니다. 실제와 판정을 교차한 2×2 표가 혼동행렬입니다.

| | 판정 이탈 | 판정 유지 |
|---|---|---|
| 실제 이탈 | TP | FN |
| 실제 유지 | FP | TN |

- 정확도 `(TP + TN) / 전체`
- **정밀도** `TP / (TP + FP)`: '이탈'이라고 한 것 중 진짜 이탈
- **재현율** `TP / (TP + FN)`: 진짜 이탈 중 잡아낸 것

분모가 다릅니다. 정밀도는 **판정** 쪽 열, 재현율은 **실제** 쪽 행으로 나눕니다. 또 확률이 τ와 정확히 같은 사람을 어느 쪽에 넣는지(≥ 인지 > 인지)도 정해 두어야 합니다. 이탈이 드문 자료에서는 정확도가 높아도 정밀도가 아주 낮을 수 있습니다.""",
        "title": "임계값 0.5의 혼동행렬과 세 지표",
        "level": "중",
        "prompt": "- 8명의 이탈 확률 `s5`와 실제 이탈 `t5`가 있다.\n- `confusion5`에서 확률이 `tau` **이상**이면 이탈로 판정하도록 완성하시오. (빈칸 1개)\n- `metrics5`에서 정밀도와 재현율을 완성하시오. (빈칸 2개)\n- 임계값 0.5의 결과, 임계값 0.75·0.55·0.35의 표, 1,000명 불균형 예의 지표는 작성되어 있다.",
        **_mk(P5),
        "wrong": _wrong(P5, "score >= tau", "score > tau"),
        "check": 'check("τ = 0.5의 (TP, FP, FN, TN)", cm_half5, (3, 2, 1, 2))\ncheck("τ = 0.5의 (정확도, 정밀도, 재현율)", m_half5, (0.625, 0.6, 0.75))\ncheck("τ = 0.75, 0.55, 0.35", table5, [(0.75, 1.0, 0.5), (0.75, 0.75, 0.75), (0.75, 0.6667, 1.0)])\ncheck("이탈 2% 자료 (정확도, 정밀도, 재현율)", rare5, (0.943, 0.1967, 0.6))\n',
        "explain": "τ = 0.5에서는 확률이 정확히 0.5인 e(실제 유지)가 이탈로 판정되어 FP가 2, 정밀도 0.6입니다. `>`로 쓰면 e가 빠져 정밀도가 0.75로 올라가므로, 경계를 어디에 넣는지가 숫자를 바꿉니다. 세 임계값의 정확도는 모두 0.75인데 정밀도와 재현율은 반대로 움직이고, 이탈 2% 자료는 정확도 94%에도 '이탈'이라 한 것 중 20%만 진짜입니다.",
        "hints": [
            "'이상'은 같은 값을 포함하는 비교입니다. 정밀도의 분모는 '이탈'이라고 판정한 사람 수(TP + FP), 재현율의 분모는 실제 이탈자 수(TP + FN)입니다.",
            "빈칸은 차례로 `>=`, `TP + FP`, `TP + FN`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 처음부터 끝까지: 맞추고, 읽고, 자르기
지금까지의 조각을 한 번에 엮습니다.

1. 설계행렬: 절편 열 + 설명변수들.
2. 뉴턴법: b = 0에서 출발해 `b ← b + solve(XᵀWX, Xᵀ(y − p))`를 충분히(예: 25번) 반복.
3. 계수 읽기: 설명변수마다 오즈비 e^(bⱼ). 다른 변수를 고정했을 때 그 변수가 1 늘면 오즈가 몇 배가 되는지입니다.
4. 판정: 확률 ≥ 0.5면 이탈. 혼동행렬과 정밀도·재현율.

설명변수가 둘이어도 코드는 한 글자도 바뀌지 않습니다. 행렬로 쓴 덕분입니다.""",
        "title": "앱 사용자 200명의 이탈 모형",
        "level": "상",
        "prompt": DATA_DESC + "\n- `churn`을 `weekly_hours`, `tenure_months`(이 순서)로 설명하는 로지스틱 회귀 계수(절편 포함 3개)를 뉴턴법(b = 0에서 시작, 25번 반복)으로 구해 `beta6`에 저장하시오.\n- 두 설명변수의 오즈비를 같은 순서로 `or6`에 저장하시오.\n- 확률이 0.5 이상이면 이탈로 판정해 혼동행렬 `cm6 = (TP, FP, FN, TN)`을 만들고, 정밀도 `precision6`, 재현율 `recall6`를 구하시오.",
        "stub": 'import numpy as np\nimport pandas as pd\n\nchurn6 = pd.read_csv("data/app_churn.csv")\n\n# 직접 작성\n',
        "solution": P6_SOL,
        "wrong": P6_SOL.replace("precision6 = TP / (TP + FP)\nrecall6 = TP / (TP + FN)", "precision6 = TP / (TP + FN)\nrecall6 = TP / (TP + FP)"),
        "check": 'check("계수", [round(float(v), 4) for v in beta6], [1.0945, -0.2268, -0.0675])\ncheck("오즈비", [round(float(v), 4) for v in or6], [0.7971, 0.9348])\ncheck("예측 확률의 합 = 이탈 수", round(float(p6.sum()), 4), float(churn6["churn"].sum()))\ncheck("혼동행렬 (TP, FP, FN, TN)", cm6, (8, 4, 31, 157))\ncheck("정밀도", round(float(precision6), 4), 0.6667)\ncheck("재현율", round(float(recall6), 4), 0.2051)\n',
        "explain": "다른 변수를 고정하면 주당 사용 시간 1시간마다 이탈 오즈가 약 0.80배, 가입 기간 1개월마다 약 0.93배가 됩니다. 이탈자가 39명(약 20%)뿐이라 0.5 이상으로 판정된 사람은 12명이고, 그중 8명이 진짜라 정밀도는 0.67이지만 이탈자 39명 중 8명만 잡아 재현율은 0.21입니다. 두 지표를 뒤바꾸면 '대부분 잡아낸다'는 정반대 보고가 되므로 분모가 판정 쪽(TP + FP)인지 실제 쪽(TP + FN)인지 꼭 확인하세요. 이탈을 놓치는 비용이 크다면 임계값을 0.5보다 낮추는 것을 검토합니다.",
        "hints": [
            "`X6 = np.c_[np.ones(len(y6)), churn6[\"weekly_hours\"], churn6[\"tenure_months\"]]`, 반복문 안에서 `p`, `H = X6.T @ (X6 * (p * (1 - p))[:, None])`, `beta6 = beta6 + np.linalg.solve(H, X6.T @ (y6 - p))`. 오즈비는 `np.exp(beta6[1:])`.",
            "판정 `pred6 = p6 >= 0.5`, `TP = int(np.sum(pred6 & (y6 == 1)))`처럼 네 칸을 세고 `precision6 = TP / (TP + FP)`, `recall6 = TP / (TP + FN)`",
        ],
    },
]
