"""회귀 트랙 1: 최소제곱과 단순회귀 (창작 문제, 가상 자료 + 짝이 되는 daylang 이론 글의 장난감 숫자)"""
import re

import numpy as np
import pandas as pd

SLUG = "rg01_least_squares"
TITLE = "1. 최소제곱과 단순회귀"
PACKAGES = ["numpy", "pandas"]
PAPER = {
    "slug": "legendre-gauss-least-squares",
    "title": "최소제곱과 단순회귀: 점들 사이에 직선 하나를 긋는 가장 좋은 방법",
    "date": "2026-11-05",
}
INTRO = """\
**목표:** 점들에 직선 하나를 맞출 때 '가장 좋은 직선'이 무엇인지 정의합니다. 잔차와 잔차 제곱합을 직접 계산하고, 기울기를 바꿔 가며 제곱합이 가장 작은 곳을 찾은 뒤, 공식 `b = Sxy / Sxx`, `a = ȳ − b·x̄`로 같은 답을 얻습니다. 잔차의 두 성질(합이 0, x와 상관없음)과 결정계수 `R² = 1 − SSE/SST = r²`를 확인하고, `np.polyfit`과 맞춰 봅니다.
**유형:** 회귀 트랙 · **도구:** numpy, pandas
**진행 방식:**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 직접 작성` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다.

> 점 5개 (1, 2), (2, 4), (3, 5), (4, 4), (5, 5)는 짝이 되는 daylang 이론 글에 나온 가상 숫자이고, `study_log.csv`는 이 수업을 위해 직접 만든 **가상 자료**입니다. 라이브러리의 회귀 함수 없이 합과 곱만으로 직선을 구합니다.

**예상 시간:** 45분"""


def _mk(t):
    return {"solution": re.sub(r"«(.*?)»", r"\1", t), "stub": re.sub(r"«(.*?)»", "____", t)}


def _wrong(t, a, b):
    """정답 코드에서 한 곳을 바꾼 그럴듯한 오답."""
    s = re.sub(r"«(.*?)»", r"\1", t)
    assert a in s, a
    return s.replace(a, b, 1)


def generate(outdir):
    rng = np.random.default_rng(1105)
    n = 40
    hours = np.round(rng.uniform(0.5, 12, n), 1)
    score = np.clip(np.round(41 + 3.6 * hours + rng.normal(0, 7, n)), 0, 100).astype(int)
    pd.DataFrame({"student": np.arange(1, n + 1), "hours": hours, "score": score}).to_csv(
        outdir / "study_log.csv", index=False, encoding="utf-8"
    )


DATA_DESC = "제공된 데이터(study_log.csv)는 어느 강의 수강생 40명의 기록(가상)이다. `hours`(시험 전 한 주 동안의 공부 시간, 시간), `score`(시험 점수, 100점 만점) 열이 있다."
TOY = (
    "import numpy as np\n\n"
    "x{k} = np.array([1, 2, 3, 4, 5], dtype=float)\n"
    "y{k} = np.array([2, 4, 5, 4, 5], dtype=float)\n"
)
CSV = (
    "import numpy as np\nimport pandas as pd\n\n"
    'log{k} = pd.read_csv("data/study_log.csv")\n'
    'x{k} = log{k}["hours"].to_numpy(dtype=float)\n'
    'y{k} = log{k}["score"].to_numpy(dtype=float)\n'
)

