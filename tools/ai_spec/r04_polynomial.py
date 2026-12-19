"""회귀 예측 4: 다항 특성과 과적합 (창작 문제, 코드로 만든 자료)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _aidata import ML_NOTE, mk  # noqa: E402

SLUG = "r04_polynomial"
TITLE = "4. 곡선 맞추기와 과적합"
INTRO = f"""\
**목표:** `PolynomialFeatures`로 x², x³… 칸을 만들어 직선 모델이 곡선을 그리게 하고, 차수를 올릴수록 학습용 오차는 줄지만 평가용 오차는 다시 커지는 과적합을 숫자와 그림으로 확인합니다.
{ML_NOTE}

**예상 시간:** 35분 · 처음 한 번 scikit-learn·scipy·pandas·matplotlib 약 27MB를 받아요"""

DESC = "자료는 코드로 만든다: 0~1 사이의 x 40개에 대해 y = sin(2πx) + 잡음(표준편차 0.25). 물결 모양이라 직선으로는 맞지 않는다."
DATA = (
    'import numpy as np\nimport pandas as pd\nfrom sklearn.linear_model import LinearRegression\nfrom sklearn.model_selection import train_test_split\n'
    'from sklearn.pipeline import make_pipeline\nfrom sklearn.preprocessing import PolynomialFeatures\n\n'
    'rng = np.random.default_rng(3)\nx = rng.uniform(0, 1, 40)\ny = np.sin(2 * np.pi * x) + rng.normal(0, 0.25, 40)\nX = x.reshape(-1, 1)\n'
    'X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=0)\n'
)

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 직선 모델로 곡선 그리기
선형회귀는 '칸들의 가중합'만 할 줄 압니다. 그런데 칸에 x 말고 **x², x³을 미리 만들어 넣으면**, 가중합 `a·x + b·x² + c·x³ + 절편`은 곡선이 됩니다. 모델은 여전히 '선형'(가중합)인데 그림은 휘어지는 것이죠.

`PolynomialFeatures(degree=3)`은 x 한 칸을 [1, x, x², x³] 네 칸으로 늘립니다.

| x | → | 1 | x | x² | x³ |
|---|---|---|---|---|---|
| 2 | | 1 | 2 | 4 | 8 |
| 3 | | 1 | 3 | 9 | 27 |

맨 앞의 1(bias 칸)은 절편 역할인데, `LinearRegression`이 절편을 따로 가지므로 겹쳐도 문제없습니다.""",
        "title": "다항 특성 만들기",
        "level": "하",
        "prompt": "- `[[2], [3]]`(x가 2, 3인 두 줄)을 3차 다항 특성으로 바꾼 결과를 `poly_rows`에 정수 목록으로 저장하시오. (빈칸 2개)",
        **mk('import numpy as np\nfrom sklearn.preprocessing import «PolynomialFeatures»\n\npf = PolynomialFeatures(«degree=3»)\npoly_rows = pf.fit_transform(np.array([[2], [3]])).astype(int).tolist()\n'),
        "check": """\
check("다항 특성", poly_rows, [[1, 2, 4, 8], [1, 3, 9, 27]])
check("만든 칸 이름", list(pf.get_feature_names_out()), ['1', 'x0', 'x0^2', 'x0^3'])""",
        "hints": ["'다항 특성'을 영어로 붙여 쓴 이름이고, 차수는 `degree=` 인자입니다.", "빈칸은 `PolynomialFeatures`와 `degree=3`입니다."],
        "explain": "x=2는 [1, 2, 4, 8], x=3은 [1, 3, 9, 27]이 됩니다. 칸 이름도 `1, x0, x0^2, x0^3`으로 나옵니다. 차수를 2로 두면 x³ 칸이 빠집니다.",
        "wrong": ['import numpy as np\nfrom sklearn.preprocessing import PolynomialFeatures\n\npf = PolynomialFeatures(degree=2)\npoly_rows = pf.fit_transform(np.array([[2], [3]])).astype(int).tolist()\n'],
    },
    {
        "concept": """\
---
## 🔹 1차 vs 3차
다항 특성 → 선형회귀를 파이프라인으로 묶으면 차수만 바꿔 가며 모델을 만들 수 있습니다.

```python
cubic = make_pipeline(PolynomialFeatures(degree=3), LinearRegression())
cubic.fit(X_train, y_train)
```
평가는 RMSE(오차의 제곱 평균의 제곱근)로 합니다. y의 단위와 같아 '평균적으로 얼마나 빗나갔나'로 읽습니다.""",
        "title": "직선과 3차 곡선",
        "level": "하",
        "prompt": DESC
        + "\n- 데이터 만들기와 나누기(평가용 30%, `random_state=0`)는 되어 있다.\n- 1차(직선)와 3차 파이프라인을 학습해 평가용 RMSE를 소수 셋째 자리까지 반올림한 값을 `rmse1`, `rmse3`에 저장하시오. (빈칸 2개)",
        **mk(DATA + 'from sklearn.metrics import mean_squared_error\n\n\ndef rmse(model, X_, y_):\n    return round(float(np.sqrt(mean_squared_error(y_, model.predict(X_)))), 3)\n\n\nline = make_pipeline(PolynomialFeatures(degree=1), LinearRegression()).fit(X_train, y_train)\ncubic = make_pipeline(PolynomialFeatures(degree=«3»), LinearRegression()).fit(X_train, y_train)\nrmse1 = rmse(line, «X_test, y_test»)\nrmse3 = rmse(cubic, X_test, y_test)\n'),
        "check": """\
check("직선 RMSE", rmse1, 0.724)
check("3차 RMSE", rmse3, 0.403)""",
        "hints": ["차수 자리에 3, 오차는 평가용 X와 y로 잽니다.", "빈칸은 `3`과 `X_test, y_test`입니다."],
        "explain": "직선은 물결을 따라가지 못해 평가용 RMSE가 큽니다. 3차 곡선은 sin 한 주기 모양(올라갔다 내려갔다)을 그릴 수 있어 오차가 크게 줄었습니다. 학습용으로 RMSE를 재면 모델이 본 점에 대한 성적이라 숫자가 다르게 나옵니다.",
        "wrong": [DATA + 'from sklearn.metrics import mean_squared_error\n\n\ndef rmse(model, X_, y_):\n    return round(float(np.sqrt(mean_squared_error(y_, model.predict(X_)))), 3)\n\n\nline = make_pipeline(PolynomialFeatures(degree=1), LinearRegression()).fit(X_train, y_train)\ncubic = make_pipeline(PolynomialFeatures(degree=3), LinearRegression()).fit(X_train, y_train)\nrmse1 = rmse(line, X_train, y_train)\nrmse3 = rmse(cubic, X_train, y_train)\n'],
    },
    {
        "concept": """\
---
## 🔹 차수를 끝까지 올리면
차수를 올리면 곡선이 점점 유연해져 **학습용 점을 더 정확히 지나갑니다.** 학습용 오차는 차수가 오를수록 (거의) 늘 줄어듭니다. 하지만 너무 유연하면 점 사이에서 미친 듯이 출렁여, **처음 보는 점(평가용)**에서는 크게 빗나갑니다.

```
오차 ↑  평가용  ╲____╱‾‾   ← 다시 커짐: 과적합
        학습용  ╲_______    ← 계속 작아짐
        └─────────────→ 차수
```
그래서 차수는 **평가용(또는 교차검증) 오차가 가장 작은 곳**에서 고릅니다. 다만 이 수업의 평가용은 12개뿐이라 평가용 RMSE가 그림처럼 매끈하지 않고 차수마다 들쭉날쭉합니다.""",
        "title": "차수별 오차",
        "level": "중",
        "prompt": "- 차수 1~7마다 파이프라인을 학습해 학습용·평가용 RMSE를 `train_rmse`, `test_rmse` 목록에 담으시오. (빈칸 1개)\n- **평가용** RMSE가 가장 작은 차수를 `best_deg`에 저장하시오. (빈칸 1개)",
        **mk('degrees = list(range(1, 8))\ntrain_rmse, test_rmse = [], []\nfor d in degrees:\n    m = make_pipeline(PolynomialFeatures(degree=d), LinearRegression()).fit(X_train, y_train)\n    train_rmse.append(rmse(m, X_train, y_train))\n    test_rmse.append(rmse(m, «X_test, y_test»))\nbest_deg = degrees[int(np.argmin(«test_rmse»))]\n'),
        "check": """\
check("학습용 RMSE(1·3·7차)", [train_rmse[0], train_rmse[2], train_rmse[6]], [0.408, 0.213, 0.156])
check("평가용 RMSE(1·3·7차)", [test_rmse[0], test_rmse[2], test_rmse[6]], [0.724, 0.403, 1.178])
check("가장 좋은 차수", best_deg, 5)""",
        "hints": ["평가용 RMSE는 평가용으로 재고, 고를 때도 평가용 목록을 봅니다.", "빈칸은 `X_test, y_test`와 `test_rmse`입니다."],
        "explain": "학습용 RMSE는 6·7차에서 가장 작지만(0.156), 평가용 RMSE는 7차에서 1.178로 오히려 커졌습니다. 가장 좋은 차수는 5차(0.375)입니다. 그 사이 4차(0.564)가 3차(0.403)보다 나빠졌다가 5차에서 다시 좋아지는데, 평가용 12개로 잰 숫자라 들쭉날쭉한 것입니다. 학습용 목록으로 고르면 늘 높은 차수가 뽑혀 과적합 모델을 고르게 됩니다.",
        "wrong": ['degrees = list(range(1, 8))\ntrain_rmse, test_rmse = [], []\nfor d in degrees:\n    m = make_pipeline(PolynomialFeatures(degree=d), LinearRegression()).fit(X_train, y_train)\n    train_rmse.append(rmse(m, X_train, y_train))\n    test_rmse.append(rmse(m, X_test, y_test))\nbest_deg = degrees[int(np.argmin(train_rmse))]\n'],
    },
    {
        "concept": """\
---
## 🔹 그림으로 보는 과소적합·적당·과적합
0~1을 촘촘히 나눈 `grid`에서 차수별 예측을 선으로 그리면 차이가 확연합니다.

- 1차: 물결을 무시한 직선 → **과소적합**(너무 단순)
- 3차: 물결을 따라감 → 이미 꽤 좋음(평가용 RMSE로 가장 좋은 차수는 3번 문제에서 본 5차)
- 7차: 점마다 휘어지고 양 끝에서 튀어 나감 → **과적합**

```python
grid = np.linspace(0, 1, 200).reshape(-1, 1)
for d in [1, 3, 7]:
    m = make_pipeline(PolynomialFeatures(degree=d), LinearRegression()).fit(X_train, y_train)
    ax.plot(grid[:, 0], m.predict(grid), label=f"degree {d}")
```
평가용이 12개뿐이라 RMSE는 차수마다 들쭉날쭉합니다. 그래서 숫자 하나보다 그림의 모양(단순한가, 출렁이는가)을 함께 봅니다.

⚠️ 반복문 **안에서** 매번 새 모델을 만들어 학습해야 합니다. 바깥에서 한 번만 학습하면 세 선이 모두 같은 모델이 됩니다.""",
        "title": "세 곡선 그림",
        "level": "중",
        "prompt": "- `ax4`에 학습용 점을 산점도로 찍었다.\n- 차수 1, 3, 7마다 **반복문 안에서** 모델을 학습해 `grid`에서의 예측을 선으로 그리고, 이름표는 `degree 1`처럼 다시오. (빈칸 2개)\n- y축 범위는 −2~2로 고정한다.",
        **mk('import matplotlib.pyplot as plt\n\nfig4, ax4 = plt.subplots()\nax4.scatter(X_train[:, 0], y_train, color="black", s=12)\ngrid = np.linspace(0, 1, 200).reshape(-1, 1)\nfor d in [1, 3, 7]:\n    m = make_pipeline(PolynomialFeatures(degree=«d»), LinearRegression()).fit(X_train, y_train)\n    ax4.plot(grid[:, 0], «m.predict(grid)», label=f"degree {d}")\nax4.set_ylim(-2, 2)\nax4.legend()\n'),
        "check": """\
check("선 이름표", [ln.get_label() for ln in ax4.lines], ['degree 1', 'degree 3', 'degree 7'])
check("3차 곡선의 최댓값", round(float(ax4.lines[1].get_ydata().max()), 2), 0.89)
check("7차 곡선의 최댓값", round(float(ax4.lines[2].get_ydata().max()), 2), 1.02)""",
        "hints": ["차수 자리에는 반복 변수, 선의 y값은 그 모델의 grid 예측입니다.", "빈칸은 `d`와 `m.predict(grid)`입니다."],
        "explain": "1차는 비스듬한 직선, 3차는 물결 하나를 부드럽게 그리고, 7차는 점 사이에서 출렁이다 왼쪽 끝(학습용 점이 없는 x=0 근처)에서 −3 아래로 곤두박질칩니다(그래서 y축을 −2~2로 잘랐습니다). 차수 자리에 3을 고정하면 세 선이 모두 3차 곡선이 됩니다.",
        "wrong": ['import matplotlib.pyplot as plt\n\nfig4, ax4 = plt.subplots()\nax4.scatter(X_train[:, 0], y_train, color="black", s=12)\ngrid = np.linspace(0, 1, 200).reshape(-1, 1)\nfor d in [1, 3, 7]:\n    m = make_pipeline(PolynomialFeatures(degree=3), LinearRegression()).fit(X_train, y_train)\n    ax4.plot(grid[:, 0], m.predict(grid), label=f"degree {d}")\nax4.set_ylim(-2, 2)\nax4.legend()\n'],
    },
]
