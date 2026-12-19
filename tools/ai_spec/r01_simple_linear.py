"""회귀 예측 1: 직선 하나로 예측하기 (창작 문제, 가상 자료)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _aidata import ML_NOTE, mk, rent  # noqa: E402

SLUG = "r01_simple_linear"
TITLE = "1. 직선 하나로 예측하기"
INTRO = f"""\
**목표:** 숫자를 맞히는 회귀 문제의 모양을 보고, `LinearRegression`으로 면적에서 월세를 예측하는 직선을 찾아 기울기·절편을 읽고, 잔차와 그림으로 확인합니다.
{ML_NOTE}

**예상 시간:** 30분 · 처음 한 번 scikit-learn·scipy·pandas·matplotlib 약 27MB를 받아요(그다음부터는 브라우저에 저장돼 빨라요)"""


def generate(outdir):
    rent(outdir)


DESC = "제공된 데이터(rent.csv)는 가상의 도시에 나온 원룸·투룸·오피스텔 월세 매물 500건이다. `면적`(㎡), `역거리`(역까지 m), `층`, `연식`(년), `구`, `유형`, 그리고 `월세`(만 원)가 있다."
HEAD = 'import numpy as np\nimport pandas as pd\nfrom sklearn.model_selection import train_test_split\n\nrent = pd.read_csv("data/rent.csv")\n'

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 회귀: 답이 숫자일 때
분류가 '쓴다/안 쓴다' 같은 이름표를 맞혔다면, **회귀(regression)**는 월세처럼 **숫자**를 맞힙니다. 코드의 뼈대는 같습니다. X(아는 칸)와 y(맞힐 칸)를 나누고, 학습용·평가용으로 쪼갭니다.

딱 하나 주의할 점: scikit-learn의 X는 **표(2차원)**여야 합니다. 칸 하나만 쓰더라도 대괄호를 두 겹으로 씁니다.

```python
X = rent[["면적"]]     # 표: (500, 1)
y = rent["월세"]       # 한 줄: (500,)
rent["면적"].corr(rent["월세"])   # 상관계수: -1~1, 직선 관계의 세기
```""",
        "title": "X는 표, y는 한 줄",
        "level": "하",
        "prompt": DESC
        + "\n- `면적` 한 칸만 담은 **표** `X`와 `월세` `y`를 만드시오. (빈칸 1개)\n- 평가용 25%, `random_state=42`로 나누시오.\n- 면적과 월세의 상관계수를 소수 셋째 자리까지 반올림해 `r`에 저장하시오. (빈칸 1개)",
        **mk(HEAD + 'X = rent[«["면적"]»]\ny = rent["월세"]\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)\nr = round(float(rent["면적"].«corr»(rent["월세"])), 3)\n'),
        "check": """\
check("X의 모양", X.shape, (500, 1))
check("학습용 크기", len(X_train), 375)
check("상관계수", r, 0.79)""",
        "hints": ["표로 꺼내려면 칸 이름을 목록에 넣어 대괄호를 두 겹으로 씁니다. 상관계수 메서드는 `corr`입니다.", "빈칸은 `[\"면적\"]`과 `corr`입니다."],
        "explain": "`rent[[\"면적\"]]`은 (500, 1) 표이고 `rent[\"면적\"]`은 (500,) 한 줄입니다. 한 줄을 X로 주면 `fit`에서 '2차원 배열이 필요하다'는 오류가 납니다. 상관계수 0.79는 면적이 클수록 월세가 높은 꽤 강한 직선 관계라는 뜻입니다.",
        "wrong": [HEAD + 'X = rent["면적"]\ny = rent["월세"]\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)\nr = round(float(rent["면적"].corr(rent["월세"])), 3)\n'],
    },
    {
        "concept": """\
---
## 🔹 최소제곱 직선: `LinearRegression`
점들 사이로 직선 `월세 = 기울기 × 면적 + 절편`을 긋는데, 어떤 직선이 '가장 좋은' 직선일까요? 점마다 **직선과의 세로 거리(오차)**를 재고, 그 **제곱을 모두 더한 값이 가장 작은** 직선을 고릅니다. 이것이 최소제곱법입니다.

```
월세 ↑        ·  ╱
            · ╱ ·       오차 = 실제 − 직선 위의 값
          ·  ╱·            (세로 막대의 길이)
        ·╱ ·
       ╱  ·
    └────────────→ 면적
```
```python
from sklearn.linear_model import LinearRegression
lr = LinearRegression().fit(X_train, y_train)
lr.coef_[0]      # 기울기: 면적 1㎡ 늘 때 월세 변화
lr.intercept_    # 절편: 면적 0일 때 (해석보다는 직선의 위치)
```""",
        "title": "기울기와 절편",
        "level": "하",
        "prompt": "- 학습용으로 `LinearRegression` 모델 `lr`을 학습하시오. (빈칸 1개)\n- 기울기와 절편을 소수 둘째 자리까지 반올림해 `slope`, `intercept`에 저장하시오. (빈칸 2개)",
        **mk('from sklearn.linear_model import LinearRegression\n\nlr = LinearRegression().«fit»(X_train, y_train)\nslope = round(float(lr.«coef_»[0]), 2)\nintercept = round(float(lr.«intercept_»), 2)\n'),
        "check": """\
check("기울기", slope, 1.43)
check("절편", intercept, 22.12)""",
        "hints": ["학습은 `fit`, 기울기와 절편 속성은 이름 끝에 `_`가 붙습니다.", "빈칸은 `fit`, `coef_`, `intercept_`입니다."],
        "explain": "기울기 약 1.43은 '면적이 1㎡ 넓으면 월세가 평균 1.43만 원 높다'는 뜻입니다. 절편은 면적 0㎡일 때의 값이라 그 자체로는 의미가 없고, 직선을 위아래로 놓는 자리일 뿐입니다. 평가용으로 학습하면 다른 직선이 나옵니다.",
        "wrong": ['from sklearn.linear_model import LinearRegression\n\nlr = LinearRegression().fit(X_test, y_test)\nslope = round(float(lr.coef_[0]), 2)\nintercept = round(float(lr.intercept_), 2)\n'],
    },
    {
        "concept": """\
---
## 🔹 예측은 직선 위의 값
`predict`는 결국 `기울기 × 면적 + 절편`을 계산해 줍니다. 손으로 계산한 값과 같은지 확인해 보면 모델이 '그냥 직선'이라는 게 실감 납니다.

```python
new = pd.DataFrame({"면적": [20, 30, 40]})
lr.predict(new)
lr.coef_[0] * 30 + lr.intercept_     # 30㎡의 예측을 손으로
```""",
        "title": "새 매물 예측",
        "level": "하",
        "prompt": "- 면적 20, 30, 40㎡ 매물의 예측 월세를 소수 첫째 자리까지 반올림한 목록 `preds`를 만드시오. (빈칸 1개)\n- 30㎡ 예측을 기울기·절편으로 직접 계산해 소수 첫째 자리까지 반올림한 값을 `by_hand`에 저장하시오. (빈칸 1개)",
        **mk('new = pd.DataFrame({"면적": [20, 30, 40]})\npreds = [round(float(v), 1) for v in lr.«predict»(new)]\nby_hand = round(float(lr.coef_[0] * 30 «+ lr.intercept_»), 1)\n'),
        "check": """\
check("예측 월세", preds, [50.8, 65.1, 79.5])
check("30㎡ 손계산", by_hand, 65.1)""",
        "hints": ["예측 메서드는 `predict`이고, 직선은 기울기 × x **+ 절편**입니다.", "빈칸은 `predict`와 `+ lr.intercept_`입니다."],
        "explain": "면적이 10㎡ 늘 때마다(20 → 30 → 40㎡) 예측이 50.8 → 65.1 → 79.5로, 기울기 × 10 ≈ 14.3만 원씩 올라갑니다. 손계산이 `predict`의 가운데 값과 똑같습니다. 절편을 빼먹으면 원점을 지나는 엉뚱한 직선이 됩니다.",
        "wrong": ['new = pd.DataFrame({"면적": [20, 30, 40]})\npreds = [round(float(v), 1) for v in lr.predict(new)]\nby_hand = round(float(lr.coef_[0] * 30), 1)\n'],
    },
    {
        "concept": """\
---
## 🔹 잔차: 직선이 놓친 부분
**잔차(residual)** = 실제값 − 예측값. 매물마다 '직선보다 얼마나 비싸거나 싼가'입니다.

- 잔차가 +면 예측보다 비싼 집, −면 싼 집
- 최소제곱 직선은 **학습용** 잔차의 평균이 정확히 0이 되도록 놓입니다. 평가용에서는 0 근처일 뿐 정확히 0은 아닙니다.

```python
pred = lr.predict(X_test)
res = y_test - pred          # 순서: 실제 − 예측
res.abs().idxmax()           # 가장 크게 빗나간 매물의 번호
```""",
        "title": "잔차 계산",
        "level": "중",
        "prompt": "- 평가용 예측 `pred`와 잔차 `res`(실제 − 예측)를 구하시오. (빈칸 1개)\n- 평가용 잔차 평균을 소수 둘째 자리까지 반올림해 `res_mean`에,\n- 잔차의 **절댓값**이 가장 큰 매물의 행 번호(인덱스)를 `worst`에 저장하시오. (빈칸 1개)",
        **mk('pred = lr.predict(X_test)\nres = «y_test - pred»\nres_mean = round(float(res.mean()), 2)\nworst = int(res.«abs()».idxmax())\n'),
        "check": """\
check("평가용 잔차 평균", res_mean, 0.06)
check("가장 크게 빗나간 매물", worst, 391)
check("그 매물의 면적·월세", rent.loc[worst, ["면적", "월세"]].tolist(), [22.3, 83.0])""",
        "hints": ["잔차는 실제에서 예측을 뺍니다. 크기만 비교하려면 부호를 없앱니다.", "빈칸은 `y_test - pred`와 `abs()`입니다."],
        "explain": "평가용 잔차 평균은 0에 가깝지만 0은 아닙니다. 가장 크게 빗나간 매물은 면적만으로 설명되지 않는 다른 사정(구·유형·연식)이 있는 집입니다. 3수업에서 그 칸들을 넣으면 이런 잔차가 줄어듭니다. `pred - y_test`로 쓰면 부호가 뒤집혀 평균의 부호가 반대가 됩니다.",
        "wrong": ['pred = lr.predict(X_test)\nres = pred - y_test\nres_mean = round(float(res.mean()), 2)\nworst = int(res.abs().idxmax())\n'],
    },
    {
        "concept": """\
---
## 🔹 그림으로 확인: 산점도 + 예측 직선
점(실제 매물)과 선(모델의 예측)을 한 그림에 겹치면 직선이 데이터를 잘 따라가는지 한눈에 보입니다.

```python
import matplotlib.pyplot as plt
fig, ax = plt.subplots()
ax.scatter(X_test["면적"], y_test, alpha=0.5)
grid = pd.DataFrame({"면적": np.linspace(15, 60, 50)})
ax.plot(grid["면적"], lr.predict(grid), color="red")
ax.set_xlabel("area"); ax.set_ylabel("rent")
```
선은 **예측값**으로 그립니다. x를 고르게 늘어놓은 `grid`에서 예측하면 매끈한 직선이 됩니다.""",
        "title": "산점도와 직선",
        "level": "중",
        "prompt": "- `ax5`에 평가용 매물의 산점도(x: 면적, y: 월세)를 그리시오. (빈칸 1개)\n- 면적 15~60을 50칸으로 나눈 `grid`에서 `lr`의 **예측값**으로 빨간 선을 그리시오. (빈칸 1개)\n- x축 이름은 `\"area\"`, y축 이름은 `\"rent\"`.",
        **mk('import matplotlib.pyplot as plt\n\nfig5, ax5 = plt.subplots()\nax5.«scatter»(X_test["면적"], y_test, alpha=0.5)\ngrid = pd.DataFrame({"면적": np.linspace(15, 60, 50)})\nax5.plot(grid["면적"], «lr.predict(grid)», color="red")\nax5.set_xlabel("area")\nax5.set_ylabel("rent")\n'),
        "check": """\
check("점 무리 수", len(ax5.collections), 1)
check("선 수", len(ax5.lines), 1)
check("선의 기울기", round(float(np.polyfit(ax5.lines[0].get_xdata(), ax5.lines[0].get_ydata(), 1)[0]), 2), 1.43)
check("축 이름", (ax5.get_xlabel(), ax5.get_ylabel()), ('area', 'rent'))""",
        "hints": ["점을 흩뿌리는 메서드와, 선의 y값이 될 모델 예측입니다.", "빈칸은 `scatter`와 `lr.predict(grid)`입니다."],
        "explain": "빨간 선의 기울기가 2번 문제의 `slope`(1.43)와 같습니다. 점들이 선 위아래로 고르게 흩어져 있으면 직선이 큰 흐름을 잡았다는 뜻입니다. 선을 예측 대신 다른 값(예: 실제 월세를 정렬한 것)으로 그리면 모델이 아니라 데이터를 그린 셈이 됩니다.",
        "wrong": ['import matplotlib.pyplot as plt\n\nfig5, ax5 = plt.subplots()\nax5.scatter(X_test["면적"], y_test, alpha=0.5)\ngrid = pd.DataFrame({"면적": np.linspace(15, 60, 50)})\nax5.plot(grid["면적"], np.linspace(y_test.min(), y_test.max(), 50), color="red")\nax5.set_xlabel("area")\nax5.set_ylabel("rent")\n'],
    },
]