P1 = TOY.format(k=1) + (
    "\n\ndef sse1(a, b):\n"
    "    e = y1 - («a + b * x1»)          # 잔차: 실제 값 - 직선의 값\n"
    "    return float(np.sum(«e ** 2»))\n\n\n"
    "cands1 = [(2.2, 0.6), (2.0, 0.6), (2.2, 0.5), (3.0, 0.4)]   # (절편 a, 기울기 b) 후보\n"
    "S1 = [round(sse1(a, b), 4) for a, b in cands1]\n"
    "resid1 = y1 - (2.2 + 0.6 * x1)\n"
)
P2 = TOY.format(k=2) + (
    "\nbs2 = np.linspace(0, 1.2, «121»)                    # 0부터 1.2까지 0.01 간격의 기울기 후보\n"
    "sse2 = np.array([np.sum((y2 - (y2.mean() - b * x2.mean()) - b * x2) ** 2) for b in bs2])\n"
    "i2 = np.«argmin»(sse2)\n"
    "b_best2 = float(bs2[i2])\n"
    "sse_best2 = float(sse2[i2])\n"
)
P3 = CSV.format(k=3) + (
    "\ndx3 = x3 - x3.mean()\n"
    "dy3 = y3 - y3.mean()\n"
    "Sxx3 = np.sum(«dx3 ** 2»)\n"
    "Sxy3 = np.sum(«dx3 * dy3»)\n"
    "b3 = Sxy3 / Sxx3\n"
    "a3 = «y3.mean() - b3 * x3.mean()»\n\n"
    "b_cov3 = np.cov(x3, y3)[0, 1] / np.var(x3, ddof=«1»)   # 공분산 / 분산 으로 다시\n"
    "poly3 = np.polyfit(x3, y3, «1»)                         # [기울기, 절편]\n"
)
P4 = TOY.format(k=4) + (
    "\nb4 = np.sum((x4 - x4.mean()) * (y4 - y4.mean())) / np.sum((x4 - x4.mean()) ** 2)\n"
    "a4 = y4.mean() - b4 * x4.mean()\n"
    "e4 = y4 - (a4 + b4 * x4)\n"
    "sum_e4 = float(np.sum(«e4»))\n"
    "sum_xe4 = float(np.sum(«x4 * e4»))\n\n"
    "# 비교: 절편 없이 원점을 지나는 직선 y = c·x\n"
    "c4 = «np.sum(x4 * y4) / np.sum(x4 ** 2)»\n"
    "e0_4 = y4 - c4 * x4\n"
    "sum_e0_4 = float(np.sum(e0_4))\n"
)
P5 = CSV.format(k=5) + (
    "\nb5, a5 = np.polyfit(x5, y5, 1)\n"
    "yhat5 = a5 + b5 * x5\n"
    "SST5 = np.sum((y5 - y5.mean()) ** 2)\n"
    "SSR5 = np.sum((yhat5 - «y5.mean()») ** 2)\n"
    "SSE5 = np.sum((y5 - «yhat5») ** 2)\n"
    "R2_5 = 1 - «SSE5 / SST5»\n\n"
    "r5 = np.corrcoef(x5, y5)[0, 1]\n"
    "r_sq5 = «r5 ** 2»\n"
)
P6_SOL = TOY.format(k=6) + (
    "\n\ndef fit6(x, y):\n"
    "    dx, dy = x - x.mean(), y - y.mean()\n"
    "    b = np.sum(dx * dy) / np.sum(dx ** 2)\n"
    "    a = y.mean() - b * x.mean()\n"
    "    e = y - (a + b * x)\n"
    "    r2 = 1 - np.sum(e ** 2) / np.sum(dy ** 2)\n"
    "    return round(float(a), 4), round(float(b), 4), round(float(r2), 4)\n\n\n"
    "y6_out = y6.copy()\n"
    "y6_out[-1] = 15\n"
    "fit_clean6 = fit6(x6, y6)\n"
    "fit_out6 = fit6(x6, y6_out)\n"
)

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 잔차와 잔차 제곱합
점 5개 (1, 2), (2, 4), (3, 5), (4, 4), (5, 5)에 직선 `y = a + b·x`를 맞춘다고 합시다. 미지수는 a, b 둘인데 식은 다섯 개라 모든 점을 지나는 직선은 없습니다. 그래서 '얼마나 덜 틀렸나'를 재는 기준이 필요합니다.

- **잔차**(residual): 점 하나에서 `e = y − (a + b·x)`. 직선에서 **세로로** 잰 차이입니다(점에서 직선까지의 수직 거리가 아닙니다).
- **잔차 제곱합**(SSE): `S(a, b) = Σ e²`. 부호가 다른 잔차가 서로 지워지지 않도록 제곱해서 더합니다.

