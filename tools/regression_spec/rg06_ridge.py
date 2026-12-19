"""회귀 트랙 6: 릿지 회귀 (창작 문제, 가상 자료 + 짝이 되는 daylang 이론 글의 장난감 숫자)"""
import re

import numpy as np
import pandas as pd

SLUG = "rg06_ridge"
TITLE = "6. 릿지 회귀"
PACKAGES = ["numpy", "pandas"]
PAPER = {
    "slug": "ridge-regression-hoerl-kennard",
    "title": "릿지 회귀: 닮은 변수가 계수를 출렁이게 할 때, 계수를 일부러 줄여 안정시키는 방법",
    "date": "2026-12-10",
}
INTRO = """\
**목표:** 서로 닮은 두 설명변수 때문에 최소제곱 계수가 출렁이는 모습을 보고, 계수의 제곱합에 벌점을 주는 릿지 회귀 (XᵀX + kI)⁻¹Xᵀy를 numpy로 직접 계산합니다. 표준화와 중심화, 상관 0.9 장난감의 정확한 해, k가 커질 때의 수축과 부호 변화, 자료가 조금 바뀔 때의 안정성, 절편에 벌점을 주지 않는 이유를 차례로 확인합니다.
**유형:** 회귀 트랙 · **도구:** numpy, pandas
**진행 방식:**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 직접 작성` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다.

> 이 수업의 규약: 설명변수의 열은 **평균 0, 제곱합 1**로 표준화하고(그러면 XᵀX가 상관행렬), 반응변수는 평균만 뺍니다. 벌점의 세기는 k로 씁니다. 상관 0.9 장난감은 짝이 되는 daylang 이론 글의 숫자이고, `cafe_stores.csv`는 직접 만든 **가상 자료**입니다.

**예상 시간:** 50분"""


def _mk(t):
    return {"solution": re.sub(r"«(.*?)»", r"\1", t), "stub": re.sub(r"«(.*?)»", "____", t)}


def _wrong(t, a, b):
    """정답 코드에서 한 곳을 바꾼 그럴듯한 오답."""
    s = re.sub(r"«(.*?)»", r"\1", t)
    assert a in s, a
    return s.replace(a, b, 1)


def generate(outdir):
    rng = np.random.default_rng(2612)
    n = 40
    area = rng.normal(80, 20, n).round(1)
    seats = (0.45 * area + rng.normal(0, 3.5, n)).round(0)
    base = 20 + 1.2 * area + 2.0 * seats
    sales = (base + rng.normal(0, 18, n)).round(1)
    sales_next = (base + rng.normal(0, 18, n)).round(1)
    pd.DataFrame(
        {"store": np.arange(1, n + 1), "area_m2": area, "seats": seats, "sales": sales, "sales_next": sales_next}
    ).to_csv(outdir / "cafe_stores.csv", index=False, encoding="utf-8")


DATA_DESC = "제공된 데이터(cafe_stores.csv)는 어느 카페 체인 매장 40곳의 기록(가상)이다. `area_m2`(매장 면적, m²), `seats`(좌석 수), `sales`(이번 달 하루 평균 매출, 만 원), `sales_next`(다음 달 하루 평균 매출, 만 원) 열이 있다. 면적이 넓은 매장일수록 좌석도 많아 두 변수가 서로 닮았다."
HEAD = (
    "import numpy as np\nimport pandas as pd\n\n"
    'cafe{k} = pd.read_csv("data/cafe_stores.csv")\n'
    'X{k} = cafe{k}[["area_m2", "seats"]].to_numpy(dtype=float)\n'
    'y{k} = cafe{k}["sales"].to_numpy(dtype=float)\n'
)
TOY = (
    "import numpy as np\n\n"
    "R{k} = np.array([[1.0, 0.9], [0.9, 1.0]])   # 표준화한 두 변수의 상관행렬 XᵀX\n"
    "c{k} = np.array([0.7, 0.6])                 # Xᵀy: y와 두 변수의 상관 (y의 길이도 1)\n"
)

