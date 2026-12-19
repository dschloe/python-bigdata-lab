"""회귀 트랙 5: 포아송 회귀 (창작 문제, 가상 자료 + 짝이 되는 daylang 이론 글의 장난감 숫자)"""
import re

import numpy as np
import pandas as pd

SLUG = "rg05_poisson"
TITLE = "5. 포아송 회귀"
PACKAGES = ["numpy", "pandas"]
PAPER = {
    "slug": "poisson-regression-counts-and-rates",
    "title": "포아송 회귀: 세는 값을 위한 모형, 곱하는 효과와 노출(offset), 그리고 과대산포",
    "date": "2026-11-24",
}
INTRO = """\
**목표:** 건수(0, 1, 2, …)를 설명하는 포아송 회귀를 numpy로 직접 적합합니다. 평균의 로그를 직선으로 두는 로그 연결, 계수에 지수를 씌워 읽는 발생률비, 관찰 기간이 다를 때 쓰는 노출(offset), 뉴턴법과 IRLS(가중 최소제곱의 되풀이), 그리고 '평균 = 분산' 가정을 점검하는 피어슨 χ²/자유도를 차례로 계산합니다.
**유형:** 회귀 트랙 · **도구:** numpy, pandas
**진행 방식:**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 직접 작성` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다.

> 8개 점(알림 수와 구매 횟수)과 쿠폰북 8명은 짝이 되는 daylang 이론 글에 나온 가상 숫자이고, `app_crashes.csv`는 이 수업을 위해 직접 만든 **가상 자료**입니다. scikit-learn이나 statsmodels 없이 행렬 계산만으로 모형을 맞춥니다.

**예상 시간:** 50분"""


def _mk(t):
    return {"solution": re.sub(r"«(.*?)»", r"\1", t), "stub": re.sub(r"«(.*?)»", "____", t)}


def _wrong(t, a, b):
    """정답 코드에서 한 곳을 바꾼 그럴듯한 오답."""
    s = re.sub(r"«(.*?)»", r"\1", t)
    assert a in s, a
    return s.replace(a, b, 1)


def generate(outdir):
    rng = np.random.default_rng(2405)
    n = 150
    hours = rng.integers(20, 201, n)
    new_ui = rng.integers(0, 2, n)
    ram = rng.choice([4, 6, 8, 12], n)
    rate = np.exp(np.log(0.03) + 0.45 * new_ui - 0.09 * ram)
    frail = rng.gamma(1.5, 1 / 1.5, n)          # 기기마다 다른 숨은 체질 → 과대산포
    crashes = rng.poisson(hours * rate * frail)
    pd.DataFrame(
        {"device": np.arange(1, n + 1), "hours": hours, "new_ui": new_ui, "ram_gb": ram, "crashes": crashes}
    ).to_csv(outdir / "app_crashes.csv", index=False, encoding="utf-8")


DATA_DESC = "제공된 데이터(app_crashes.csv)는 어느 앱을 쓰는 기기 150대의 기록(가상)이다. `hours`(지켜본 사용 시간, 시간), `new_ui`(새 화면 버전이면 1), `ram_gb`(메모리, GB), `crashes`(그 동안 앱이 멈춘 횟수) 열이 있다."
TOY = (
    "import math\nimport numpy as np\n\n"
    "x{k} = np.arange(8, dtype=float)                         # 한 달 푸시 알림 수 0~7\n"
    "y{k} = np.array([2, 3, 3, 6, 7, 10, 16, 21], dtype=float) # 그 달 구매 횟수\n"
    "X{k} = np.c_[np.ones(8), x{k}]                             # 첫 열은 절편용 1\n"
)
CSV = (
    "import numpy as np\nimport pandas as pd\n\n"
    'app{k} = pd.read_csv("data/app_crashes.csv")\n'
    'y{k} = app{k}["crashes"].to_numpy(dtype=float)\n'
    'X{k} = np.c_[np.ones(len(app{k})), app{k}["new_ui"], app{k}["ram_gb"]]\n'
    'off{k} = np.log(app{k}["hours"].to_numpy(dtype=float))    # offset: ln(노출)\n'
)

