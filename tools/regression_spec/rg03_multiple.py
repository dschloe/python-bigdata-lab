"""회귀 트랙 3: 다중회귀 (창작 문제, 가상 자료 + 짝이 되는 daylang 이론 글의 장난감 숫자)"""
import re

import numpy as np
import pandas as pd

SLUG = "rg03_multiple"
TITLE = "3. 다중회귀"
PACKAGES = ["numpy", "pandas"]
PAPER = {
    "slug": "yule-multiple-regression",
    "title": "다중회귀: 다른 변수를 붙잡아 두면 계수가 달라진다, 편회귀계수와 행렬 표현, 공선성",
    "date": "2026-12-01",
}
INTRO = """\
**목표:** 설명변수가 둘 이상인 회귀를 행렬로 풉니다. 1로 채운 절편 열을 붙인 설계행렬 X를 만들고, 정규방정식 `XᵀX·b = Xᵀy`를 `np.linalg.solve`로 푼 뒤 `np.linalg.lstsq`와 맞춥니다. 다른 변수를 함께 넣으면 계수의 부호까지 바뀌는 예를 보고, '고정한다'는 말이 '잔차끼리의 회귀'(프리슈–워–러벨 정리)라는 것을 계산으로 확인합니다. 마지막으로 설명변수끼리 닮았을 때의 공선성을 분산팽창인자 `VIF = 1/(1 − R²_j)`와 조건수로 잽니다.
**유형:** 회귀 트랙 · **도구:** numpy, pandas
**진행 방식:**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 직접 작성` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다.

> 학생 8명 자료 두 벌(예 A, 예 B)은 짝이 되는 daylang 이론 글에 나온 가상 숫자이고, `rent_listings.csv`는 이 수업을 위해 직접 만든 **가상 자료**입니다. scikit-learn 없이 행렬 계산만으로 계수를 구합니다.

**예상 시간:** 55분"""


def _mk(t):
    return {"solution": re.sub(r"«(.*?)»", r"\1", t), "stub": re.sub(r"«(.*?)»", "____", t)}


def _wrong(t, a, b):
    """정답 코드에서 한 곳을 바꾼 그럴듯한 오답."""
    s = re.sub(r"«(.*?)»", r"\1", t)
    assert a in s, a
    return s.replace(a, b, 1)


def generate(outdir):
    rng = np.random.default_rng(1897)
    n = 120
    area = np.round(rng.uniform(18, 95, n), 1)
    rooms = np.clip(np.round(area / 24 + rng.normal(0, 0.45, n)), 1, 5).astype(int)
    station = np.round(rng.uniform(2, 25, n)).astype(int)
    rent = np.round(22 + 1.15 * area - 4.0 * rooms - 1.3 * station + rng.normal(0, 6, n), 1)
    pd.DataFrame(
        {"listing": np.arange(1, n + 1), "area_m2": area, "rooms": rooms, "station_min": station, "rent": rent}
    ).to_csv(outdir / "rent_listings.csv", index=False, encoding="utf-8")


DATA_DESC = "제공된 데이터(rent_listings.csv)는 어느 도시의 원룸·투룸 매물 120개(가상)이다. `area_m2`(전용 면적, m²), `rooms`(방 수), `station_min`(역까지 걷는 시간, 분), `rent`(월세, 만 원) 열이 있다."
EX_B = (
    "import numpy as np\n\n"
    "# 예 B: 학생 8명. x1 = 주당 공부 시간, x2 = 시험 단계(1 기초, 2 중급, 3 심화), y = 점수\n"
    "x1_{k} = np.array([2, 2, 0, 6, 7, 11, 10, 10], dtype=float)\n"
    "x2_{k} = np.array([1, 1, 1, 2, 2, 3, 3, 3], dtype=float)\n"
    "y{k} = np.array([87, 89, 84, 82, 84, 78, 76, 76], dtype=float)\n"
)