P1 = HEAD.format(k=1) + (
    "\nXc1 = X1 - X1.«mean»(axis=0)                   # 열마다 평균을 뺀다\n"
    "scale1 = np.«sqrt»((Xc1 ** 2).sum(axis=0))       # 열마다 제곱합의 제곱근\n"
    "Xs1 = Xc1 / scale1\n"
    "yc1 = y1 - y1.mean()\n\n"
    "R1 = «Xs1.T» @ Xs1                               # 상관행렬이 되어야 한다\n"
    "c1 = Xs1.T @ yc1\n"
)
P2 = TOY.format(k=2) + (
    "\nks2 = [0, 0.1, 0.2, 0.5, 1.0]\n"
    "sols2, expl2 = [], []\n"
    "for k in ks2:\n"
    "    b = np.linalg.«solve»(R2 + k * np.«eye»(2), c2)\n"
    "    sols2.append(b)\n"
    "    expl2.append(2 * c2 @ b - b @ R2 @ b)    # 설명된 몫 = 1 - 오차제곱합\n"
    "norms2 = [float(np.sqrt(b @ b)) for b in sols2]   # 계수 벡터의 길이\n"
)
P3 = TOY.format(k=3) + (
    "r3 = R3[0, 1]\n\n"
    "# (1) 둘째 계수가 0이 되는 k: (1 + k)·c₂ = r·c₁\n"
    "k0_3 = r3 * c3[«0»] / c3[«1»] - 1\n"
    "b_k0_3 = np.linalg.solve(R3 + k0_3 * np.eye(2), c3)\n\n"
    "# (2) 고유값 방향별로 남는 비율, 유효자유도, 고유값 비 (k = 0.1)\n"
    "d2_3 = np.linalg.eigvalsh(R3)                     # 오름차순: 1 - r, 1 + r\n"
    "keep3 = d2_3 / (d2_3 + «0.1»)\n"
    "df3 = keep3.«sum»()\n"
    "cond3 = (d2_3.max() + 0.1) / (d2_3.min() + 0.1)\n"
)
P4 = HEAD.format(k=4) + (
    'y4_next = cafe4["sales_next"].to_numpy(dtype=float)\n\n'
    "Xc4 = X4 - X4.mean(axis=0)\n"
    "scale4 = np.sqrt((Xc4 ** 2).sum(axis=0))\n"
    "Xs4 = Xc4 / scale4\n\n\n"
    "def ridge_orig(y, k):\n"
    '    """표준화한 X로 릿지를 푼 뒤 원래 단위(만 원 / m², 만 원 / 좌석)로 돌려준다."""\n'
    "    b = np.linalg.solve(Xs4.T @ Xs4 + k * np.eye(2), Xs4.T @ (y - y.mean()))\n"
    "    return b / «scale4»\n\n\n"
    "ols_now4, ols_next4 = ridge_orig(y4, 0), ridge_orig(y4_next, 0)\n"
    "rdg_now4, rdg_next4 = ridge_orig(y4, «0.5»), ridge_orig(y4_next, 0.5)\n"
    "ols_move4 = np.abs(ols_next4 - ols_now4)      # 다음 달 자료로 다시 맞추면 얼마나 움직이나\n"
    "rdg_move4 = np.«abs»(rdg_next4 - rdg_now4)\n"
)
P5 = HEAD.format(k=5) + (
    "n5 = len(y5)\n"
    "k5 = 0.5\n\n"
    "mean5 = X5.mean(axis=0)\n"
    "scale5 = np.sqrt(((X5 - mean5) ** 2).sum(axis=0))\n"
    "Xs5 = (X5 - mean5) / scale5\n\n"
    "A5 = np.c_[np.ones(n5), Xs5]          # 절편 열 + 표준화한 두 열\n"
    "P5 = k5 * np.eye(3)                   # 벌점 행렬\n"
    "P5[0, 0] = «0»                         # 절편 자리\n"
    "coef5 = np.linalg.solve(A5.T @ A5 + P5, A5.T @ y5)\n\n"
    "slope5 = coef5[1:] / scale5                  # 원래 단위의 기울기\n"
    "icpt5 = coef5[0] - «mean5» @ slope5           # 원래 단위의 절편\n"
    "resid5 = y5 - (icpt5 + X5 @ slope5)\n"
)
P6_SOL = HEAD.format(k=6) + (
    "\n\ndef ridge_fit(X, y, k):\n"
    "    mean = X.mean(axis=0)\n"
    "    scale = np.sqrt(((X - mean) ** 2).sum(axis=0))\n"
    "    Xs = (X - mean) / scale\n"
    "    yc = y - y.mean()\n"
    "    p = X.shape[1]\n"
    "    X_aug = np.vstack([Xs, np.sqrt(k) * np.eye(p)])   # 가짜 관측 p개\n"
    "    y_aug = np.concatenate([yc, np.zeros(p)])\n"
    "    b = np.linalg.lstsq(X_aug, y_aug, rcond=None)[0]\n"
    "    slope = b / scale\n"
    "    icpt = y.mean() - mean @ slope\n"
    "    return icpt, slope\n\n\n"
    "icpt6, slope6 = ridge_fit(X6, y6, 0.5)\n"
    "icpt6_ols, slope6_ols = ridge_fit(X6, y6, 0.0)\n"
)

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 준비: 표준화하면 XᵀX가 상관행렬이 된다
릿지는 계수의 **크기**에 벌점을 줍니다. 그런데 계수의 크기는 단위에 달려 있습니다. 면적을 m²로 재면 계수가 '만 원 / m²'이고, 1000 m²로 재면 같은 효과가 1000배 큰 숫자가 됩니다. 단위에 따라 벌점이 달라지면 곤란하므로 먼저 열마다 단위를 없앱니다.