P1 = (
    "import numpy as np\n\n"
    "b0, b1 = 0.63213, 0.34617               # 8개 점에 맞춘 포아송 회귀 계수 (절편, 알림 수)\n"
    "x1 = np.arange(8)\n"
    "mu1 = np.«exp»(b0 + b1 * x1)              # 알림 x통일 때 평균 구매 횟수\n"
    "ratio1 = mu1[1:] / mu1[:-1]             # 알림 한 통 늘 때 평균이 몇 배가 되나\n"
    "irr1 = np.exp(«b1»)                      # 발생률비\n"
    "pct1 = («irr1» - 1) * 100                # 퍼센트 증가\n"
)
P2 = TOY.format(k=2) + (
    "logfact2 = np.array([math.lgamma(v + 1) for v in y2])   # ln(y!)\n\n"
    "beta2 = np.array([math.log(y2.mean()), 0.0])   # 출발점: 평균만 아는 모형\n"
    "eta2 = X2 @ beta2\n"
    "mu2 = np.«exp»(eta2)\n"
    "loglik2 = np.sum(y2 * eta2 - mu2 - «logfact2»)\n"
    "score2 = X2.T @ («y2 - mu2»)                   # 로그가능도의 기울기\n"
)
P3 = TOY.format(k=3) + (
    "logfact3 = np.array([math.lgamma(v + 1) for v in y3])\n\n"
    "beta3 = np.array([math.log(y3.mean()), 0.0])\n"
    "lls3 = [float(np.sum(y3 * (X3 @ beta3) - np.exp(X3 @ beta3) - logfact3))]\n"
    "for it in range(6):\n"
    "    mu = np.exp(X3 @ beta3)\n"
    "    grad = X3.T @ (y3 - mu)\n"
    "    H = X3.T @ (X3 * mu[:, None])               # X^T W X, W = diag(mu)\n"
    "    beta3 = beta3 + np.linalg.«solve»(H, grad)\n"
    "    lls3.append(float(np.sum(y3 * (X3 @ beta3) - np.exp(X3 @ beta3) - logfact3)))\n\n"
    "mu3 = np.exp(X3 @ beta3)\n"
    "H3 = X3.T @ (X3 * mu3[:, None])\n"
    "se3 = np.sqrt(np.diag(np.linalg.«inv»(H3)))      # 표준오차\n"
    "ci3 = np.exp(beta3[1] + np.array([-1.96, 1.96]) * se3[«1»])   # 발생률비의 95% 구간\n"
)
P4 = (
    "import numpy as np\n\n"
    "g4 = np.array([0, 0, 0, 0, 1, 1, 1, 1], dtype=float)       # 0 = 일반 가입, 1 = 쿠폰북\n"
    "t4 = np.array([60, 90, 30, 80, 20, 30, 15, 25], dtype=float)   # 지켜본 일수\n"
    "y4 = np.array([3, 5, 1, 4, 2, 3, 1, 3], dtype=float)           # 구매 횟수\n"
    "X4 = np.c_[np.ones(8), g4]\n"
    "off4 = np.«log»(t4)\n\n"
    "beta4 = np.array([np.log(y4.sum() / t4.sum()), 0.0])\n"
    "for _ in range(10):\n"
    "    mu = np.exp(X4 @ beta4 + «off4»)\n"
    "    beta4 = beta4 + np.linalg.solve(X4.T @ (X4 * mu[:, None]), X4.T @ (y4 - mu))\n\n"
    "rate_a4 = np.exp(beta4[0])                  # A 집단의 하루 구매율\n"
    "irr4 = np.exp(beta4[«1»])                     # 쿠폰북 집단의 율 / A 집단의 율\n"
    "count_ratio4 = y4[g4 == 1].mean() / y4[g4 == 0].mean()   # 비교용: 건수 평균의 비\n"
)
P5 = CSV.format(k=5) + (
    "n5, p5 = X5.shape\n\n"
    "beta5 = np.array([np.log(y5.sum() / np.exp(off5).sum()), 0.0, 0.0])\n"
    "for _ in range(25):\n"
    "    mu = np.exp(X5 @ beta5 + off5)\n"
    "    beta5 = beta5 + np.linalg.solve(X5.T @ (X5 * mu[:, None]), X5.T @ (y5 - mu))\n\n"
    "mu5 = np.exp(X5 @ beta5 + off5)\n"
    "se5 = np.sqrt(np.diag(np.linalg.inv(X5.T @ (X5 * mu5[:, None]))))\n"
    "pearson5 = np.sum((y5 - mu5) ** 2 / «mu5»)\n"
    "phi5 = pearson5 / («n5 - p5»)\n"
    "se_quasi5 = se5 * np.«sqrt»(phi5)\n"
)
P6_SOL = CSV.format(k=6) + (
    "\n\ndef irls(X, y, off, n_iter=25):\n"
    "    beta = np.zeros(X.shape[1])\n"
    "    beta[0] = np.log(y.sum() / np.exp(off).sum())\n"
    "    for _ in range(n_iter):\n"
    "        eta = X @ beta\n"
    "        mu = np.exp(eta + off)\n"
    "        z = eta + (y - mu) / mu            # 작업 반응 (offset은 빼고)\n"
    "        sw = np.sqrt(mu)                   # 가중치 mu의 제곱근을 행에 곱한다\n"
    "        beta = np.linalg.lstsq(X * sw[:, None], z * sw, rcond=None)[0]\n"
    "    return beta\n\n\n"
    "beta6 = irls(X6, y6, off6)\n"
    "irr6 = np.exp(beta6[1:])\n"
)

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 로그 연결: 평균의 로그가 직선
구매 횟수, 멈춘 횟수, 클릭 수처럼 **세는 값**에 보통의 직선 y = b₀ + b₁x를 맞추면 두 가지가 곤란합니다. 예측이 음수로 내려갈 수 있고, 건수는 평균이 클수록 더 크게 흔들리는데 직선 회귀는 흔들림을 일정하다고 봅니다.

