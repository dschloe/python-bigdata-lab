"""회귀 예측 5: 릿지와 라쏘 (창작 문제, scikit-learn 내장 데이터)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _aidata import ML_NOTE, mk  # noqa: E402

SLUG = "r05_regularization"
TITLE = "5. 규제: 릿지와 라쏘"
INTRO = f"""\
**목표:** 계수가 커지는 것에 벌점을 주는 규제의 원리를 이해하고, 릿지(계수를 고르게 줄임)와 라쏘(일부를 0으로 만듦)를 `alpha`를 바꿔 가며 비교하고, 라쏘 경로를 그림으로 봅니다.
{ML_NOTE}

**예상 시간:** 40분 · 처음 한 번 scikit-learn·scipy·pandas·matplotlib 약 27MB를 받아요"""

DESC = "scikit-learn에 들어 있는 당뇨병 진행 자료(`load_diabetes`)를 쓴다. 환자 442명의 나이·성별·BMI·혈압과 혈액 검사 6가지(s1~s6), 그리고 1년 뒤 병의 진행 정도(숫자)가 있다. 규제의 효과를 보려고 **학습용을 일부러 작게**(88명, 평가용 80%) 잡았다."
HEAD = (
    'import numpy as np\nimport pandas as pd\nfrom sklearn.datasets import load_diabetes\nfrom sklearn.linear_model import Lasso, LinearRegression, Ridge\n'
    'from sklearn.model_selection import train_test_split\nfrom sklearn.pipeline import make_pipeline\nfrom sklearn.preprocessing import StandardScaler\n\n'
    'X, y = load_diabetes(return_X_y=True, as_frame=True)\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.8, random_state=1)\n'
)

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 규제: 계수에 벌점 주기
보통의 선형회귀는 '제곱 오차 합'만 줄입니다. 특성이 많고 데이터가 적으면 계수들이 서로 엇갈리며 크게 부풀어(비슷한 두 칸 중 한쪽은 큰 +, 다른 쪽은 큰 −를 받는 식) 학습용에만 꼭 맞는 모델이 되기 쉽습니다. 이 수업의 자료를 표준화해 보통 회귀로 학습하면 계수가 가장 큰 칸은 s5(39.8)이고, s2는 −17.0입니다. 이 숫자들이 릿지에서 어떻게 바뀌는지 봅니다.

**릿지(Ridge)**는 줄일 대상에 벌점을 더합니다.

> 제곱 오차 합 + alpha × (계수들의 제곱 합)

계수를 크게 쓰려면 그만큼 오차를 많이 줄여야 하니, 꼭 필요하지 않은 계수는 0 쪽으로 움츠러듭니다. `alpha`가 클수록 벌점이 세집니다.

⚠️ 벌점은 계수의 크기에 매기므로, 칸마다 단위가 다르면 불공평합니다(단위가 작은 칸은 계수가 커야 하니 벌점을 더 받음). 그래서 규제 모델 앞에는 **표준화**를 붙입니다.""",
        "title": "보통 회귀 vs 릿지",
        "level": "하",
        "prompt": DESC
        + "\n- 나누기(평가용 80%, `random_state=1`)는 되어 있다.\n- 표준화 → 선형회귀 `ols`와 표준화 → 릿지(`alpha=10`) `ridge`를 학습하시오. (빈칸 2개)\n- 두 모델의 계수 절댓값 합을 소수 첫째 자리까지 반올림해 `size_ols`, `size_ridge`에 저장하시오.",
        **mk(HEAD + 'ols = make_pipeline(StandardScaler(), LinearRegression()).fit(X_train, y_train)\nridge = make_pipeline(StandardScaler(), «Ridge»(«alpha=10»)).fit(X_train, y_train)\nsize_ols = round(float(np.abs(ols[-1].coef_).sum()), 1)\nsize_ridge = round(float(np.abs(ridge[-1].coef_).sum()), 1)\n'),
        "check": """\
check("보통 회귀 계수 크기", size_ols, 142.5)
check("릿지 계수 크기", size_ridge, 122.6)""",
        "hints": ["릿지 모델 이름과 벌점 세기 인자입니다. 파이프라인의 마지막 단계는 `pipe[-1]`로 꺼냅니다.", "빈칸은 `Ridge`와 `alpha=10`입니다."],
        "explain": "릿지의 계수 절댓값 합이 보통 회귀보다 작습니다. 특히 서로 비슷한 혈액 검사 칸 s2의 계수가 −17.0에서 −10.6으로 크게 줄어듭니다. 학습용 88명에만 맞춰 부풀었던 계수가 얌전해진 것입니다. `alpha`를 주지 않으면 기본값 1이라 효과가 약합니다.",
        "wrong": [HEAD + 'ols = make_pipeline(StandardScaler(), LinearRegression()).fit(X_train, y_train)\nridge = make_pipeline(StandardScaler(), Ridge()).fit(X_train, y_train)\nsize_ols = round(float(np.abs(ols[-1].coef_).sum()), 1)\nsize_ridge = round(float(np.abs(ridge[-1].coef_).sum()), 1)\n'],
    },
    {
        "concept": """\
---
## 🔹 alpha를 키우면
`alpha`를 0에 가깝게 두면 보통 회귀와 같고, 아주 크게 두면 모든 계수가 0 근처로 눌려 '평균으로 찍기'에 가까워집니다. 그 사이 어딘가가 적당한 세기입니다.

```python
for a in [0.1, 1, 10, 100, 1000]:
    m = make_pipeline(StandardScaler(), Ridge(alpha=a)).fit(X_train, y_train)
    np.sqrt((m[-1].coef_ ** 2).sum())    # 계수 벡터의 길이
```
릿지는 계수를 **고르게 줄일 뿐 정확히 0으로 만들지는 않습니다.**""",
        "title": "alpha와 계수 크기",
        "level": "중",
        "prompt": "- alpha `[0.1, 1, 10, 100, 1000]`마다 표준화 → **릿지**를 학습해 계수 벡터의 길이(제곱합의 제곱근)를 소수 첫째 자리까지 `norms`에 담으시오. (빈칸 2개)\n- 가장 큰 alpha에서 정확히 0인 계수 수를 `zeros_ridge`에 저장하시오.",
        **mk('alphas = [0.1, 1, 10, 100, 1000]\nnorms = []\nfor a in alphas:\n    m = make_pipeline(StandardScaler(), «Ridge(alpha=a)»).fit(X_train, y_train)\n    norms.append(round(float(np.sqrt((m[-1].coef_ ** «2»).sum())), 1))\nzeros_ridge = int((m[-1].coef_ == 0).sum())\n'),
        "check": """\
check("계수 길이", norms, [56.1, 55.2, 49.2, 27.8, 7.5])
check("릿지에서 0인 계수", zeros_ridge, 0)""",
        "hints": ["반복 변수 `a`를 벌점 세기로 넣은 릿지이고, 길이는 제곱합의 제곱근입니다.", "빈칸은 `Ridge(alpha=a)`와 `2`입니다."],
        "explain": "alpha가 커질수록 계수 길이가 꾸준히 줄어 1000에서는 크게 작아집니다. 그래도 0이 된 계수는 하나도 없습니다. 이것이 다음 문제의 라쏘와 다른 점입니다.",
        "wrong": ['alphas = [0.1, 1, 10, 100, 1000]\nnorms = []\nfor a in alphas:\n    m = make_pipeline(StandardScaler(), Lasso(alpha=a)).fit(X_train, y_train)\n    norms.append(round(float(np.sqrt((m[-1].coef_ ** 2).sum())), 1))\nzeros_ridge = int((m[-1].coef_ == 0).sum())\n'],
    },
    {
        "concept": """\
---
## 🔹 라쏘: 아예 0으로 만드는 규제
**라쏘(Lasso)**는 벌점을 제곱 대신 **절댓값**으로 매깁니다.

> 제곱 오차 합 + alpha × (계수들의 절댓값 합)

(scikit-learn의 라쏘는 오차 쪽을 표본 수로 나눠 `1/(2n) × 제곱 오차 합`으로 쓰므로, 릿지와 같은 alpha 숫자라도 벌점의 세기가 다릅니다. 두 모델의 alpha를 숫자끼리 비교하지 마세요.)

이 작은 차이 때문에, 도움이 적은 칸의 계수는 0 근처에서 멈추지 않고 **정확히 0**이 됩니다. 결과적으로 라쏘는 '쓸 칸을 고르는' 일(특성 선택)까지 해 줍니다.

```python
lasso = make_pipeline(StandardScaler(), Lasso(alpha=1.0)).fit(X_train, y_train)
coef = pd.Series(lasso[-1].coef_, index=X.columns)
coef[coef != 0].index.tolist()     # 살아남은 칸
```""",
        "title": "라쏘가 고른 칸",
        "level": "중",
        "prompt": "- 표준화 → 라쏘(`alpha=1.0`) `lasso`를 학습하시오. (빈칸 1개)\n- 계수가 0인 칸 수를 `n_zero`에, 0이 아닌 칸 이름 목록을 `kept`에 저장하시오. (빈칸 1개)",
        **mk('lasso = make_pipeline(StandardScaler(), «Lasso»(alpha=1.0)).fit(X_train, y_train)\ncoef = pd.Series(lasso[-1].coef_, index=X.columns)\nn_zero = int((coef == 0).sum())\nkept = coef[coef «!=» 0].index.tolist()\n'),
        "check": """\
check("0이 된 계수 수", n_zero, 1)
check("살아남은 칸", kept, ['age', 'sex', 'bmi', 'bp', 's2', 's3', 's4', 's5', 's6'])""",
        "hints": ["절댓값 벌점 회귀의 이름이고, 살아남은 칸은 계수가 0이 **아닌** 칸입니다.", "빈칸은 `Lasso`와 `!=`입니다."],
        "explain": "alpha=1의 라쏘는 s1 한 칸의 계수를 정확히 0으로 만들었습니다. s1은 s2와 거의 같은 정보를 담고 있어서, 둘 중 하나만 남겨도 충분하다고 판단한 것입니다. 같은 자리에 릿지를 쓰면 0인 계수가 하나도 없어 '고르기'가 일어나지 않습니다.",
        "wrong": ['lasso = make_pipeline(StandardScaler(), Ridge(alpha=1.0)).fit(X_train, y_train)\ncoef = pd.Series(lasso[-1].coef_, index=X.columns)\nn_zero = int((coef == 0).sum())\nkept = coef[coef != 0].index.tolist()\n'],
    },
    {
        "concept": """\
---
## 🔹 그래서 평가용 성적은?
규제는 학습용 성적을 조금 희생하고 **처음 보는 데이터에서의 성적**을 지키려는 장치입니다. 세 모델의 평가용 R²를 나란히 놓고 봅니다.

데이터에 따라 규제가 크게 이기기도, 거의 차이가 없기도 합니다. 중요한 건 비교를 **평가용(또는 교차검증)**으로 한다는 것입니다. 학습용 R²는 늘 보통 회귀가 가장 높습니다. 보통 회귀가 학습용 오차를 가장 작게 만드는 방법이기 때문입니다.""",
        "title": "세 모델 비교",
        "level": "중",
        "prompt": "- `ols`, `ridge`, `lasso`의 **평가용** R²를 소수 셋째 자리까지 반올림해 사전 `test_r2`에 담으시오. (빈칸 1개)\n- 학습용 R²가 가장 높은 모델 이름을 `best_train`에 저장했다. 평가용 R²가 가장 높은 모델 이름을 `best_test`에 저장하시오. (빈칸 1개)",
        **mk('models = {"ols": ols, "ridge": ridge, "lasso": lasso}\ntest_r2 = {k: round(m.score(«X_test, y_test»), 3) for k, m in models.items()}\ntrain_r2 = {k: round(m.score(X_train, y_train), 3) for k, m in models.items()}\nbest_train = max(train_r2, key=train_r2.get)\nbest_test = max(«test_r2», key=test_r2.get)\n'),
        "check": """\
check("평가용 R²", test_r2, {'ols': 0.361, 'ridge': 0.4, 'lasso': 0.376})
check("학습용 1등", best_train, 'ols')
check("평가용 1등", best_test, 'ridge')""",
        "hints": ["평가용 X와 y로 `score`(회귀에서는 R²)를 잽니다. 1등은 평가용 사전에서 고릅니다.", "빈칸은 `X_test, y_test`와 `test_r2`입니다."],
        "explain": "학습용에서는 보통 회귀가 1등이지만, 평가용에서는 릿지(0.400)가 라쏘(0.376)와 보통 회귀(0.361)를 앞섭니다. 학습용 성적으로 고르면 늘 보통 회귀가 뽑힌다는 점을 기억하세요. 규제의 이득은 처음 보는 데이터에서만 드러납니다.",
        "wrong": ['models = {"ols": ols, "ridge": ridge, "lasso": lasso}\ntest_r2 = {k: round(m.score(X_test, y_test), 3) for k, m in models.items()}\ntrain_r2 = {k: round(m.score(X_train, y_train), 3) for k, m in models.items()}\nbest_train = max(train_r2, key=train_r2.get)\nbest_test = max(train_r2, key=train_r2.get)\n'],
    },
    {
        "concept": """\
---
## 🔹 라쏘 경로 그림
alpha를 아주 작은 값부터 큰 값까지 바꿔 가며 계수를 모아 그리면, 칸마다 선 하나가 생깁니다. alpha가 커질수록 선들이 하나씩 0으로 떨어지는데, **늦게까지 살아남는 칸이 중요한 칸**입니다.

alpha는 0.01, 0.1, 1, 10처럼 **곱절로** 늘리는 게 자연스러워서 x축을 로그 눈금으로 둡니다.

```python
alphas = np.logspace(-2, 1.5, 30)      # 10^-2 ~ 10^1.5를 30개, 곱절 간격
coefs = [make_pipeline(StandardScaler(), Lasso(alpha=a)).fit(X_train, y_train)[-1].coef_ for a in alphas]
ax.plot(alphas, coefs)                 # 2차원이면 칸마다 선 하나
ax.set_xscale("log")
```""",
        "title": "라쏘 경로",
        "level": "상",
        "prompt": "- `np.logspace(-2, 1.5, 30)`의 alpha마다 표준화 → 라쏘를 학습해 계수를 모은 2차원 배열 `coefs`(30행 × 10열)를 만드시오.\n- `ax5`에 alpha를 x로 계수 선 10개를 그리고, x축을 **로그 눈금**으로 바꾸시오. (빈칸 2개)\n- 가장 큰 alpha에서 0이 아닌 계수 수를 `alive`에 저장하시오.",
        **mk('import matplotlib.pyplot as plt\n\nalphas_path = np.logspace(-2, 1.5, 30)\ncoefs = np.array([make_pipeline(StandardScaler(), Lasso(alpha=a)).fit(X_train, y_train)[-1].coef_ for a in alphas_path])\nfig5, ax5 = plt.subplots()\nax5.«plot»(alphas_path, coefs)\nax5.set_xscale(«"log"»)\nax5.set_xlabel("alpha")\nalive = int((coefs[-1] != 0).sum())\n'),
        "check": """\
check("coefs 모양", coefs.shape, (30, 10))
check("선 개수", len(ax5.lines), 10)
check("x축 눈금", ax5.get_xscale(), 'log')
check("가장 큰 alpha에서 살아남은 칸 수", alive, 2)""",
        "hints": ["선을 긋는 메서드에 2차원 배열을 넣으면 칸마다 선이 생깁니다. 로그 눈금 이름은 `\"log\"`.", "빈칸은 `plot`과 `\"log\"`입니다."],
        "explain": "alpha가 커지면서 선들이 하나씩 0으로 떨어지고, 가장 큰 alpha(약 32)에서는 `bmi`와 `s5` 두 칸만 남습니다. 체질량지수와 혈액 검사 s5가 이 자료에서 가장 늦게까지 버티는 중요한 칸이라는 뜻입니다. x축을 로그로 바꾸지 않으면 작은 alpha 쪽이 왼쪽 끝에 뭉개져 경로가 보이지 않습니다.",
        "wrong": ['import matplotlib.pyplot as plt\n\nalphas_path = np.logspace(-2, 1.5, 30)\ncoefs = np.array([make_pipeline(StandardScaler(), Lasso(alpha=a)).fit(X_train, y_train)[-1].coef_ for a in alphas_path])\nfig5, ax5 = plt.subplots()\nax5.plot(alphas_path, coefs)\nax5.set_xlabel("alpha")\nalive = int((coefs[-1] != 0).sum())\n'],
    },
]