이 수업의 규약(이론 글과 같음):
1. 열마다 **평균을 뺍니다**(중심화).
2. 열마다 **제곱합의 제곱근으로 나눕니다**. 그러면 각 열의 제곱합이 1입니다.

이렇게 만든 Xₛ에서 XₛᵀXₛ의 (i, j) 성분은 Σ(xᵢ − x̄ᵢ)(xⱼ − x̄ⱼ) / (두 열의 길이의 곱), 곧 **상관계수**입니다. 대각은 1, 비대각은 두 변수의 상관 r입니다.

작은 예: 열 (1, 2, 3)은 평균 2를 빼면 (−1, 0, 1), 제곱합 2, √2로 나누면 (−0.707, 0, 0.707)입니다. 반응변수 y는 평균만 뺍니다(나누지 않음).""",
        "title": "면적과 좌석 수를 표준화하기",
        "level": "하",
        "prompt": DATA_DESC + "\n- 설명변수 `X1`(면적, 좌석 수)의 열마다 평균을 빼고 제곱합의 제곱근으로 나누어 `Xs1`을 만드시오. (빈칸 2개)\n- `R1` = XₛᵀXₛ를 구하시오. (빈칸 1개)\n- 중심화한 반응 `yc1`과 `c1` = Xₛᵀyc는 작성되어 있다.",
        **_mk(P1),
        "wrong": _wrong(P1, "Xc1 = X1 - X1.mean(axis=0)", "Xc1 = X1"),
        "check": 'check("열의 평균", [round(float(v), 10) for v in Xs1.mean(axis=0)], [0.0, 0.0])\ncheck("R1의 대각", [round(float(v), 10) for v in np.diag(R1)], [1.0, 1.0])\ncheck("면적–좌석 상관", round(float(R1[0, 1]), 4), 0.9235)\ncheck("상관이 np.corrcoef와 같다", round(float(R1[0, 1] - np.corrcoef(X1.T)[0, 1]), 10), 0.0)\n',
        "explain": "평균을 빼고 길이로 나누면 XₛᵀXₛ의 대각이 1, 비대각이 상관 0.9235가 되어 `np.corrcoef`와 정확히 같습니다. 평균을 빼지 않고 길이로만 나누면 대각은 여전히 1이라 그럴듯해 보이지만, 비대각이 0.99를 넘어 '상관'이 아닌 값이 됩니다(두 열 모두 양수라 원점에서 본 방향이 거의 같기 때문). 이 상태로 릿지를 풀면 절편 몫까지 계수에 섞입니다.",
        "hints": [
            "평균은 `mean(axis=0)`, 길이는 제곱합의 `sqrt`, 상관행렬은 Xₛ의 전치와 Xₛ의 곱입니다.",
            "빈칸은 차례로 `mean`, `sqrt`, `Xs1.T`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 릿지 해: 대각선에 k를 더한다
최소제곱은 ‖y − Xb‖²만 줄였습니다. 릿지는 계수의 제곱합을 더한 것을 줄입니다.

```
Qₖ(b) = ‖y − Xb‖² + k‖b‖²,    k ≥ 0
```

b로 미분해 0으로 놓으면 (XᵀX + kI)b = Xᵀy, 곧

```
b̂ₖ = (XᵀX + kI)⁻¹ Xᵀy
```

입니다. 말로 하면: **상관행렬의 대각선에만 k를 더해 놓고 정규방정식을 푼다.** k = 0이면 최소제곱입니다. k > 0이면 XᵀX + kI가 언제나 가역이라 해가 하나로 정해집니다.

numpy에서 'k·단위행렬'은 `k * np.eye(p)`입니다. `R + k`라고 쓰면 브로드캐스팅으로 **모든 칸**에 k가 더해져 상관까지 바뀝니다.

작은 장난감(이론 글): 상관 0.9인 두 변수, Xᵀy = (0.7, 0.6). y와의 상관은 둘 다 양수인데, k = 0의 최소제곱 해는 (16/19, −3/19)로 둘째 계수가 **음수**입니다. 닮은 두 변수가 몫을 이상하게 나눠 가진 것입니다.""",
        "title": "상관 0.9 장난감의 릿지 해",
        "level": "하",
        "prompt": "- 상관행렬 `R2` = [[1, 0.9], [0.9, 1]], `c2` = Xᵀy = (0.7, 0.6)이 있다.\n- k = 0, 0.1, 0.2, 0.5, 1에서 릿지 해 (R + kI)⁻¹c를 `np.linalg.solve`로 구해 `sols2`에 모으시오. (빈칸 2개)\n- 설명된 몫 `expl2`와 계수의 길이 `norms2`는 작성되어 있다.",
        **_mk(P2),
        "wrong": _wrong(P2, "R2 + k * np.eye(2)", "R2 + k"),
        "check": 'check("k = 0 (최소제곱)", [round(float(v), 4) for v in sols2[0]], [round(16 / 19, 4), round(-3 / 19, 4)])\ncheck("k = 0.1", [round(float(v), 4) for v in sols2[1]], [0.575, 0.075])\ncheck("k = 0.5", [round(float(v), 4) for v in sols2[3]], [round(17 / 48, 4), 0.1875])\ncheck("k = 1", [round(float(v), 4) for v in sols2[4]], [round(86 / 319, 4), round(57 / 319, 4)])\ncheck("설명된 몫", [round(float(v), 4) for v in expl2], [0.4947, 0.4811, 0.4685, 0.4407, 0.4005])\ncheck("k가 커지면 계수가 짧아진다", all(b < a for a, b in zip(norms2, norms2[1:])), True)\n',
        "explain": "k = 0.1이면 해가 (23/40, 3/40) = (0.575, 0.075)로 둘째 계수가 양수로 돌아오고, 설명된 몫은 0.4947에서 0.4811로 1.4%p만 줄었습니다. 적합을 아주 조금 포기하고 상식에 맞는 계수를 얻은 셈입니다. `R2 + k`는 비대각에도 k를 더해 '상관'을 0.9 + k로 키우므로, 닮은 정도를 오히려 키운 엉뚱한 문제를 풉니다.",
        "hints": [
            "연립방정식은 `np.linalg.solve`, k·단위행렬은 `k * np.eye(2)`입니다.",
            "빈칸은 차례로 `solve`, `eye`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 수축을 방향별로 보기
상관행렬 R의 고유값을 d²라 하면, 릿지는 고유벡터 방향마다 최소제곱 해를

```
d² / (d² + k)
```

배로 줄입니다. 두 변수 장난감의 고유값은 1 + r = 1.9(두 변수가 함께 커지는 방향, 자료가 많이 퍼진 방향)와 1 − r = 0.1(한쪽만 커지는 방향, 자료가 거의 없는 방향)입니다. k = 0.1이면

- 강한 방향: 1.9 / 2.0 = 0.95가 남고
- 약한 방향: 0.1 / 0.2 = 0.5만 남습니다.

자료가 정보를 거의 주지 않는 방향을 집중적으로 줄이는 것이 릿지입니다. 남는 비율의 합을 **유효자유도**라 부르고(k = 0이면 변수 수 2), 고유값 비 (d²ₘₐₓ + k)/(d²ₘᵢₙ + k)는 19에서 10으로 내려가 계산도 안정됩니다.

둘째 계수의 분자 (1 + k)c₂ − r·c₁이 0이 되는 k에서 부호가 바뀝니다: k = r·c₁/c₂ − 1.""",
        "title": "부호가 바뀌는 k와 방향별 수축",
        "level": "중",
        "prompt": "- 같은 장난감 `R3`, `c3`이 있다.\n- 둘째 계수가 정확히 0이 되는 k를 `k0_3`에 구하시오. (빈칸 2개) 그때의 해 `b_k0_3`은 작성되어 있다.\n- k = 0.1에서 고유값 방향별로 남는 비율 `keep3`과 유효자유도 `df3`를 구하시오. (빈칸 2개)",
        **_mk(P3),
        "wrong": _wrong(P3, "r3 * c3[0] / c3[1] - 1", "r3 * c3[1] / c3[0] - 1"),
        "check": 'check("둘째 계수가 0이 되는 k", round(float(k0_3), 6), 0.05)\ncheck("그때의 해", [round(float(v), 6) for v in b_k0_3], [round(2 / 3, 6), 0.0])\ncheck("남는 비율 (약한 방향, 강한 방향)", [round(float(v), 4) for v in keep3], [0.5, 0.95])\ncheck("유효자유도", round(float(df3), 4), 1.45)\ncheck("고유값 비", round(float(cond3), 4), 10.0)\n',
        "explain": "k = 1/20에서 해가 (2/3, 0)이 되고, 그보다 큰 k에서는 둘째 계수가 양수입니다. k = 0.1에서 약한 방향은 절반만, 강한 방향은 95%가 남아 유효자유도는 1.45입니다. c₁과 c₂를 바꿔 쓰면 0.9 × 0.6 / 0.7 − 1 < 0, 곧 '음수 k'라는 뜻 없는 답이 나옵니다. 식을 외우기보다 '(1 + k)c₂ = r·c₁'에서 k를 푸는 과정을 직접 따라가면 이런 실수가 줄어듭니다.",
        "hints": [
            "(1 + k)·c₂ = r·c₁에서 k = r·c₁/c₂ − 1입니다(파이썬 인덱스는 0부터). 남는 비율은 d²/(d² + k), 유효자유도는 그 합입니다.",
            "빈칸은 차례로 `0`, `1`, `0.1`, `sum`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 닮은 변수와 출렁이는 계수, 그리고 릿지의 안정성
두 설명변수의 상관이 높으면 최소제곱은 '면적 효과'와 '좌석 효과'를 구별할 정보가 거의 없습니다(앞 문제의 약한 방향). 그래서 잡음이 조금만 바뀌어도 한쪽 계수가 커지고 다른 쪽이 작아지는 식으로 크게 출렁입니다. 두 계수의 **합쳐진 효과**는 안정적인데, 나눠 가진 **몫**이 불안정한 것입니다.

확인 방법: 같은 매장, 같은 설명변수에 다음 달 매출(잡음만 새로 뽑힌 자료)로 다시 맞춰 계수가 얼마나 움직이는지 봅니다. 릿지는 약한 방향을 줄이므로 움직임이 작아집니다.

계수를 원래 단위로 되돌리려면 표준화할 때 나눈 값(열의 길이)으로 **한 번 더 나눕니다**. Xₛⱼ = (xⱼ − x̄ⱼ)/sⱼ이므로 bₛⱼ·Xₛⱼ = (bₛⱼ/sⱼ)(xⱼ − x̄ⱼ)이기 때문입니다.""",
        "title": "다음 달 자료로 다시 맞추면",
        "level": "중",
        "prompt": DATA_DESC + "\n- 함수 `ridge_orig(y, k)`는 표준화한 `Xs4`로 릿지를 풀고 원래 단위의 기울기를 돌려준다. 원래 단위로 돌리는 부분을 채우시오. (빈칸 1개)\n- 이번 달(`y4`)과 다음 달(`y4_next`) 매출로 최소제곱(k = 0)과 릿지(k = 0.5)를 각각 맞추고, 두 달 사이 계수의 움직임 `ols_move4`, `rdg_move4`를 구하시오. (빈칸 2개)",
        **_mk(P4),
        "wrong": _wrong(P4, "scale4 = np.sqrt((Xc4 ** 2).sum(axis=0))", "scale4 = Xc4.std(axis=0)"),
        "check": 'check("최소제곱 이번 달 (면적, 좌석)", [round(float(v), 3) for v in ols_now4], [1.372, 2.28])\ncheck("최소제곱 다음 달", [round(float(v), 3) for v in ols_next4], [0.742, 3.463])\ncheck("릿지 이번 달", [round(float(v), 3) for v in rdg_now4], [0.98, 2.049])\ncheck("릿지 움직임", [round(float(v), 3) for v in rdg_move4], [0.113, 0.092])\ncheck("릿지가 덜 움직인다", bool((rdg_move4 < ols_move4 / 3).all()), True)\n',
        "explain": "최소제곱의 좌석 계수는 이번 달 2.28에서 다음 달 3.46으로, 면적 계수는 1.37에서 0.74로 크게 바뀝니다(잡음만 다시 뽑혔을 뿐인데). k = 0.5 릿지는 두 계수가 0.1 안팎만 움직입니다. 표준편차(n으로 나눈 값)로 표준화하면 XᵀX의 대각이 1이 아니라 40이 되어, 같은 k = 0.5가 사실상 40배 약한 벌점이 됩니다. 그러면 거의 최소제곱처럼 출렁입니다. k의 크기는 표준화 규약과 함께 읽어야 합니다.",
        "hints": [
            "표준화할 때 나눈 열의 길이로 다시 나누면 원래 단위입니다. 릿지의 k는 0.5, 움직임은 차의 절댓값입니다.",
            "빈칸은 차례로 `scale4`, `0.5`, `abs`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 절편에는 벌점을 주지 않는다
벌점의 목적은 '닮은 변수 사이에서 몫을 어떻게 나눌지'를 안정시키는 것입니다. 절편은 '반응의 평균 높이'를 맞추는 값이라, 이것을 0 쪽으로 당길 이유가 없습니다. 매출을 만 원 대신 원으로 재거나 모든 값에 100을 더했다고 예측이 달라지면 이상하겠지요.

설계행렬에 절편 열 1을 넣고 푸는 경우, 벌점 행렬의 절편 자리를 0으로 둡니다.

```
(â, b̂) = (AᵀA + P)⁻¹ Aᵀy,    P = diag(0, k, k)
```

설명변수 열의 평균이 0이면 절편은 다른 계수와 얽히지 않아 정확히 ȳ가 됩니다. 앞 문제들에서 'y의 평균을 빼고 풀었던 것'과 같은 일입니다. 원래 단위로 돌아갈 때 절편은 ȳ − x̄ᵀb입니다.""",
        "title": "벌점 행렬의 절편 자리",
        "level": "중",
        "prompt": DATA_DESC + "\n- 절편 열과 표준화한 두 열을 붙인 `A5`로 k = 0.5 릿지를 풀되, 절편에는 벌점을 주지 마시오. (빈칸 1개)\n- 원래 단위의 기울기 `slope5`는 작성되어 있다. 원래 단위의 절편 `icpt5`를 구하시오. (빈칸 1개)",
        **_mk(P5),
        "wrong": _wrong(P5, "P5[0, 0] = 0 ", "P5[0, 0] = k5"),
        "check": 'check("표준화 공간의 절편 = ȳ", round(float(coef5[0] - y5.mean()), 8), 0.0)\ncheck("잔차의 평균", round(float(resid5.mean()), 8), 0.0)\ncheck("원래 단위 기울기", [round(float(v), 3) for v in slope5], [0.98, 2.049])\ncheck("원래 단위 절편", round(float(icpt5), 2), 32.67)\n',
        "explain": "절편 자리를 0으로 두면 표준화 공간의 절편이 정확히 ȳ이고, 잔차의 평균이 0입니다. 절편에도 k를 주면 절편이 n/(n + k) = 40/40.5배로 줄어 모든 예측이 약 2.3만 원씩 아래로 내려가고, 잔차의 평균이 0이 아니게 됩니다. 기울기는 그대로라 그림으로는 눈치채기 어려운 실수입니다.",
        "hints": [
            "벌점 행렬의 [0, 0] 자리가 절편입니다. 원래 단위의 절편은 절편 − (열 평균)·(기울기)입니다.",
            "빈칸은 차례로 `0`, `mean5`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 가짜 관측으로 푸는 릿지
릿지의 벌점 k‖b‖²은 자료에 **가짜 행 p개**를 덧붙인 최소제곱과 같습니다.

```
X̃ = [ Xₛ ; √k·I ],   ỹ = [ y_c ; 0 ]   ⟹   ‖ỹ − X̃b‖² = ‖y_c − Xₛb‖² + k‖b‖²
```
(세미콜론은 아래로 붙인다는 뜻: Xₛ 아래에 √k·I 행 p개, y_c 아래에 0 p개)

가짜 행 하나는 'bⱼ = 0이어야 한다'는 관측을 무게 √k로 하나 더 넣은 것입니다. 제곱하면 (√k·bⱼ)² = k·bⱼ²이 되므로 √k를 써야 합니다. 이 방법은 `np.linalg.lstsq` 하나로 풀리고, 역행렬을 직접 만들지 않아 수치적으로도 안정적입니다.

전체 순서: ① 열을 표준화(평균 0, 제곱합 1) ② y 중심화 ③ 가짜 행을 붙여 최소제곱 ④ 기울기를 열 길이로 나눠 원래 단위로 ⑤ 절편 = ȳ − x̄ᵀ(기울기).""",
        "title": "릿지 함수를 처음부터",
        "level": "상",
        "prompt": DATA_DESC + "\n- 함수 `ridge_fit(X, y, k)`를 작성하시오. 위 ①~⑤의 순서로, 가짜 행을 덧붙인 `np.linalg.lstsq`로 풀고 `(절편, 원래 단위 기울기 배열)`을 돌려준다.\n- k = 0.5의 결과를 `icpt6, slope6`에, k = 0의 결과를 `icpt6_ols, slope6_ols`에 저장하시오.",
        "stub": HEAD.format(k=6) + "\n# 직접 작성\n",
        "solution": P6_SOL,
        "wrong": P6_SOL.replace("np.sqrt(k) * np.eye(p)", "k * np.eye(p)"),
        "check": 'check("k = 0.5 기울기", [round(float(v), 3) for v in slope6], [0.98, 2.049])\ncheck("k = 0.5 절편", round(float(icpt6), 2), 32.67)\ncheck("k = 0은 최소제곱", [round(float(v), 4) for v in [icpt6_ols, *slope6_ols]], [round(float(v), 4) for v in np.linalg.lstsq(np.c_[np.ones(len(y6)), X6], y6, rcond=None)[0]])\n',
        "explain": "가짜 행의 무게를 √k로 두면 정규방정식이 정확히 (XₛᵀXₛ + kI)b = Xₛᵀyc가 되어 앞 문제와 같은 (0.980, 2.049), 절편 32.67이 나옵니다. k = 0이면 가짜 행이 0이라 보통의 최소제곱과 같습니다. 무게를 k로 두면 벌점이 k² = 0.25가 되어 덜 줄인 계수가 나옵니다. k = 0과 k = 1에서는 두 방법이 우연히 같아서, 그 두 값으로만 시험하면 이 실수를 놓칩니다.",
        "hints": [
            "`Xs = (X - mean) / scale`, `X_aug = np.vstack([Xs, np.sqrt(k) * np.eye(p)])`, `y_aug = np.concatenate([yc, np.zeros(p)])`, `b = np.linalg.lstsq(X_aug, y_aug, rcond=None)[0]`.",
            "끝으로 `slope = b / scale`, `icpt = y.mean() - mean @ slope`, `return icpt, slope`. 그리고 `icpt6, slope6 = ridge_fit(X6, y6, 0.5)`, `icpt6_ols, slope6_ols = ridge_fit(X6, y6, 0.0)`",
        ],
    },
]