포아송 회귀는 '평균 μ 자체'가 아니라 **평균의 로그**를 직선으로 둡니다.

```
ln μ = b₀ + b₁·x      ⟺      μ = e^(b₀) · (e^(b₁))^x
```

오른쪽 꼴을 말로 읽으면: x가 1 늘 때마다 평균에 **e^(b₁)을 곱합니다.** 더하는 효과가 아니라 곱하는 효과이고, 이 배수 e^(b₁)을 **발생률비**(incidence rate ratio)라고 부릅니다.

작은 예: b₁ = 0.1이면 e^0.1 ≈ 1.105, 'x가 1 늘면 평균이 약 10.5% 늘어난다'입니다. b₁ ≈ e^(b₁) − 1은 b₁이 작을 때만 맞는 어림입니다.""",
        "title": "계수에 지수를 씌워 읽기",
        "level": "하",
        "prompt": "- 이론 글의 8개 점(알림 수 x = 0~7, 구매 횟수)에 맞춘 계수가 `b0 = 0.63213`, `b1 = 0.34617`이다.\n- 알림 x통일 때의 평균 `mu1`을 구하시오. (빈칸 1개)\n- 이웃한 평균의 비 `ratio1`은 작성되어 있다. 발생률비 `irr1`과 퍼센트 증가 `pct1`을 구하시오. (빈칸 2개)",
        **_mk(P1),
        "wrong": _wrong(P1, "irr1 = np.exp(b1)", "irr1 = 1 + b1"),
        "check": 'check("알림 0통일 때 평균", round(float(mu1[0]), 3), 1.882)\ncheck("알림 7통일 때 평균", round(float(mu1[7]), 2), 21.23)\ncheck("이웃한 평균의 비가 모두 같다", round(float(ratio1.max() - ratio1.min()), 10), 0.0)\ncheck("발생률비", round(float(irr1), 4), 1.4136)\ncheck("이웃한 평균의 비 = 발생률비", round(float(ratio1[0] - irr1), 10), 0.0)\ncheck("퍼센트 증가", round(float(pct1), 2), 41.36)\n',
        "explain": "알림이 한 통 늘 때마다 평균이 정확히 1.4136배가 됩니다. 이웃한 평균의 비가 x와 상관없이 모두 같다는 것이 '곱하는 효과'의 뜻입니다. `1 + b1`(1.3462)은 e^(b₁)을 일차까지만 펼친 어림이라 b₁이 0.35쯤 되면 벌써 5%p 넘게 틀립니다. 계수는 언제나 `np.exp`로 바꿔 읽으세요.",
        "hints": [
            "평균은 로그-평균의 지수입니다. 발생률비는 기울기 계수에 지수를 씌운 값이고, 퍼센트 증가는 (발생률비 − 1) × 100입니다.",
            "빈칸은 차례로 `exp`, `b1`, `irr1`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 로그가능도와 그 기울기
포아송 분포에서 평균이 μ일 때 y건이 나올 확률은 P(y) = e^(−μ)·μ^y / y! 입니다. 점 n개가 서로 독립이면 확률을 곱하고, 곱은 다루기 불편하니 로그를 취해 더합니다. η = Xβ(= ln μ)로 쓰면

```
ℓ(β) = Σᵢ [ yᵢ·ηᵢ − e^(ηᵢ) − ln yᵢ! ]
```

β로 미분한 기울기(점수)는 깔끔합니다.

```
∇ℓ = Xᵀ(y − μ)
```

말로 하면 '실제 − 예측'을 각 열과 내적한 것입니다. 첫 열이 모두 1이므로 첫 성분은 Σ(yᵢ − μᵢ), 곧 **예측 합이 실제 합보다 작으면 양수**(절편을 키우라는 신호)입니다. 최댓값에서는 기울기가 0이므로 '예측 평균의 합 = 실제 합'이 됩니다.

ln y!는 β와 상관없는 상수라 최적점의 위치는 바꾸지 않지만, **로그가능도의 값**을 보고하거나 비교할 때는 빼먹으면 숫자가 달라집니다. `math.lgamma(y + 1)`이 ln y!입니다.""",
        "title": "출발점의 로그가능도와 점수",
        "level": "하",
        "prompt": "- 8개 점 `x2`, `y2`와 설계행렬 `X2`가 있다. 출발점은 평균만 아는 모형 β = (ln ȳ, 0)이다.\n- 출발점의 평균 `mu2`와 로그가능도 `loglik2`를 구하시오(ln y! 포함). (빈칸 2개)\n- 점수 `score2` = Xᵀ(y − μ)를 구하시오. (빈칸 1개)",
        **_mk(P2),
        "wrong": _wrong(P2, "mu2 - logfact2)", "mu2)"),
        "check": 'check("출발점의 평균", round(float(mu2[0]), 4), 8.5)\ncheck("로그가능도", round(float(loglik2), 3), -33.013)\ncheck("점수", [round(float(v), 6) for v in score2], [0.0, 110.0])\n',
        "explain": "출발점에서 로그가능도는 −33.013이고 점수는 (0, 110)입니다. 첫 성분이 0인 것은 출발점의 평균 8.5가 이미 실제 평균과 같아서이고, 둘째 성분 110 > 0은 '알림이 많은 쪽 y가 크니 기울기를 키워라'는 뜻입니다. ln y!를 빼먹으면 값이 −13.6쯤으로 달라져 이론 글이나 소프트웨어가 보고하는 로그가능도와 맞지 않습니다. 계수 추정에는 영향이 없어서 놓치기 쉬운 실수입니다.",
        "hints": [
            "평균은 η의 지수, 로그가능도에는 ln y!(`logfact2`)를 빼는 항이 있고, 점수는 '실제 − 예측'을 Xᵀ에 곱합니다.",
            "빈칸은 차례로 `exp`, `logfact2`, `y2 - mu2`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 뉴턴법: 기울기와 곡률로 한 걸음씩
로그가능도를 한 번 더 미분한 헤세 행렬은 −XᵀWX이고 W = diag(μ)입니다. 뉴턴법은 지금 점에서 로그가능도를 이차함수로 어림하고 그 꼭짓점으로 갑니다.

```
β(새) = β + (XᵀWX)⁻¹ Xᵀ(y − μ)
```

코드로는 역행렬을 직접 곱하지 않고 `np.linalg.solve(H, grad)`로 연립방정식을 풉니다. 최댓값 근처에서는 함수가 거의 이차식이라 몇 걸음이면 수렴합니다.

수렴한 뒤 같은 행렬 H = XᵀŴX의 **역행렬**이 계수의 공분산행렬(근사)이고, 그 **대각 성분의 제곱근**이 표준오차입니다. 주의: '대각 성분의 역수'와 '역행렬의 대각 성분'은 다릅니다. 두 열이 서로 얽혀 있으면(여기서는 절편과 기울기) 역행렬을 먼저 구해야 합니다.

발생률비의 95% 구간은 로그 눈금에서 β₁ ± 1.96·SE를 만든 뒤 양 끝에 지수를 씌웁니다.""",
        "title": "뉴턴법으로 수렴시키기",
        "level": "중",
        "prompt": "- 8개 점에 대해 출발점 β = (ln ȳ, 0)에서 뉴턴 걸음을 6번 되풀이하고, 걸음마다 로그가능도를 `lls3`에 모은다. (빈칸 1개)\n- 수렴한 점에서 표준오차 `se3`를 구하시오. (빈칸 1개)\n- 발생률비의 95% 구간 `ci3`를 구하시오. (빈칸 1개)",
        **_mk(P3),
        "wrong": _wrong(P3, "np.sqrt(np.diag(np.linalg.inv(H3)))", "1 / np.sqrt(np.diag(H3))"),
        "check": 'check("계수", [round(float(v), 4) for v in beta3], [0.6321, 0.3462])\ncheck("로그가능도: 출발과 첫 세 걸음", [round(v, 4) for v in lls3[:4]], [-33.013, -17.3496, -15.1208, -15.0842])\ncheck("로그가능도는 줄지 않는다", all(b >= a - 1e-9 for a, b in zip(lls3, lls3[1:])), True)\ncheck("예측 합 = 실제 합", round(float(mu3.sum()), 6), 68.0)\ncheck("표준오차", [round(float(v), 4) for v in se3], [0.3449, 0.0631])\ncheck("발생률비 95% 구간", [round(float(v), 3) for v in ci3], [1.249, 1.6])\n',
        "explain": "네 걸음 만에 (0.6321, 0.3462)에 닿고 로그가능도는 −33.013 → −17.350 → −15.121 → −15.084로 오릅니다. 표준오차는 (XᵀŴX)⁻¹의 대각 성분에서 나와 (0.3449, 0.0631)입니다. `1 / np.sqrt(np.diag(H3))`는 절편 SE를 0.121로, 세 배 가까이 작게 만듭니다. 절편과 기울기가 강하게 얽혀 있는데 그 얽힘을 무시했기 때문입니다. 구간 [1.249, 1.600]이 1을 크게 벗어나 이 가상 자료에서는 알림 수와 구매 횟수의 연관이 뚜렷합니다.",
        "hints": [
            "뉴턴 걸음은 H·Δ = grad를 푸는 것, 표준오차는 H의 역행렬의 대각 성분의 제곱근, 구간에는 기울기 계수의 SE(인덱스 1)를 씁니다.",
            "빈칸은 차례로 `solve`, `inv`, `1`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 노출과 offset: 건수가 아니라 율을 비교한다
60일 지켜본 고객과 15일 지켜본 고객의 구매 횟수는 그대로 비교할 수 없습니다. 지켜본 양(기간, 인원, 노출 수)을 **노출 t**라 하고 평균이 노출에 비례한다고 놓으면 μ = t·λ, λ는 단위 노출당 **율**입니다. 로그를 취하면

```
ln μᵢ = ln tᵢ + xᵢᵀβ        (ln tᵢ 가 offset)
```

ln t는 자료에서 정해지고 계수가 1로 **고정**된 항이라 offset이라 부릅니다. 추정하지 않고 η에 얹기만 합니다. 이때 e^(β₁)은 건수의 비가 아니라 **율의 비**입니다.

집단 더미 하나뿐이면 답이 손으로 나옵니다: 각 집단의 율 추정치는 (그 집단의 총 건수) / (그 집단의 총 노출)입니다. 반복 계산이 이 값과 맞는지 확인하면 코드를 믿을 수 있습니다.""",
        "title": "쿠폰북 고객의 하루 구매율",
        "level": "중",
        "prompt": "- 이론 글의 쿠폰북 가상 자료: 신규 고객 8명의 집단 `g4`(1 = 쿠폰북), 지켜본 일수 `t4`, 구매 횟수 `y4`.\n- offset `off4` = ln(일수)를 만들고, 뉴턴 걸음의 평균에 offset을 얹으시오. (빈칸 2개)\n- 쿠폰북 집단의 율 비 `irr4`를 구하시오. (빈칸 1개)\n- 비교용 `count_ratio4`(건수 평균의 비)는 작성되어 있다.",
        **_mk(P4),
        "wrong": _wrong(P4, "np.exp(X4 @ beta4 + off4)", "np.exp(X4 @ beta4)"),
        "check": 'check("A 집단의 하루 구매율", round(float(rate_a4), 4), 0.05)\ncheck("율의 비(쿠폰북 / 일반)", round(float(irr4), 4), 2.0)\ncheck("닫힌 꼴과 같다: 총 건수 / 총 노출", round(float(rate_a4 * irr4), 4), round(9 / 90, 4))\ncheck("건수 평균의 비", round(float(count_ratio4), 3), 0.692)\n',
        "explain": "offset을 넣으면 A 집단은 하루 0.05건(13건 / 260일), 쿠폰북 집단은 0.10건(9건 / 90일)이라 율의 비가 정확히 2입니다. 건수 평균만 보면 2.25 / 3.25 = 0.692로 '쿠폰북 집단이 덜 샀다'처럼 보이는데, 쿠폰북 고객을 훨씬 짧게 지켜봤기 때문입니다. offset을 빼먹은 오답은 바로 이 0.692를 내고, 지켜본 기간의 차이를 집단 효과로 착각하게 만듭니다.",
        "hints": [
            "offset은 노출의 로그이고, 평균 μ = exp(Xβ + offset)입니다. 집단 효과는 둘째 계수입니다.",
            "빈칸은 차례로 `log`, `off4`, `1`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 과대산포 점검: 피어슨 χ² / 자유도
포아송 분포는 **분산 = 평균**을 가정합니다. 실제 자료에서는 같은 조건이라도 대상마다 숨은 차이가 있어 분산이 평균보다 큰 일이 흔합니다(과대산포).

점검 방법: 적합한 뒤 점마다 (y − μ̂)² / μ̂ 를 구합니다. 가정이 맞으면 이 값은 평균적으로 1입니다. 이것을 모두 더한 것이 피어슨 χ²이고, 자유도 n − p(p는 추정한 계수의 수)로 나눈 것이

```
φ̂ = Σᵢ (yᵢ − μ̂ᵢ)² / μ̂ᵢ  ÷  (n − p)
```

입니다. n이 아니라 n − p로 나누는 이유는 표본분산에서 n − 1로 나누는 것과 같습니다. 계수 p개를 자료에 맞추느라 잔차가 그만큼 작아졌기 때문입니다.

φ̂이 1보다 꽤 크면 포아송의 표준오차가 너무 작게 나옵니다. 가장 간단한 처방(quasi-포아송)은 계수는 그대로 두고 표준오차만 √φ̂ 배 하는 것입니다.""",
        "title": "앱 멈춤 횟수의 과대산포",
        "level": "중",
        "prompt": DATA_DESC + "\n- 사용 시간을 노출(offset)로 하고 `new_ui`, `ram_gb`를 설명변수로 한 포아송 회귀가 `beta5`에 적합되어 있다.\n- 피어슨 χ² `pearson5`, 과대산포 지수 `phi5`를 구하시오. (빈칸 2개)\n- quasi-포아송 표준오차 `se_quasi5`를 구하시오. (빈칸 1개)",
        **_mk(P5),
        "wrong": _wrong(P5, "pearson5 / (n5 - p5)", "pearson5 / n5"),
        "check": 'check("계수", [round(float(v), 4) for v in beta5], [-3.4196, 0.3396, -0.1061])\ncheck("새 화면의 율 비", round(float(np.exp(beta5[1])), 3), 1.404)\ncheck("피어슨 χ²", round(float(pearson5), 2), 354.62)\ncheck("과대산포 지수", round(float(phi5), 3), 2.412)\ncheck("quasi 표준오차(new_ui)", round(float(se_quasi5[1]), 4), 0.1727)\n',
        "explain": "φ̂ = 354.62 / 147 = 2.412로, 분산이 포아송이 가정한 것의 두 배를 넘습니다(이 가상 자료는 기기마다 숨은 차이를 일부러 넣어 만들었습니다). 그래서 new_ui의 표준오차를 0.111에서 0.173으로 넓혀야 정직합니다. n으로 나누면 2.364로 약간 작게 나오는데, 계수를 3개 맞춘 만큼 잔차가 줄었다는 것을 빠뜨린 값입니다. 계수가 많고 자료가 적을수록 이 차이는 커집니다.",
        "hints": [
            "피어슨 χ²의 분모는 적합된 평균, 자유도는 관측 수 − 계수 수, quasi 표준오차는 √φ̂을 곱합니다.",
            "빈칸은 차례로 `mu5`, `n5 - p5`, `sqrt`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 IRLS: 뉴턴 한 걸음 = 가중 최소제곱 한 번
뉴턴 걸음을 정리하면 놀랍게도 **가중 최소제곱**이 됩니다. 지금의 β에서

- 작업 반응: zᵢ = ηᵢ + (yᵢ − μᵢ)/μᵢ  (η = Xβ, offset은 넣지 않음)
- 가중치: wᵢ = μᵢ

를 만들고 Σ wᵢ (zᵢ − xᵢᵀb)²을 최소로 하는 b가 다음 β입니다. 이것을 되풀이해서 IRLS(iteratively reweighted least squares)라 부릅니다.

가중 최소제곱을 `np.linalg.lstsq`로 풀 때는 각 행에 **√wᵢ**를 곱합니다. 제곱합 안에서 (√wᵢ)² = wᵢ가 되기 때문입니다. wᵢ를 그대로 곱하면 실제로는 wᵢ²로 가중한 셈이 됩니다.

offset이 있으면 평균은 μ = exp(η + offset)이지만, 작업 반응 z는 Xβ 부분만으로 만듭니다(offset은 계수가 1로 고정되어 추정할 것이 없으므로).""",
        "title": "IRLS를 처음부터 짜기",
        "level": "상",
        "prompt": DATA_DESC + "\n- 함수 `irls(X, y, off, n_iter=25)`를 작성하시오. 출발점은 절편 = ln(총 건수 / 총 노출), 나머지 0이다.\n- 매 걸음에서 작업 반응 z와 가중치 μ를 만들고, 행에 √μ를 곱한 최소제곱을 `np.linalg.lstsq`로 풀어 β를 갱신한다.\n- `X6`, `y6`, `off6`(앞 문제와 같은 모형)으로 `beta6`을 구하고, 설명변수 두 개의 율 비 `irr6`을 구하시오.",
        "stub": CSV.format(k=6) + "\n# 직접 작성\n",
        "solution": P6_SOL,
        "wrong": P6_SOL.replace("sw = np.sqrt(mu)", "sw = mu"),
        "check": 'check("계수", [round(float(v), 4) for v in beta6], [-3.4196, 0.3396, -0.1061])\ncheck("점수방정식: Xᵀ(y − μ) = 0", round(float(np.abs(X6.T @ (y6 - np.exp(X6 @ beta6 + off6))).max()), 6), 0.0)\ncheck("율 비", [round(float(v), 4) for v in irr6], [1.4044, 0.8994])\n',
        "explain": "IRLS는 앞 문제의 뉴턴법과 같은 점 (−3.4196, 0.3396, −0.1061)에 닿고, 그 점에서 점수 Xᵀ(y − μ)가 0입니다. 새 화면은 멈춤 율을 약 1.40배, 메모리 1GB는 약 0.90배로 만듭니다. 행에 √μ 대신 μ를 곱하면 μ²으로 가중한 최소제곱을 되풀이하게 되어, 수렴은 하지만 점수방정식을 만족하지 않는 엉뚱한 점에 멈춥니다. 실행은 잘 되니 '수렴했는지'뿐 아니라 '기울기가 0인지'까지 확인하는 습관이 중요합니다.",
        "hints": [
            "`eta = X @ beta`, `mu = np.exp(eta + off)`, `z = eta + (y - mu) / mu`, `sw = np.sqrt(mu)`, `np.linalg.lstsq(X * sw[:, None], z * sw, rcond=None)[0]`를 25번 되풀이합니다.",
            "함수 안에서 `beta = np.zeros(X.shape[1])`, `beta[0] = np.log(y.sum() / np.exp(off).sum())` 다음 for문에 위 다섯 줄. 끝으로 `beta6 = irls(X6, y6, off6)`, `irr6 = np.exp(beta6[1:])`",
        ],
    },
]