P1 = EX_B.format(k=1) + (
    "\nX1 = np.column_stack([«np.ones(8)», x1_1, x2_1])   # 설계행렬: 첫 열은 절편용 1\n"
    "beta1 = np.linalg.solve(«X1.T @ X1», X1.T @ y1)       # 정규방정식 XᵀX b = Xᵀy\n"
    "beta_lstsq1 = np.linalg.«lstsq»(X1, y1, rcond=None)[0]\n"
)
P2 = EX_B.format(k=2) + (
    "\npooled2 = np.polyfit(«x1_2, y2», 1)          # 8명을 합쳐 점수를 공부 시간에만 맞춤: [기울기, 절편]\n"
    "stage_slopes2 = []\n"
    "for s in (1, 2, 3):\n"
    "    m = x2_2 == «s»\n"
    "    stage_slopes2.append(float(np.polyfit(x1_2[m], y2[m], 1)[0]))\n\n"
    "# 빠뜨린 변수 공식: 단순 기울기 = 편 기울기 + (단계의 계수) × (단계를 공부 시간에 회귀한 기울기)\n"
    "delta2 = np.polyfit(x1_2, x2_2, 1)[0]\n"
    "omitted2 = 2 + (-14) * delta2\n"
)
P3 = (
    "import numpy as np\n\n"
    "# 예 A: 학생 8명\n"
    "x1_3 = np.array([1, 2, 2, 3, 2, 1, 2, 3], dtype=float)\n"
    "x2_3 = np.array([1, 1, 2, 2, 2, 2, 3, 3], dtype=float)\n"
    "y3 = np.array([91, 89, 75, 83, 78, 74, 62, 64], dtype=float)\n"
    "X3 = np.column_stack([np.ones(8), x1_3, x2_3])\n"
    "n3, p3 = X3.shape                       # 관측 수, 계수 수(절편 포함)\n\n"
    "beta3 = np.linalg.solve(X3.T @ X3, X3.T @ y3)\n"
    "e3 = y3 - «X3 @ beta3»\n"
    "Xte3 = X3.T @ e3                        # 잔차와 각 열의 내적\n"
    "sse3 = float(np.sum(e3 ** 2))\n"
    "r2_3 = 1 - sse3 / float(np.sum((y3 - y3.mean()) ** 2))\n"
    "s2_3 = sse3 / («n3 - p3»)                # 오차분산의 추정값\n"
    "se3 = np.sqrt(s2_3 * np.diag(np.linalg.«inv»(X3.T @ X3)))   # 계수의 표준오차\n"
)
P4 = EX_B.format(k=4) + (
    "\n\ndef resid4(v, Z):\n"
    "    \"\"\"v를 Z의 열들로 최소제곱 회귀하고 남은 잔차.\"\"\"\n"
    "    coef = np.linalg.lstsq(Z, v, rcond=None)[0]\n"
    "    return v - Z @ coef\n\n\n"
    "Z4 = np.column_stack([«np.ones(8)», x2_4])          # 붙잡아 둘 변수: 절편과 시험 단계\n"
    "rx4 = resid4(x1_4, Z4)                              # 공부 시간에서 단계로 설명되는 몫을 뺀 나머지\n"
    "ry4 = resid4(«y4», Z4)                               # 점수에서 단계로 설명되는 몫을 뺀 나머지\n"
    "fwl_slope4 = float(np.sum(rx4 * ry4) / np.sum(«rx4 ** 2»))\n"
    "partial_r4 = float(np.sum(rx4 * ry4) / np.sqrt(np.sum(rx4 ** 2) * np.sum(ry4 ** 2)))\n"
)
P5 = EX_B.format(k=5) + (
    "\nX5 = np.column_stack([np.ones(8), x1_5, x2_5])\n\n"
    "# x1을 나머지 설명변수(절편, x2)로 회귀한 R²\n"
    "Z5 = np.column_stack([np.ones(8), x2_5])\n"
    "fit5 = Z5 @ np.linalg.lstsq(Z5, x1_5, rcond=None)[0]\n"
    "r2_aux5 = 1 - np.sum((x1_5 - fit5) ** 2) / np.sum((x1_5 - x1_5.mean()) ** 2)\n"
    "vif5 = 1 / (1 - «r2_aux5»)\n\n"
    "r12_5 = np.corrcoef(x1_5, x2_5)[0, 1]\n"
    "vif_r5 = 1 / (1 - «r12_5 ** 2»)                     # 설명변수가 둘일 때의 지름길\n"
    "cond5 = np.linalg.«cond»(X5.T @ X5)                # 조건수\n"
)
P6_SOL = (
    "import numpy as np\nimport pandas as pd\n\n"
    'rent6 = pd.read_csv("data/rent_listings.csv")\n'
    'names6 = ["area_m2", "rooms", "station_min"]\n'
    "y6 = rent6[\"rent\"].to_numpy(dtype=float)\n"
    "P6 = rent6[names6].to_numpy(dtype=float)\n"
    "X6 = np.column_stack([np.ones(len(y6)), P6])\n\n"
    "beta6 = np.linalg.solve(X6.T @ X6, X6.T @ y6)\n"
    "rooms_alone6 = np.polyfit(P6[:, 1], y6, 1)[0]\n\n"
    "vif6 = []\n"
    "for j in range(P6.shape[1]):\n"
    "    others = np.column_stack([np.ones(len(y6)), np.delete(P6, j, axis=1)])\n"
    "    fit = others @ np.linalg.lstsq(others, P6[:, j], rcond=None)[0]\n"
    "    r2_j = 1 - np.sum((P6[:, j] - fit) ** 2) / np.sum((P6[:, j] - P6[:, j].mean()) ** 2)\n"
    "    vif6.append(1 / (1 - r2_j))\n"
)

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 설계행렬과 정규방정식
설명변수가 둘(x₁, x₂)이면 모형은 `ŷ = b₀ + b₁·x₁ + b₂·x₂`입니다. 관측 n개를 한꺼번에 쓰려고 **설계행렬** X를 만듭니다.

