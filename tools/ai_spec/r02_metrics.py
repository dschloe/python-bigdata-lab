"""회귀 예측 2: 평가지표 (창작 문제, 가상 자료)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _aidata import ML_NOTE, mk, rent  # noqa: E402

SLUG = "r02_metrics"
TITLE = "2. 얼마나 틀렸나: MAE·RMSE·R²"
INTRO = f"""\
**목표:** 회귀 모델의 오차를 MAE·RMSE·R²로 재고, 각각을 손으로 계산해 scikit-learn 함수와 맞춰 본 뒤, '평균으로 찍기' 기준선과 잔차 그림으로 모델을 점검합니다.
{ML_NOTE}

**예상 시간:** 35분 · 처음 한 번 scikit-learn·scipy·pandas·matplotlib 약 27MB를 받아요"""


def generate(outdir):
    rent(outdir)


DESC = "제공된 데이터(rent.csv)는 가상의 월세 매물 500건이다. 면적 한 칸으로 월세를 예측하는 `LinearRegression` 모델 `lr`(평가용 25%, `random_state=42`)과 평가용 예측 `pred`가 준비되어 있다."
HEAD = (
    'import numpy as np\nimport pandas as pd\nfrom sklearn.linear_model import LinearRegression\nfrom sklearn.model_selection import train_test_split\n\n'
    'rent = pd.read_csv("data/rent.csv")\nX = rent[["면적"]]\ny = rent["월세"]\n'
    'X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)\n'
    'lr = LinearRegression().fit(X_train, y_train)\npred = lr.predict(X_test)\n'
)

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 MAE: 평균적으로 몇 만 원 틀렸나
**MAE**(평균 절대 오차) = 오차의 **절댓값**을 평균한 것. 단위가 월세와 같아(만 원) 가장 읽기 쉽습니다.

| 매물 | 실제 | 예측 | 오차 | \\|오차\\| |
|---|---|---|---|---|
| A | 60 | 55 | +5 | 5 |
| B | 50 | 58 | −8 | 8 |
| C | 70 | 70 | 0 | 0 |

MAE = (5 + 8 + 0) / 3 ≈ 4.3만 원. 절댓값 없이 평균하면 (+5 − 8 + 0)/3 = −1로, **+와 −가 서로 지워져** 실제보다 훨씬 잘 맞힌 것처럼 보입니다.

```python
from sklearn.metrics import mean_absolute_error
mean_absolute_error(y_test, pred)
```""",
        "title": "MAE",
        "level": "하",
        "prompt": DESC
        + "\n- 오차의 절댓값을 평균해 MAE를 직접 계산하고 소수 둘째 자리까지 반올림해 `mae`에 저장하시오. (빈칸 1개)\n- `mean_absolute_error`로 같은 값이 나오는지 `same`에 True/False로 저장하시오. (빈칸 1개)",
        **mk(HEAD + 'from sklearn.metrics import mean_absolute_error\n\nmae = round(float(np.«abs»(y_test - pred).mean()), 2)\nsame = mae == round(«mean_absolute_error»(y_test, pred), 2)\n'),
        "check": """\
check("MAE", mae, 9.27)
check("함수 값과 같은가", same, True)""",
        "hints": ["부호를 없애는 numpy 함수와 '평균 절대 오차' 함수입니다.", "빈칸은 `abs`와 `mean_absolute_error`입니다."],
        "explain": "면적 하나만 쓴 직선은 평균 9만 원쯤 틀립니다. 절댓값 없이 평균하면 0 근처가 나와 '거의 안 틀린다'고 착각하게 됩니다.",
        "wrong": [HEAD + 'from sklearn.metrics import mean_absolute_error\n\nmae = round(float((y_test - pred).mean()), 2)\nsame = mae == round(mean_absolute_error(y_test, pred), 2)\n'],
    },
    {
        "concept": """\
---
## 🔹 RMSE: 큰 실수에 더 무거운 벌점
**RMSE**(평균 제곱근 오차)는 오차를 **제곱해 평균한 뒤 다시 제곱근**을 씌웁니다.

- 제곱하므로 10만 원 틀린 한 건이 1만 원씩 틀린 열 건보다 훨씬 크게 잡힙니다. 큰 실수를 싫어할 때 씁니다.
- 마지막에 제곱근을 씌워 단위를 다시 만 원으로 돌립니다. 제곱근을 빼먹은 것이 MSE(단위: 만 원²)입니다.
- 늘 RMSE ≥ MAE이고, 둘의 차이가 크면 큰 실수가 몇 건 섞여 있다는 신호입니다.

```python
from sklearn.metrics import mean_squared_error
np.sqrt(mean_squared_error(y_test, pred))
```""",
        "title": "RMSE",
        "level": "하",
        "prompt": "- `mean_squared_error`에 제곱근을 씌워 RMSE를 구하고 소수 둘째 자리까지 반올림해 `rmse`에 저장하시오. (빈칸 1개)\n- `rmse`가 `mae`보다 큰지 `bigger`에 저장하시오.",
        **mk('from sklearn.metrics import mean_squared_error\n\nrmse = round(float(np.«sqrt»(mean_squared_error(y_test, pred))), 2)\nbigger = rmse > mae\n'),
        "check": """\
check("RMSE", rmse, 11.55)
check("RMSE > MAE", bigger, True)""",
        "hints": ["제곱한 단위를 되돌리는 함수입니다.", "빈칸은 `sqrt`입니다."],
        "explain": "RMSE가 MAE보다 조금 큽니다. 제곱근을 빼먹으면 MSE(약 133)가 나오는데, 단위가 '만 원의 제곱'이라 월세와 비교할 수 없습니다.",
        "wrong": ['from sklearn.metrics import mean_squared_error\n\nrmse = round(float(mean_squared_error(y_test, pred)), 2)\nbigger = rmse > mae\n'],
    },
    {
        "concept": """\
---
## 🔹 기준선: 평균으로 찍으면?
분류에서 '가장 흔한 답'이 기준선이었듯, 회귀의 기준선은 **학습용 평균을 모두에게 말하기**입니다. 모델의 MAE가 이보다 작아야 면적이 쓸모 있었다는 뜻입니다.

```python
base = np.full(len(y_test), y_train.mean())   # 학습용 평균으로 채운 배열
```
⚠️ 기준선도 **학습용**에서 만듭니다. 평가용 평균을 쓰면 평가용 답을 미리 본 셈입니다.""",
        "title": "평균 기준선",
        "level": "중",
        "prompt": "- 평가용 개수만큼 **학습용 평균**을 채운 예측 `base`를 만드시오. (빈칸 1개)\n- 기준선의 MAE를 소수 둘째 자리까지 반올림해 `base_mae`에 저장하시오.\n- 모델 MAE가 기준선보다 몇 % 줄었는지 소수 첫째 자리까지 반올림해 `gain`에 저장하시오. (빈칸 1개)",
        **mk('base = np.full(len(y_test), «y_train».mean())\nbase_mae = round(mean_absolute_error(y_test, base), 2)\ngain = round(float((base_mae - mae) / «base_mae» * 100), 1)\n'),
        "check": """\
check("기준선 예측값", round(float(base[0]), 2), 65.28)
check("기준선 MAE", base_mae, 16.09)
check("줄어든 비율(%)", gain, 42.4)""",
        "hints": ["기준선은 학습용 답의 평균이고, 줄어든 비율은 기준선 대비로 계산합니다.", "빈칸은 `y_train`과 `base_mae`입니다."],
        "explain": "평균으로 찍으면 약 16만 원 틀리는데, 면적 직선은 9만 원대로 줄였습니다(약 42% 감소). 평가용 평균으로 기준선을 만들면 평가용 답을 미리 본 셈이라 규칙 위반입니다. 이 데이터에서는 두 평균(학습용 65.28, 평가용 65.84)이 비슷해 결과가 거의 같지만(기준선 MAE 16.09, 개선 42.4%), 맞는 값이 나왔다고 해서 방법이 맞는 것은 아닙니다.",
        "wrong": ['base = np.full(len(y_test), y_test.mean())\nbase_mae = round(mean_absolute_error(y_test, base), 2)\ngain = round(float((base_mae - mae) / base_mae * 100), 1)\n'],
    },
    {
        "concept": """\
---
## 🔹 R²: 평균보다 얼마나 나은가
R²(결정계수)는 '평균으로 찍었을 때의 제곱 오차 합' 중에서 **모델이 줄인 몫**입니다.

R² = 1 − (모델의 제곱 오차 합) / (평균으로 찍었을 때의 제곱 오차 합)

- 1이면 완벽, 0이면 평균으로 찍은 것과 같음, **음수면 평균보다도 못함**
- R²의 기준은 정의상 **평가용 자신의 평균**입니다. 앞 문제의 기준선(학습용 평균)과 다르다는 점에 주의하세요.
- 단위가 없어 데이터끼리 비교하기 좋지만, '몇 만 원 틀리나'는 말해 주지 않습니다. 그래서 RMSE·MAE와 함께 봅니다.

```python
from sklearn.metrics import r2_score
r2_score(y_test, pred)        # 인자 순서: (실제, 예측)
```""",
        "title": "R² 손계산",
        "level": "중",
        "prompt": "- 모델의 제곱 오차 합 `sse`와, 평가용 평균으로 찍었을 때의 제곱 오차 합 `sst`를 구했다.\n- R²를 직접 계산해 소수 셋째 자리까지 반올림한 값을 `r2`에 저장하시오. (빈칸 1개)\n- `r2_score`와 같은지 `same_r2`에 저장하시오. (빈칸 1개)",
        **mk('from sklearn.metrics import r2_score\n\nsse = ((y_test - pred) ** 2).sum()\nsst = ((y_test - y_test.mean()) ** 2).sum()\nr2 = round(float(«1 - sse / sst»), 3)\nsame_r2 = r2 == round(r2_score(«y_test, pred»), 3)\n'),
        "check": """\
check("R²", r2, 0.624)
check("r2_score와 같은가", same_r2, True)""",
        "hints": ["1에서 '모델 오차 ÷ 평균 오차'를 뺍니다. 함수에는 (실제, 예측) 순서로 넣습니다.", "빈칸은 `1 - sse / sst`와 `y_test, pred`입니다."],
        "explain": "R²가 0.62쯤이니 면적 하나로 월세 변동의 약 62%를 설명합니다. 1을 빼먹고 `sse / sst`만 쓰면 '설명하지 못한 몫'이 나옵니다. `r2_score`의 인자를 뒤바꾸면 다른 값이 나오니 순서도 지켜야 합니다.",
        "wrong": ['from sklearn.metrics import r2_score\n\nsse = ((y_test - pred) ** 2).sum()\nsst = ((y_test - y_test.mean()) ** 2).sum()\nr2 = round(float(sse / sst), 3)\nsame_r2 = r2 == round(r2_score(y_test, pred), 3)\n'],
    },
    {
        "concept": """\
---
## 🔹 잔차 그림: 숫자가 놓치는 것
x축에 **예측값**, y축에 **잔차**를 찍고 0에 가로선을 긋습니다. 좋은 모델이면 점들이 0선 위아래로 **아무 무늬 없이** 흩어집니다. 곡선 모양이나 깔때기 모양이 보이면 모델이 놓친 구조가 있다는 뜻입니다.

```python
fig, ax = plt.subplots()
ax.scatter(pred, y_test - pred, alpha=0.5)
ax.axhline(0, color="gray")
ax.set_xlabel("predicted"); ax.set_ylabel("residual")
```""",
        "title": "잔차 그림",
        "level": "중",
        "prompt": "- `ax5`에 x는 **예측값** `pred`, y는 잔차 `y_test - pred`인 산점도를 그리시오. (빈칸 1개)\n- 0 높이에 가로선을 긋고 (빈칸 1개), x축 이름 `\"predicted\"`, y축 이름 `\"residual\"`을 다시오.",
        **mk('import matplotlib.pyplot as plt\n\nfig5, ax5 = plt.subplots()\nax5.scatter(«pred», y_test - pred, alpha=0.5)\nax5.«axhline»(0, color="gray")\nax5.set_xlabel("predicted")\nax5.set_ylabel("residual")\n'),
        "check": """\
check("점 개수", len(ax5.collections[0].get_offsets()), 125)
check("점의 x 범위(반올림)", [round(float(v), 1) for v in (ax5.collections[0].get_offsets()[:, 0].min(), ax5.collections[0].get_offsets()[:, 0].max())], [44.8, 102.2])
check("가로선 높이", float(ax5.lines[0].get_ydata()[0]), 0.0)
check("축 이름", (ax5.get_xlabel(), ax5.get_ylabel()), ('predicted', 'residual'))""",
        "hints": ["x축은 실제값이 아니라 모델의 예측값입니다. 가로선은 `ax` + `h`(horizontal) + `line`.", "빈칸은 `pred`와 `axhline`입니다."],
        "explain": "점들이 0선 위아래로 퍼져 있지만 위쪽(예측보다 비싼 집)으로 길게 튄 점들이 보입니다. 면적만으로는 '좋은 동네·오피스텔' 같은 사정을 모르기 때문입니다. x축에 실제값 `y_test`를 넣으면 잔차와 실제값이 서로 얽혀 늘 비스듬한 무늬가 생겨 오해하기 쉽습니다.",
        "wrong": ['import matplotlib.pyplot as plt\n\nfig5, ax5 = plt.subplots()\nax5.scatter(y_test, y_test - pred, alpha=0.5)\nax5.axhline(0, color="gray")\nax5.set_xlabel("predicted")\nax5.set_ylabel("residual")\n'],
    },
]
