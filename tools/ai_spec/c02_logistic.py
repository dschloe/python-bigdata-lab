"""분류 2: 로지스틱 회귀 (창작 문제, 가상 자료)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _aidata import ML_NOTE, coupon, mk  # noqa: E402

SLUG = "c02_logistic"
TITLE = "2. 로지스틱 회귀: 확률로 답하기"
INTRO = f"""\
**목표:** 시그모이드 함수로 점수를 확률로 바꾸는 원리를 손으로 확인하고, `LogisticRegression`의 확률 예측·계수·임계값을 다룹니다.
{ML_NOTE}

**예상 시간:** 35분 · 처음 한 번 scikit-learn·scipy·pandas 약 22MB를 받아요"""


def generate(outdir):
    coupon(outdir)


DESC = "제공된 데이터(coupon.csv)는 가상의 카페 앱 회원 600명의 `방문횟수`·`최근방문`(일)·`평균결제`(천 원)·`앱알림`(1/0)과 쿠폰 사용 여부 `쿠폰사용`(1/0)이다."
SPLIT = (
    'import numpy as np\nimport pandas as pd\nfrom sklearn.model_selection import train_test_split\n\n'
    'df = pd.read_csv("data/coupon.csv")\nX = df.drop(columns=["회원ID", "쿠폰사용"])\ny = df["쿠폰사용"]\n'
    'X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, stratify=y, random_state=42)\n'
)

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 시그모이드: 어떤 점수든 0과 1 사이로
로지스틱 회귀는 먼저 특성들로 **점수** z를 계산합니다(방문이 많으면 +, 오래 안 왔으면 − 하는 식의 가중합). 점수는 −∞부터 +∞까지 아무 값이나 될 수 있지만 확률은 0과 1 사이여야 하죠. 그 다리를 놓는 것이 **시그모이드** 함수입니다.

```
확률 1 ┤                ___-----
       │             _/
   0.5 ┤-----------●          ← 점수 0이면 반반
       │      __/
     0 ┤-----´
       └──────┼──────────── 점수 z
             0
```
말로 하면 "점수가 0이면 0.5, 점수가 클수록 1에, 작을수록 0에 가까워진다"입니다. 식으로는 `1 / (1 + e^(−z))`이고, numpy로는 `1 / (1 + np.exp(-z))`입니다.""",
        "title": "시그모이드 손으로 계산",
        "level": "하",
        "prompt": "- 점수 `z`를 확률로 바꾸는 함수 `sigmoid(z)`를 완성하시오. (빈칸 1개)\n- 점수 −2, 0, 2의 확률을 소수 셋째 자리까지 반올림한 목록을 `probs`에 저장하시오.",
        **mk('import numpy as np\n\n\ndef sigmoid(z):\n    return 1 / (1 + np.exp(«-z»))\n\n\nprobs = [round(float(sigmoid(z)), 3) for z in (-2, 0, 2)]\n'),
        "check": """\
check("시그모이드(-2, 0, 2)", probs, [0.119, 0.5, 0.881])""",
        "hints": ["점수가 클수록 확률이 1에 가까워지려면 지수 안의 부호가 어떻게 되어야 할까요?", "빈칸은 `-z`입니다."],
        "explain": "점수 0은 정확히 0.5, 2는 약 0.88, −2는 약 0.12입니다. 0.5를 기준으로 좌우가 대칭(0.119 + 0.881 = 1)인 것도 확인해 보세요. 부호를 빼먹으면 점수가 클수록 확률이 작아지는 거꾸로 된 곡선이 됩니다.",
        "wrong": ['import numpy as np\n\n\ndef sigmoid(z):\n    return 1 / (1 + np.exp(z))\n\n\nprobs = [round(float(sigmoid(z)), 3) for z in (-2, 0, 2)]\n'],
    },
    {
        "concept": """\
---
## 🔹 `LogisticRegression` 학습
scikit-learn의 로지스틱 회귀는 학습용 데이터에서 '점수를 만드는 가중치'를 찾아 줍니다. 쓰는 법은 KNN과 똑같습니다.

```python
from sklearn.linear_model import LogisticRegression
model = LogisticRegression(max_iter=1000)   # 반복 횟수를 넉넉히
model.fit(X_train, y_train)
model.score(X_test, y_test)                  # 평가용 정확도
```
`max_iter`는 가중치를 찾는 반복 계산의 최대 횟수입니다. 너무 작으면 '아직 다 못 찾았다'는 경고가 납니다.""",
        "title": "로지스틱 회귀 학습",
        "level": "하",
        "prompt": DESC
        + "\n- 데이터 읽기와 나누기(평가용 25%, `stratify=y`, `random_state=42`)는 되어 있다.\n- `max_iter=1000`인 로지스틱 회귀 `model`을 학습용으로 학습하고 (빈칸 2개)\n- 평가용 정확도를 소수 셋째 자리까지 반올림해 `acc`에 저장하시오.",
        **mk(SPLIT + 'from sklearn.linear_model import «LogisticRegression»\n\nmodel = LogisticRegression(max_iter=1000)\nmodel.«fit»(X_train, y_train)\nacc = round(model.score(X_test, y_test), 3)\n'),
        "check": """\
check("평가용 정확도", acc, 0.733)""",
        "hints": ["모델 이름은 '로지스틱 회귀'를 그대로 영어로 붙여 쓴 것입니다.", "빈칸은 `LogisticRegression`과 `fit`입니다."],
        "explain": "로지스틱 회귀는 1수업의 KNN(0.667)보다 높은 정확도를 냅니다. 이 데이터는 '방문이 많을수록, 최근일수록 쿠폰을 쓴다'처럼 한 방향으로 움직이는 관계라서 가중합으로 잘 표현됩니다.",
        "wrong": [SPLIT + 'from sklearn.linear_model import LogisticRegression\n\nmodel = LogisticRegression(max_iter=1000)\nmodel.fit(X_train, y_train)\nacc = round(model.score(X_train, y_train), 3)\n'],
    },
    {
        "concept": """\
---
## 🔹 `predict_proba`: 답 대신 확률
`predict`는 0/1만 알려주지만 `predict_proba`는 **각 답일 확률**을 줍니다. 결과는 회원마다 한 줄, 칸은 답 순서(0, 1)대로입니다.

```python
p = model.predict_proba(X_test)
p[:3]
# [[0.81, 0.19],    ← 0일 확률, 1일 확률 (합은 1)
#  [0.35, 0.65],
#  ...]
p[:, 1]             # '쿠폰을 쓸 확률'만 뽑기
```
`predict`는 이 확률이 0.5 이상이면 1이라고 말하는 것과 같습니다.""",
        "title": "확률 예측",
        "level": "중",
        "prompt": "- 평가용 회원들이 **쿠폰을 쓸(1)** 확률만 뽑아 `proba`에 저장하시오. (빈칸 2개)\n- `proba`가 0.5 이상인 회원을 1로 바꾼 결과가 `model.predict(X_test)`와 모두 같은지 `same`(True/False)에 저장하시오.",
        **mk('proba = model.«predict_proba»(X_test)«[:, 1]»\nsame = bool(((proba >= 0.5).astype(int) == model.predict(X_test)).all())\n'),
        "check": """\
check("처음 세 명의 확률", [round(float(v), 3) for v in proba[:3]], [0.046, 0.518, 0.066])
check("확률 0.5 기준 = predict", same, True)""",
        "hints": ["확률을 주는 메서드는 `predict` 뒤에 '확률(probability)'을 줄여 붙입니다. 1일 확률은 두 번째 칸입니다.", "빈칸은 `predict_proba`와 `[:, 1]`입니다."],
        "explain": "`predict_proba`의 두 번째 칸이 1(쿠폰 사용)일 확률입니다. 첫 번째 칸 `[:, 0]`을 쓰면 '안 쓸 확률'이라 해석이 정반대가 됩니다. 확률 0.5를 기준으로 자르면 `predict`와 똑같아진다는 것도 확인했습니다.",
        "wrong": ['proba = model.predict_proba(X_test)[:, 0]\nsame = bool(((proba >= 0.5).astype(int) == model.predict(X_test)).all())\n'],
    },
    {
        "concept": """\
---
## 🔹 계수 읽기: 어느 쪽으로, 얼마나
학습된 가중치는 `model.coef_[0]`(특성마다 하나)과 `model.intercept_`(절편)에 있습니다.

- 계수가 **+**면 그 값이 클수록 1일 확률이 올라가고, **−**면 내려갑니다.
- 크기 해석은 '오즈(odds)'로 합니다. 오즈 = 확률 / (1 − 확률), 예를 들어 확률 0.8이면 오즈 4(4 대 1). 특성이 1 늘면 오즈가 **`e^계수`배**가 됩니다.

```python
coef = dict(zip(X.columns, model.coef_[0]))
np.exp(coef["앱알림"])    # 알림을 받으면 오즈가 몇 배?
```
주의: 칸마다 단위가 달라(일, 천 원, 회) 계수의 크기끼리 바로 비교하면 안 됩니다. 비교하려면 3수업의 스케일링이 필요합니다.""",
        "title": "계수와 오즈비",
        "level": "중",
        "prompt": "- 특성 이름과 계수를 짝지은 사전 `coef`를 만드시오. (빈칸 1개)\n- 계수가 음수인 특성 이름을 목록 `neg`에 담으시오.\n- 앱 알림을 받을 때 오즈가 몇 배가 되는지 소수 둘째 자리까지 반올림해 `odds_push`에 저장하시오. (빈칸 1개)",
        **mk('coef = dict(zip(X.columns, model.«coef_»[0]))\nneg = [name for name, c in coef.items() if c < 0]\nodds_push = round(float(np.«exp»(coef["앱알림"])), 2)\n'),
        "check": """\
check("계수가 음수인 특성", neg, ['최근방문'])
check("앱알림 오즈비", odds_push, 1.68)""",
        "hints": ["학습된 가중치 속성은 `coef_`이고, 계수를 '몇 배'로 바꾸려면 지수함수를 씁니다.", "빈칸은 `coef_`와 `exp`입니다."],
        "explain": "`최근방문`만 음수입니다: 마지막 방문 뒤 오래 지날수록 쿠폰을 덜 씁니다. 앱 알림 계수를 `e^계수`로 바꾸면 약 1.7, 즉 알림을 받는 회원은 다른 조건이 같을 때 쿠폰을 쓸 오즈가 1.7배쯤입니다. 계수 값을 그대로 '몇 배'라고 읽거나 `np.log`를 쓰면 틀립니다.",
        "wrong": ['coef = dict(zip(X.columns, model.coef_[0]))\nneg = [name for name, c in coef.items() if c < 0]\nodds_push = round(float(np.log(abs(coef["앱알림"]))), 2)\n'],
    },
    {
        "concept": """\
---
## 🔹 임계값: 0.5만 정답은 아니다
쿠폰 문자를 보내는 비용이 아주 싸다면, 쓸 확률이 30%만 넘어도 보내는 편이 이득일 수 있습니다. 이때는 기준(임계값)을 0.5에서 0.3으로 낮춥니다.

```python
pred_03 = (proba >= 0.3).astype(int)    # True/False → 1/0
pred_03.sum()                           # 1로 예측한 사람 수
```
임계값을 낮추면 1로 예측하는 사람이 늘어 **놓치는 사람은 줄지만 헛짚는 사람은 늘어납니다.** 이 줄다리기는 6수업(정밀도·재현율)과 8수업(ROC)에서 숫자로 다룹니다.""",
        "title": "임계값 바꾸기",
        "level": "중",
        "prompt": "- 쓸 확률 `proba`가 **0.3 이상**이면 1로 예측한 배열을 `pred_03`에 저장하시오. (빈칸 1개)\n- 0.5 기준과 0.3 기준에서 1로 예측한 사람 수를 각각 `n_05`, `n_03`에 정수로 저장하시오. (빈칸 1개)",
        **mk('pred_03 = (proba >= «0.3»).astype(int)\nn_05 = int(model.predict(X_test).sum())\nn_03 = int(pred_03.«sum»())\n'),
        "check": """\
check("0.5 기준 1 예측 수", n_05, 61)
check("0.3 기준 1 예측 수", n_03, 88)""",
        "hints": ["기준값 자리에 0.3을 넣고, 1의 개수는 0/1 배열을 더하면 됩니다.", "빈칸은 `0.3`과 `sum`입니다."],
        "explain": "기준을 0.5에서 0.3으로 낮추자 1로 예측한 사람이 크게 늘었습니다. 기준은 모델이 아니라 **결정의 비용**으로 정합니다. 쿠폰 문자처럼 헛짚는 비용이 작으면 낮게, 잘못된 경보의 비용이 크면 높게 잡습니다.",
        "wrong": ['pred_03 = model.predict(X_test)\nn_05 = int(model.predict(X_test).sum())\nn_03 = int(pred_03.sum())\n'],
    },
]