- 한 행 = 한 관측, 한 열 = 한 계수.
- 첫 열은 모두 1: b₀(절편)에 곱해질 자리입니다. 이 열을 빠뜨리면 '원점을 지나는' 모형이 됩니다.

그러면 예측값은 `ŷ = X·b` 한 줄이고, 잔차 제곱합을 가장 작게 하는 b는 **정규방정식**

`XᵀX · b = Xᵀy`

의 해입니다. 단순회귀의 두 식(Σe = 0, Σx·e = 0)을 열마다 하나씩 늘린 것입니다. `np.linalg.solve(A, c)`는 A·b = c를 풀고, `np.linalg.lstsq(X, y)`는 XᵀX를 만들지 않고(더 안정적인 분해로) 같은 최소제곱 해를 구합니다.""",
        "title": "예 B를 정규방정식으로 풀기",
        "level": "하",
        "prompt": "- 학생 8명의 공부 시간 `x1_1`, 시험 단계 `x2_1`, 점수 `y1`이 있다.\n- 1로 채운 절편 열을 첫 열로 하는 설계행렬 `X1`을 만드시오. (빈칸 1개)\n- 정규방정식을 `np.linalg.solve`로 풀어 `beta1`을 구하고(빈칸 1개), `np.linalg`의 최소제곱 함수로 `beta_lstsq1`을 구하시오. (빈칸 1개)",
        **_mk(P1),
        "wrong": _wrong(P1, "np.column_stack([np.ones(8), x1_1, x2_1])", "np.column_stack([x1_1, x2_1])"),
        "check": 'check("설계행렬 모양", X1.shape, (8, 3))\ncheck("XᵀX의 첫 행", [float(v) for v in (X1.T @ X1)[0]], [8.0, 48.0, 16.0])\ncheck("계수 (b0, b1, b2)", [round(float(v), 4) for v in beta1], [98.0, 2.0, -14.0])\ncheck("lstsq와 같다", [round(float(v), 4) for v in beta_lstsq1], [98.0, 2.0, -14.0])\n',
        "explain": "`ŷ = 98 + 2·x₁ − 14·x₂`: 시험 단계를 고정하면 공부 1시간당 2점 높고, 공부 시간을 고정하면 단계가 하나 오를 때 14점 낮습니다. 절편 열을 빼면 모형이 원점을 지나도록 강제되어 계수가 (−21.4, 103.0)처럼 엉뚱해지는데, 계산은 오류 없이 돌아가니 설계행렬의 모양과 첫 열을 늘 확인하세요. XᵀX의 첫 행 (8, 48, 16)은 관측 수, Σx₁, Σx₂입니다.",
        "hints": [
            "절편 열은 길이 8짜리 1 배열입니다. 정규방정식의 왼쪽 행렬은 X의 전치와 X의 곱이고, 최소제곱 함수 이름은 least squares의 줄임말입니다.",
            "빈칸은 차례로 `np.ones(8)`, `X1.T @ X1`, `lstsq`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 합치면 −1, 나누면 +2
같은 8명을 두 가지로 봅니다.

1. **합쳐서**: 점수를 공부 시간 하나로만 맞춘 단순회귀 기울기.
2. **나눠서**: 시험 단계가 같은 학생끼리만 맞춘 기울기(단계별로 하나씩).

공부를 많이 한 학생이 대부분 어려운 단계의 시험을 봤고, 어려운 시험은 점수가 낮게 나옵니다. 그래서 단계를 모른 채 합쳐 보면 단계의 효과가 공부 시간의 기울기에 섞여 들어옵니다. 그 크기는 **빠뜨린 변수 공식**으로 정확히 맞출 수 있습니다.

`단순 기울기 = b₁ + b₂ × δ` (δ = x₂를 x₁으로 회귀한 기울기)

`np.polyfit(x, y, 1)`의 인자 순서는 (설명변수, 반응변수)입니다.""",
        "title": "단계를 나누면 기울기 부호가 바뀐다",
        "level": "하",
        "prompt": "- 예 B의 `x1_2`, `x2_2`, `y2`가 있다.\n- 점수를 공부 시간 하나로 맞춘 직선 `pooled2`를 구하시오. (빈칸 1개)\n- 시험 단계 1, 2, 3 각각에서 같은 직선의 기울기를 `stage_slopes2`에 모으시오. (빈칸 1개)\n- 빠뜨린 변수 공식의 값 `omitted2`는 작성되어 있다.",
        **_mk(P2),
        "wrong": _wrong(P2, "np.polyfit(x1_2, y2, 1)", "np.polyfit(y2, x1_2, 1)"),
        "check": 'check("합친 직선 [기울기, 절편]", [round(float(v), 4) for v in pooled2], [-1.0, 88.0])\ncheck("단계별 기울기", [round(v, 4) for v in stage_slopes2], [2.0, 2.0, 2.0])\ncheck("δ = 27/126", round(float(delta2), 4), 0.2143)\ncheck("빠뜨린 변수 공식 = 합친 기울기", round(float(omitted2), 4), round(float(pooled2[0]), 4))\n',
        "explain": "합치면 '1시간 더 공부하면 1점 낮다'(−1)인데, 단계별로는 셋 다 +2입니다. 2 + (−14) × 27/126 = −1로, 합친 기울기는 '진짜 기울기 2'에 '단계의 효과 −14 × 공부 시간과 단계가 얽힌 정도 0.214'가 더해진 값입니다. polyfit의 인자를 바꾸면 공부 시간을 점수로 설명하는 다른 직선(기울기 약 −0.74)이 나와 부호는 그대로라 실수를 알아차리기 어렵습니다.",
        "hints": [
            "polyfit에는 (설명변수, 반응변수) 순서로 넣습니다. 마스크는 시험 단계가 반복문의 `s`와 같은 학생입니다.",
            "빈칸은 차례로 `x1_2, y2`, `s`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 잔차는 모든 열과 수직, 그리고 표준오차
정규방정식을 옮기면 `Xᵀ(y − X·b) = 0`, 곧 **잔차 벡터 e가 X의 모든 열과 수직**입니다. 절편 열과 수직이니 Σe = 0이고, 각 설명변수와도 상관이 0입니다.

계수가 얼마나 흔들리는지는 **표준오차**로 잽니다.

- 오차분산의 추정: `s² = SSE / (n − p)`. p는 절편을 포함한 계수 수입니다. 계수 p개를 맞추느라 자유도 p개를 썼기 때문입니다(단순회귀의 n − 2가 p = 2인 경우).
- 계수의 공분산: `s² · (XᵀX)⁻¹`. 표준오차는 그 대각성분의 제곱근입니다.

예 A(학생 8명)는 XᵀX의 역행렬이 분수로 깔끔하게 나오도록 만든 자료입니다.""",
        "title": "예 A의 잔차와 표준오차",
        "level": "중",
        "prompt": "- 예 A의 설계행렬 `X3`, 점수 `y3`, 계수 `beta3`가 있다.\n- 잔차 `e3`를 구하시오. (빈칸 1개) `Xte3`, `sse3`, `r2_3`는 작성되어 있다.\n- 오차분산의 추정값 `s2_3`를 구하고(빈칸 1개), 계수의 표준오차 `se3`를 완성하시오. (빈칸 1개)",
        **_mk(P3),
        "wrong": _wrong(P3, "s2_3 = sse3 / (n3 - p3)", "s2_3 = sse3 / (n3 - 2)"),
        "check": 'check("계수", [round(float(v), 4) for v in beta3], [101.0, 3.0, -15.0])\ncheck("잔차는 모든 열과 수직", [round(float(v), 6) for v in Xte3], [0.0, 0.0, 0.0])\ncheck("SSE", round(sse3, 4), 28.0)\ncheck("R² = 27/28", round(r2_3, 4), 0.9643)\ncheck("s²", round(float(s2_3), 4), 5.6)\ncheck("b1, b2의 표준오차", [round(float(v), 4) for v in se3[1:]], [1.3663, 1.3663])\n',
        "explain": "SSE = 28을 자유도 8 − 3 = 5로 나눠 s² = 5.6이고, (XᵀX)⁻¹의 대각성분이 1/3이라 두 기울기의 표준오차는 √(5.6/3) ≈ 1.366입니다. 단순회귀에서 외운 n − 2를 그대로 쓰면 s²가 4.67로 작아져 표준오차를 과소평가하고 계수가 더 확실해 보입니다. 자유도는 '맞춘 계수 수'만큼 빠진다고 기억하세요.",
        "hints": [
            "잔차는 실제 값에서 X·b를 뺀 값입니다. 오차분산은 SSE를 (관측 수 − 계수 수)로 나누고, 공분산 행렬에는 XᵀX의 역행렬이 들어갑니다.",
            "빈칸은 차례로 `X3 @ beta3`, `n3 - p3`, `inv`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 '고정한다' = 잔차끼리의 회귀 (프리슈–워–러벨)
다중회귀의 b₁은 정확히 이렇게 얻을 수도 있습니다.

1. x₁을 나머지 변수(절편과 x₂)로 회귀하고 잔차 r_x를 남긴다. → x₂로 설명되지 않는 x₁의 몫
2. y도 같은 변수로 회귀하고 잔차 r_y를 남긴다. → x₂로 설명되지 않는 y의 몫
3. r_y를 r_x에 회귀한 기울기 `Σ r_x·r_y / Σ r_x²`가 다중회귀의 b₁과 같다.

이것이 '다른 변수를 고정(통제)한 기울기'의 계산상 뜻입니다. 1·2단계에서 붙잡아 둘 변수에 **절편 열도 포함**해야 합니다. 절편 없이 x₂만으로 회귀하면 평균이 덜 빠져 엉뚱한 기울기가 나옵니다.

두 잔차의 상관계수는 **편상관**이라 부릅니다.""",
        "title": "시험 단계를 빼고 남은 몫끼리",
        "level": "중",
        "prompt": "- 예 B의 `x1_4`, `x2_4`, `y4`와, 잔차를 돌려주는 함수 `resid4(v, Z)`가 있다.\n- 붙잡아 둘 변수의 행렬 `Z4`(절편 열과 시험 단계)를 만드시오. (빈칸 1개)\n- 점수에서 단계의 몫을 뺀 `ry4`를 구하고(빈칸 1개), 두 잔차의 최소제곱 기울기 `fwl_slope4`를 완성하시오. (빈칸 1개)",
        **_mk(P4),
        "wrong": _wrong(P4, "np.column_stack([np.ones(8), x2_4])", "np.column_stack([x2_4])"),
        "check": 'check("잔차끼리의 기울기 = 다중회귀의 b1", round(fwl_slope4, 4), 2.0)\ncheck("편상관", round(partial_r4, 4), 0.9487)\ncheck("rx는 x2와 수직", round(float(np.sum(rx4 * x2_4)), 6), 0.0)\ncheck("rx의 합은 0", round(float(np.sum(rx4)), 6), 0.0)\n',
        "explain": "잔차끼리의 기울기가 정확히 2로, 1번 문제의 b₁과 같습니다. 단계로 설명되는 몫을 공부 시간과 점수 양쪽에서 걷어 내고 남은 것끼리 보면 강한 양의 관계(편상관 0.95)가 드러납니다. 절편 열을 빼면 잔차의 평균이 0이 아니게 되어 기울기가 약 −2.05로 부호까지 뒤집힙니다. lstsq는 오류 없이 돌아가니, 붙잡을 변수에는 늘 1 열을 넣으세요.",
        "hints": [
            "절편 열은 길이 8짜리 1 배열이고, 점수 `y4`도 같은 Z로 잔차를 구합니다. 원점을 지나는 기울기는 Σ r_x·r_y / Σ r_x²입니다.",
            "빈칸은 차례로 `np.ones(8)`, `y4`, `rx4 ** 2`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 공선성: VIF와 조건수
설명변수끼리 많이 닮으면 계수가 불안정해집니다. 하나를 올리고 다른 하나를 내려도 예측이 거의 같아서, 자료가 둘의 몫을 가르지 못하기 때문입니다.

**분산팽창인자(VIF)**: 설명변수 x_j를 나머지 설명변수(절편 포함)로 회귀한 결정계수를 R²_j라 하면

`VIF_j = 1 / (1 − R²_j)`

입니다. 다른 변수들과 전혀 상관없으면 1이고, b_j의 분산이 그 경우보다 몇 배인지를 뜻합니다(표준오차로는 √VIF배). 설명변수가 둘뿐이면 R²_j가 둘의 상관계수의 제곱이라 `1 / (1 − r₁₂²)`입니다. 흔히 VIF가 10을 넘으면 공선성을 의심합니다.

**조건수** `np.linalg.cond(A)`: 가장 큰 특이값 ÷ 가장 작은 특이값. 클수록 A·b = c의 해가 입력의 작은 변화에 크게 흔들립니다.""",
        "title": "예 B의 공선성 재기",
        "level": "중",
        "prompt": "- 예 B의 설계행렬 `X5`가 있다. `x1_5`를 절편과 `x2_5`로 회귀한 결정계수 `r2_aux5`가 계산되어 있다.\n- 그것으로 공부 시간의 VIF `vif5`를 구하시오. (빈칸 1개)\n- 두 설명변수의 상관계수 `r12_5`로 같은 값을 `vif_r5`에 구하시오. (빈칸 1개)\n- XᵀX의 조건수 `cond5`를 구하시오. (빈칸 1개)",
        **_mk(P5),
        "wrong": _wrong(P5, "vif_r5 = 1 / (1 - r12_5 ** 2)", "vif_r5 = 1 / (1 - r12_5)"),
        "check": 'check("보조 회귀의 R²", round(float(r2_aux5), 4), 0.9643)\ncheck("VIF", round(float(vif5), 2), 28.0)\ncheck("상관계수로 구한 VIF", round(float(vif_r5), 2), 28.0)\ncheck("r12", round(float(r12_5), 4), 0.982)\ncheck("XᵀX의 조건수", int(round(float(cond5))), 3374)\n',
        "explain": "공부 시간과 시험 단계의 상관이 0.982라 VIF가 28, 곧 b₁의 표준오차가 두 변수가 독립일 때보다 √28 ≈ 5.3배 큽니다. 이 자료에서 계수가 깔끔하게 나온 것은 잡음이 거의 없게 만든 덕분입니다. r₁₂를 제곱하지 않으면 1/(1 − 0.982) ≈ 55.5로 두 배쯤 부풀려지는데, 'R²_j는 상관계수의 제곱'이라는 점을 놓친 것입니다. 조건수 3374도 XᵀX가 거의 특이(역행렬이 불안정)하다는 경고입니다.",
        "hints": [
            "VIF 식에는 보조 회귀의 R²가 들어갑니다. 두 변수뿐이면 그 R²는 상관계수의 제곱이고, 조건수 함수 이름은 condition의 줄임말입니다.",
            "빈칸은 차례로 `r2_aux5`, `r12_5 ** 2`, `cond`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 실제 크기의 자료에서: 부호 바뀜과 VIF 한꺼번에
변수가 셋 이상이면 VIF는 반복문으로 구합니다. j번째 설명변수마다

1. 나머지 설명변수 열에 **절편 열**을 붙인 행렬을 만든다(`np.delete(P, j, axis=1)`로 j열 빼기).
2. x_j를 그 행렬로 최소제곱 회귀하고 R²_j = 1 − SSE/SST를 구한다.
3. `1 / (1 − R²_j)`.

같은 자료에서 '방 수' 하나만으로 월세를 맞춘 단순 기울기와, 면적·역까지 시간을 함께 넣은 다중회귀의 방 수 계수를 비교해 보세요. 방이 많은 집은 대개 넓고, 넓은 집은 비쌉니다.""",
        "title": "월세 매물 120개의 다중회귀",
        "level": "상",
        "prompt": DATA_DESC + "\n- `rent`를 `area_m2`, `rooms`, `station_min`(이 순서)으로 설명하는 다중회귀 계수(절편 포함 4개)를 정규방정식으로 구해 `beta6`에 저장하시오.\n- `rooms` 하나만으로 `rent`를 맞춘 단순회귀 기울기를 `rooms_alone6`에 저장하시오.\n- 세 설명변수 각각의 VIF를 같은 순서로 리스트 `vif6`에 저장하시오(보조 회귀에는 절편 열을 포함).",
        "stub": 'import numpy as np\nimport pandas as pd\n\nrent6 = pd.read_csv("data/rent_listings.csv")\n\n# 직접 작성\n',
        "solution": P6_SOL,
        "wrong": P6_SOL.replace("others = np.column_stack([np.ones(len(y6)), np.delete(P6, j, axis=1)])", "others = np.delete(P6, j, axis=1)"),
        "check": 'check("다중회귀 계수", [round(float(v), 3) for v in beta6], [23.87, 1.144, -4.077, -1.419])\ncheck("lstsq와 같다", [round(float(v), 3) for v in np.linalg.lstsq(np.column_stack([np.ones(120), rent6[["area_m2", "rooms", "station_min"]].to_numpy(dtype=float)]), rent6["rent"].to_numpy(dtype=float), rcond=None)[0]], [round(float(v), 3) for v in beta6])\ncheck("방 수만의 단순 기울기", round(float(rooms_alone6), 3), 15.712)\ncheck("VIF (면적, 방 수, 역 시간)", [round(float(v), 2) for v in vif6], [4.06, 4.08, 1.01])\n',
        "explain": "방 수 하나만 보면 방이 하나 늘 때 월세가 약 15.7만 원 오르는데, 면적과 역까지 시간을 고정하면 방 수의 계수는 약 −4.1로 부호가 바뀝니다. 같은 넓이를 방 여러 개로 쪼개면 오히려 싸다는 뜻이고, 단순 기울기에는 '방이 많으면 넓다'는 면적의 몫이 섞여 있었습니다. 면적과 방 수의 VIF가 약 4로 서로 닮았지만 10보다 작아 계수는 쓸 만합니다. 보조 회귀에서 절편 열을 빼면 원점을 지나는 직선과 평균 기준의 SST를 섞게 되어 R²_j가 음수까지 나오고, 역 시간의 VIF가 0.67처럼 1보다 작은, 나올 수 없는 값이 됩니다.",
        "hints": [
            "`X6 = np.column_stack([np.ones(len(y6)), P6])`, `beta6 = np.linalg.solve(X6.T @ X6, X6.T @ y6)`, 단순 기울기는 `np.polyfit(P6[:, 1], y6, 1)[0]`. VIF는 j마다 `np.delete(P6, j, axis=1)` 앞에 1 열을 붙여 보조 회귀를 합니다.",
            "반복문 안: `others = np.column_stack([np.ones(len(y6)), np.delete(P6, j, axis=1)])`, `fit = others @ np.linalg.lstsq(others, P6[:, j], rcond=None)[0]`, `r2_j = 1 - np.sum((P6[:, j] - fit) ** 2) / np.sum((P6[:, j] - P6[:, j].mean()) ** 2)`, `vif6.append(1 / (1 - r2_j))`",
        ],
    },
]