```python
e = y - (a + b * x)    # 배열 연산으로 잔차 다섯 개를 한 번에
S = np.sum(e ** 2)
```
**최소제곱**은 이 S를 가장 작게 만드는 (a, b)를 고르는 방법입니다. 먼저 후보 몇 개의 S를 직접 비교해 봅니다.""",
        "title": "후보 직선 네 개의 잔차 제곱합",
        "level": "하",
        "prompt": "- 점 5개가 `x1`, `y1`에 있다.\n- 절편 `a`, 기울기 `b`인 직선의 잔차 제곱합을 돌려주는 함수 `sse1(a, b)`를 완성하시오. (빈칸 2개)\n- 후보 네 개의 잔차 제곱합 목록 `S1`과, 첫 후보 직선 `y = 2.2 + 0.6x`의 잔차 `resid1`은 작성되어 있다.",
        **_mk(P1),
        "wrong": _wrong(P1, "np.sum(e ** 2)", "np.sum(e) ** 2"),
        "check": 'check("네 후보의 잔차 제곱합", S1, [2.4, 2.6, 2.95, 3.0])\ncheck("첫 후보의 잔차", [round(float(v), 4) for v in resid1], [-0.8, 0.6, 1.0, -0.6, -0.2])\ncheck("가장 작은 후보", cands1[S1.index(min(S1))], (2.2, 0.6))\n',
        "explain": "제곱을 먼저 하고 더해야 합니다. `np.sum(e) ** 2`처럼 더한 뒤 제곱하면 + 잔차와 − 잔차가 먼저 지워지므로, 첫 후보처럼 잔차 합이 0인 직선은 점에서 꽤 벗어나 있어도 0점(완벽)으로 나옵니다. 네 후보 가운데 `y = 2.2 + 0.6x`의 제곱합 2.4가 가장 작고, 이 수업 내내 이 직선이 정답인 이유를 다른 방법으로 확인합니다.",
        "hints": [
            "직선의 값은 절편 + 기울기 × x, 잔차 제곱합은 잔차를 하나씩 제곱한 뒤 더한 값입니다.",
            "빈칸은 차례로 `a + b * x1`, `e ** 2`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 기울기 하나만 움직여 보기: 제곱합은 이차식
절편을 `a = ȳ − b·x̄`로 두면(직선이 평균점 (x̄, ȳ)을 지나게 하면) 남은 미지수는 기울기 b 하나입니다. 이때 잔차 제곱합은 b에 대한 **아래로 볼록한 이차식**입니다.

`S(b) = Syy − 2·b·Sxy + b²·Sxx`

여기서 Sxx = Σ(x − x̄)², Sxy = Σ(x − x̄)(y − ȳ), Syy = Σ(y − ȳ)²는 '평균에서 잰 편차'의 제곱합과 곱의 합입니다. 점 5개에서는 Sxx = 10, Sxy = 6, Syy = 6이라 `S(b) = 6 − 12b + 10b²`이고, 꼭짓점은 b = 6/10 = 0.6입니다.

컴퓨터로는 b 후보를 촘촘히 늘어놓고 제곱합이 가장 작은 칸을 찾으면 됩니다. `np.argmin(배열)`은 가장 작은 값의 **위치**(인덱스)를 돌려줍니다. 0부터 1.2까지 0.01 간격이면 구간 120개, 점은 121개입니다.""",
        "title": "기울기를 바꿔 가며 바닥 찾기",
        "level": "하",
        "prompt": "- 점 5개가 `x2`, `y2`에 있다.\n- 0부터 1.2까지 0.01 간격(양 끝 포함)의 기울기 후보 `bs2`를 만드시오. (빈칸 1개)\n- 각 기울기에서의 잔차 제곱합 `sse2`는 계산되어 있다(절편은 ȳ − b·x̄). 가장 작은 제곱합의 위치 `i2`를 구하시오. (빈칸 1개)",
        **_mk(P2),
        "wrong": _wrong(P2, "1.2, 121)", "1.2, 120)"),
        "check": 'check("후보 개수", len(bs2), 121)\ncheck("제곱합이 가장 작은 기울기", round(b_best2, 4), 0.6)\ncheck("그때의 제곱합", round(sse_best2, 4), 2.4)\ncheck("b = 0일 때 제곱합(Syy)", round(float(sse2[0]), 4), 6.0)\n',
        "explain": "바닥은 b = 0.6, 제곱합 2.4로 1번 문제의 첫 후보와 같습니다. 점을 120개로 만들면 간격이 1.2/119 ≈ 0.0101이 되어 0.6이 격자에 없고, 바닥 근처의 0.595를 답으로 내놓습니다. 격자 탐색은 격자에 있는 값만 찾을 수 있다는 한계가 있어서, 다음 문제에서 공식으로 정확한 꼭짓점을 구합니다. b = 0일 때의 값 6은 Syy, 곧 '평균 하나로만 예측했을 때'의 제곱합입니다.",
        "hints": [
            "0에서 1.2까지 0.01 간격이면 구간이 120개, 점은 몇 개일까요? 가장 작은 값의 위치를 주는 numpy 함수도 채우세요.",
            "빈칸은 차례로 `121`, `argmin`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 공식으로 한 번에: b = Sxy / Sxx, a = ȳ − b·x̄
이차식 `Sxx·b² − 2·Sxy·b + Syy`의 꼭짓점은 `b = Sxy / Sxx`입니다. 말로 읽으면 **기울기 = (x와 y가 함께 변하는 정도) ÷ (x가 퍼진 정도)** 입니다. 절편은 직선이 평균점을 지난다는 조건에서 `a = ȳ − b·x̄`입니다.

분자와 분모를 둘 다 n − 1로 나누면 표본공분산 ÷ 표본분산이 되므로 같은 기울기입니다. 단 **둘 다 같은 수로** 나눠야 합니다. numpy에서

- `np.cov(x, y)`는 기본이 n − 1로 나눕니다.
- `np.var(x)`는 기본이 n으로 나눕니다(`ddof=0`). n − 1로 나누려면 `ddof=1`.

`np.polyfit(x, y, 1)`은 같은 최소제곱 직선을 `[기울기, 절편]` 순서로 돌려줍니다.""",
        "title": "공부 시간과 점수의 최소제곱 직선",
        "level": "중",
        "prompt": DATA_DESC + "\n- 편차 `dx3`, `dy3`로 `Sxx3`, `Sxy3`를 구하시오. (빈칸 2개)\n- 기울기 `b3 = Sxy3 / Sxx3`는 작성되어 있다. 절편 `a3`를 구하시오. (빈칸 1개)\n- 표본공분산 ÷ 표본분산으로 같은 기울기 `b_cov3`를 구하고(빈칸 1개), `np.polyfit`으로 1차 직선 `poly3`를 맞추시오. (빈칸 1개)",
        **_mk(P3),
        "wrong": _wrong(P3, "np.var(x3, ddof=1)", "np.var(x3)"),
        "check": 'check("Sxx", round(float(Sxx3), 2), 316.9)\ncheck("기울기 b", round(float(b3), 4), 3.0703)\ncheck("절편 a", round(float(a3), 4), 43.6491)\ncheck("공분산/분산으로 구한 기울기", round(float(b_cov3), 4), 3.0703)\ncheck("polyfit과 같다", [round(float(v), 4) for v in poly3], [3.0703, 43.6491])\n',
        "explain": "공부 1시간당 점수가 약 3.07점 높아지는 직선이고, `np.polyfit`과 소수 넷째 자리까지 같습니다. `np.var`의 기본값(n으로 나눔)을 그대로 쓰면 분자는 n − 1, 분모는 n으로 나뉘어 기울기가 n/(n − 1) = 40/39배, 약 3.15로 부풀려집니다. 숫자가 그럴듯해서 알아차리기 어려우니, 공분산과 분산은 같은 `ddof`로 맞추는 습관을 들이세요.",
        "hints": [
            "Sxx는 x 편차의 제곱합, Sxy는 두 편차의 곱의 합입니다. 절편은 평균점을 지나도록 정합니다. `np.cov`가 n − 1로 나누니 분산도 n − 1로, 직선은 1차입니다.",
            "빈칸은 차례로 `dx3 ** 2`, `dx3 * dy3`, `y3.mean() - b3 * x3.mean()`, `1`, `1`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 잔차의 두 성질과 절편의 역할
최소제곱 직선의 잔차 e는 언제나 두 조건을 만족합니다.

1. `Σ e = 0` : 잔차의 합이 0 (직선이 평균점을 지나기 때문).
2. `Σ x·e = 0` : 잔차와 x의 곱의 합이 0. 1과 함께 쓰면 **잔차는 x와 상관이 0**입니다.

벡터로 보면 잔차 벡터 e가 1 벡터 (1, 1, …, 1)과 x 벡터 둘 다에 **수직**이라는 뜻입니다. 이 두 식을 풀어 쓴 것이 정규방정식입니다.

그런데 1번 조건은 모형에 **절편이 있을 때만** 보장됩니다. 원점을 지나는 직선 `y = c·x`는 Σ x·e = 0 하나만 만족하도록 `c = Σxy / Σx²`로 정해지고, 잔차 합은 0이 아닐 수 있습니다. 절편 열(1 벡터)이 없으니 그 방향으로 수직일 이유가 없는 것입니다.""",
        "title": "잔차의 합과 원점을 지나는 직선",
        "level": "중",
        "prompt": "- 점 5개 `x4`, `y4`에 맞춘 최소제곱 직선의 잔차 `e4`가 계산되어 있다.\n- 잔차의 합 `sum_e4`, x와 잔차의 곱의 합 `sum_xe4`를 구하시오. (빈칸 2개)\n- 원점을 지나는 직선 y = c·x의 최소제곱 기울기 `c4 = Σxy / Σx²`를 구하시오. (빈칸 1개) 그 잔차의 합 `sum_e0_4`는 작성되어 있다.",
        **_mk(P4),
        "wrong": _wrong(P4, "np.sum(x4 * y4) / np.sum(x4 ** 2)", "np.sum((x4 - x4.mean()) * (y4 - y4.mean())) / np.sum((x4 - x4.mean()) ** 2)"),
        "check": 'check("잔차의 합", round(sum_e4, 8), 0.0)\ncheck("x와 잔차의 곱의 합", round(sum_xe4, 8), 0.0)\ncheck("원점 직선의 기울기 c", round(float(c4), 4), 1.2)\ncheck("원점 직선의 잔차 합", round(sum_e0_4, 4), 2.0)\ncheck("원점 직선도 Σx·e = 0", round(float(np.sum(x4 * e0_4)), 8), 0.0)\n',
        "explain": "절편이 있는 직선은 두 합이 모두 0이고, 원점 직선 c = 66/55 = 1.2는 Σx·e만 0이고 잔차 합은 2.0입니다. 평균에서 잰 기울기 Sxy/Sxx = 0.6을 원점 직선에 그대로 쓰면, 절편 2.2를 버린 셈이라 잔차가 모두 위로 밀려 합이 11이 됩니다. '기울기 공식은 평균점을 지나는 직선용'이라는 점을 기억하세요. 절편을 빼면 다음 문제의 R² 분해도 깨집니다.",
        "hints": [
            "잔차를 그대로 더한 값과, x와 잔차를 곱해서 더한 값입니다. 원점 직선의 기울기는 Σxy를 Σx²로 나눕니다(평균을 빼지 않습니다).",
            "빈칸은 차례로 `e4`, `x4 * e4`, `np.sum(x4 * y4) / np.sum(x4 ** 2)`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 결정계수 R²: 얼마나 설명했나
y의 흔들림을 세 가지 제곱합으로 나눕니다.

- `SST = Σ(y − ȳ)²` : 전체 흔들림 (평균 하나로 예측했을 때의 제곱합)
- `SSR = Σ(ŷ − ȳ)²` : 직선이 설명한 흔들림
- `SSE = Σ(y − ŷ)²` : 남은 흔들림 (잔차 제곱합)

절편이 있는 최소제곱 직선에서는 `SST = SSR + SSE`가 성립합니다(앞 문제의 수직 조건 덕분에 생기는 피타고라스 정리). 그래서

`R² = SSR / SST = 1 − SSE / SST`

는 0과 1 사이이고, '전체 흔들림 중 직선이 설명한 몫'으로 읽습니다. 단순회귀에서는 **R²가 상관계수 r의 제곱**입니다. 점 5개 예에서는 SST = 6, SSR = 3.6, SSE = 2.4이라 R² = 0.6이고 r ≈ 0.775입니다. r과 R²를 혼동하지 마세요.""",
        "title": "SST = SSR + SSE와 R² = r²",
        "level": "중",
        "prompt": DATA_DESC + "\n- `np.polyfit`으로 맞춘 직선의 예측값 `yhat5`가 있다.\n- `SSR5`, `SSE5`를 구하고(빈칸 2개), 결정계수 `R2_5 = 1 − SSE/SST`를 구하시오. (빈칸 1개)\n- 상관계수 `r5`는 계산되어 있다. 그 제곱 `r_sq5`를 구하시오. (빈칸 1개)",
        **_mk(P5),
        "wrong": _wrong(P5, "r_sq5 = r5 ** 2", "r_sq5 = r5"),
        "check": 'check("SST = SSR + SSE", round(float(SST5 - SSR5 - SSE5), 6), 0.0)\ncheck("SSE", round(float(SSE5), 2), 1291.17)\ncheck("R²", round(float(R2_5), 4), 0.6982)\ncheck("r²가 R²와 같다", round(float(r_sq5), 4), 0.6982)\n',
        "explain": "공부 시간 하나로 점수 흔들림의 약 70%가 설명되고, r² = R²가 정확히 맞습니다. 상관계수 r ≈ 0.836을 그대로 R²라고 쓰면 설명력을 부풀려 말하게 됩니다(r = 0.5면 R²는 0.25, 겨우 4분의 1). 이 분해는 절편이 있을 때만 성립하니, 앞 문제의 원점 직선에 같은 식을 쓰면 R²가 음수가 될 수도 있습니다.",
        "hints": [
            "SSR은 예측값이 평균에서 벗어난 정도, SSE는 실제 값이 예측값에서 벗어난 정도입니다. R²는 1에서 '남은 몫'을 뺍니다.",
            "빈칸은 차례로 `y5.mean()`, `yhat5`, `SSE5 / SST5`, `r5 ** 2`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 제곱의 대가: 이상치 하나가 직선을 끈다
제곱은 큰 잔차를 아주 세게 벌줍니다. 잔차 10은 잔차 1보다 100배 무겁습니다. 그래서 최소제곱 직선은 멀리 떨어진 점 하나에 크게 끌려갑니다.

작은 예: 값 1, 2, 9를 수 하나 c로 요약할 때 Σ(v − c)²를 가장 작게 하는 c는 평균 4이고, Σ|v − c|를 가장 작게 하는 c는 중앙값 2입니다. 9 하나가 평균을 끌어올렸습니다. 직선도 똑같습니다.

이번에는 지금까지 쓴 공식을 하나의 함수로 묶어, 깨끗한 자료와 점 하나를 바꾼 자료에 똑같이 적용해 봅니다.""",
        "title": "이상치 하나를 넣은 직선",
        "level": "상",
        "prompt": "- 점 5개 `x6`, `y6`가 있다.\n- `x`, `y`를 받아 최소제곱 직선의 (절편 a, 기울기 b, R²)를 각각 소수 넷째 자리로 반올림한 튜플로 돌려주는 함수 `fit6(x, y)`를 작성하시오. `b = Sxy/Sxx`, `a = ȳ − b·x̄`, `R² = 1 − SSE/SST`를 직접 계산한다(`np.polyfit` 금지).\n- `y6`를 복사해 마지막 값을 5에서 15로 바꾼 `y6_out`을 만드시오.\n- 원래 자료의 결과를 `fit_clean6`, 바꾼 자료의 결과를 `fit_out6`에 저장하시오.",
        "stub": "import numpy as np\n\nx6 = np.array([1, 2, 3, 4, 5], dtype=float)\ny6 = np.array([2, 4, 5, 4, 5], dtype=float)\n\n# 직접 작성\n",
        "solution": P6_SOL,
        "wrong": P6_SOL.replace("b = np.sum(dx * dy) / np.sum(dx ** 2)", "b = np.sum(dx * dy) / np.sum(dy ** 2)"),
        "check": 'check("원래 자료 (a, b, R²)", fit_clean6, (2.2, 0.6, 0.6))\ncheck("마지막 점을 15로 (a, b, R²)", fit_out6, (-1.8, 2.6, 0.6377))\ncheck("원래 y6는 그대로", [float(v) for v in y6], [2.0, 4.0, 5.0, 4.0, 5.0])\ncheck("polyfit과 같다", [round(float(v), 4) for v in np.polyfit(x6, y6_out, 1)], [2.6, -1.8])\n',
        "explain": "점 하나를 5에서 15로 바꿨을 뿐인데 기울기가 0.6에서 2.6으로 네 배 넘게 뛰고 절편은 음수가 됩니다. R²는 오히려 0.6에서 0.64로 올라, '설명력이 높다'가 '믿을 만하다'는 뜻이 아님도 보여 줍니다. 분모를 Syy로 쓰는 실수는 'x를 y로 설명하는' 다른 직선의 기울기를 구한 것이라 결과가 그럴듯하게 나옵니다(다음 수업의 주제). `y6.copy()`를 쓰지 않으면 원래 자료까지 바뀌니 주의하세요.",
        "hints": [
            "함수 안에서 `dx, dy = x - x.mean(), y - y.mean()`, `b = np.sum(dx * dy) / np.sum(dx ** 2)`, `a = y.mean() - b * x.mean()`, 잔차 `e`로 `r2 = 1 - np.sum(e ** 2) / np.sum(dy ** 2)`. `y6_out = y6.copy()` 뒤 `y6_out[-1] = 15`.",
            "`return round(float(a), 4), round(float(b), 4), round(float(r2), 4)`를 돌려주는 `fit6`을 만든 뒤 `fit_clean6 = fit6(x6, y6)`, `fit_out6 = fit6(x6, y6_out)`.",
        ],
    },
]
