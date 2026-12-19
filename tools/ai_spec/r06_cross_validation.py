"""회귀 예측 6: 교차검증과 하이퍼파라미터 탐색 (창작 문제, 가상 자료)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _aidata import ML_NOTE, mk, rent  # noqa: E402

SLUG = "r06_cross_validation"
TITLE = "6. 교차검증과 하이퍼파라미터 탐색"
INTRO = f"""\
**목표:** K겹 교차검증이 데이터를 나누는 방식을 직접 보고, `cross_val_score`로 R²·RMSE를 추정하며, `GridSearchCV`로 규제 세기를 고른 뒤 평가용으로 딱 한 번 최종 점검합니다.
{ML_NOTE}

**예상 시간:** 40분 · 처음 한 번 scikit-learn·scipy·pandas 약 22MB를 받아요"""


def generate(outdir):
    rent(outdir)


DESC = "제공된 데이터(rent.csv)는 가상의 월세 매물 500건이다. 숫자 칸(`면적`·`역거리`·`층`·`연식`)을 2차 다항 특성으로 늘리고 표준화한 뒤, 글자 칸(`구`·`유형`)은 원-핫으로 바꿔 릿지로 예측하는 파이프라인 `model`이 준비되어 있다. 평가용 25%(`random_state=42`)는 맨 마지막까지 쓰지 않는다."
HEAD = (
    'import numpy as np\nimport pandas as pd\nfrom sklearn.compose import ColumnTransformer\nfrom sklearn.linear_model import Ridge\n'
    'from sklearn.model_selection import KFold, train_test_split\nfrom sklearn.pipeline import make_pipeline\n'
    'from sklearn.preprocessing import OneHotEncoder, PolynomialFeatures, StandardScaler\n\n'
    'rent = pd.read_csv("data/rent.csv")\nX = rent.drop(columns=["월세"])\ny = rent["월세"]\n'
    'X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)\n'
    'prep = ColumnTransformer([\n    ("num", make_pipeline(PolynomialFeatures(degree=2, include_bias=False), StandardScaler()), ["면적", "역거리", "층", "연식"]),\n'
    '    ("cat", OneHotEncoder(handle_unknown="ignore"), ["구", "유형"]),\n])\n'
    'model = make_pipeline(prep, Ridge(alpha=1.0))\n'
)

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 K겹 교차검증: 돌아가며 시험 보기
평가용은 마지막 한 번을 위해 아껴 두어야 합니다. 그럼 모델을 고르는 동안에는 무엇으로 성적을 잴까요? **학습용을 K조각으로 나눠 돌아가며 시험 조각으로 쓰는 것**이 K겹 교차검증입니다.

```
학습용 375건 → 5조각(75건씩)
1회: [시험][학습][학습][학습][학습]
2회: [학습][시험][학습][학습][학습]
…
5회: [학습][학습][학습][학습][시험]   → 모든 매물이 딱 한 번씩 시험 조각에
```
`KFold(n_splits=5, shuffle=True, random_state=0)`은 조각을 나누기 전에 순서를 섞습니다. 데이터가 어떤 순서로 정렬되어 있으면 섞지 않은 조각들이 서로 성격이 달라질 수 있습니다.""",
        "title": "다섯 조각 나누기",
        "level": "하",
        "prompt": DESC
        + "\n- 순서를 섞고 `random_state=0`으로 고정한 5겹 `kf`를 만드시오. (빈칸 1개)\n- 회차마다 시험 조각의 크기를 `sizes`에 담고, 시험 조각에 들어간 번호를 모두 모아 `seen`에 담으시오. (빈칸 1개)",
        **mk(HEAD + 'kf = KFold(n_splits=5, «shuffle=True», random_state=0)\nsizes, seen = [], []\nfor train_idx, val_idx in kf.«split»(X_train):\n    sizes.append(len(val_idx))\n    seen.extend(val_idx.tolist())\n'),
        "check": """\
check("시험 조각 크기", sizes, [75, 75, 75, 75, 75])
check("모두 한 번씩", sorted(seen) == list(range(len(X_train))), True)
check("첫 시험 조각의 앞 5개", sorted(next(iter(kf.split(X_train)))[1].tolist())[:5], [1, 5, 6, 7, 8])""",
        "hints": ["섞기 인자를 켜고, 나누는 메서드는 `split`입니다.", "빈칸은 `shuffle=True`와 `split`입니다."],
        "explain": "375건이 75건씩 다섯 조각으로 나뉘고, 모든 번호가 시험 조각에 정확히 한 번 들어갔습니다. `shuffle=True`를 빼면 앞의 75건, 그다음 75건… 순서대로 잘려 첫 시험 조각이 0~74번이 됩니다.",
        "wrong": [HEAD + 'kf = KFold(n_splits=5, random_state=None)\nsizes, seen = [], []\nfor train_idx, val_idx in kf.split(X_train):\n    sizes.append(len(val_idx))\n    seen.extend(val_idx.tolist())\n'],
    },
    {
        "concept": """\
---
## 🔹 `cross_val_score`: 점수 다섯 개
매번 손으로 나누고 학습하는 대신 한 줄이면 됩니다. 파이프라인을 넣으면 표준화·원-핫도 **회차마다 그 회차의 학습 조각으로만** 맞춥니다.

```python
from sklearn.model_selection import cross_val_score
scores = cross_val_score(model, X_train, y_train, cv=kf, scoring="r2")
scores.mean(), scores.std()
```
평균은 '예상 성적', 표준편차는 '조각에 따라 얼마나 흔들리나'입니다. 두 모델의 평균 차이가 표준편차보다 훨씬 작으면 우열을 말하기 어렵습니다.

⚠️ 교차검증도 **학습용 안에서만** 합니다. 전체 `X`로 하면 평가용이 시험 조각에 섞여 들어가, 마지막 평가가 더 이상 '처음 보는 데이터'가 아니게 됩니다.""",
        "title": "교차검증 R²",
        "level": "중",
        "prompt": "- `model`을 **학습용**으로 `kf` 5겹 교차검증해 R² 점수 배열 `scores`를 구하시오. (빈칸 2개)\n- 평균과 표준편차를 소수 셋째 자리까지 반올림해 `cv_mean`, `cv_std`에 저장하시오.",
        **mk('from sklearn.model_selection import cross_val_score\n\nscores = cross_val_score(model, «X_train, y_train», cv=«kf», scoring="r2")\ncv_mean = round(float(scores.mean()), 3)\ncv_std = round(float(scores.std()), 3)\n'),
        "check": """\
check("점수 수", len(scores), 5)
check("평균 R²", cv_mean, 0.919)
check("표준편차", cv_std, 0.02)""",
        "hints": ["교차검증 대상은 학습용이고, 조각 나누는 방법은 앞에서 만든 `kf`입니다.", "빈칸은 `X_train, y_train`과 `kf`입니다."],
        "explain": "다섯 조각의 R² 평균은 0.92 근처이고, 조각마다 ±0.02쯤 흔들립니다. 전체 `X`, `y`로 교차검증하면 평가용 125건이 이미 시험에 쓰여 마지막 평가의 의미가 없어집니다.",
        "wrong": ['from sklearn.model_selection import cross_val_score\n\nscores = cross_val_score(model, X, y, cv=kf, scoring="r2")\ncv_mean = round(float(scores.mean()), 3)\ncv_std = round(float(scores.std()), 3)\n'],
    },
    {
        "concept": """\
---
## 🔹 RMSE로 받기: 음수의 비밀
scikit-learn은 '점수는 클수록 좋다'로 규칙을 통일했습니다. 그래서 작을수록 좋은 오차는 **음수를 붙여** 돌려줍니다.

```python
s = cross_val_score(model, X_train, y_train, cv=kf, scoring="neg_root_mean_squared_error")
s          # [-4.61, -4.54, -4.96, ...]  ← 음수
-s.mean()  # 4.79: 우리가 아는 RMSE
```
이름 앞의 `neg_`가 '부호를 뒤집었다'는 표시입니다. 보고할 때는 다시 뒤집습니다.""",
        "title": "교차검증 RMSE",
        "level": "중",
        "prompt": "- `scoring=\"neg_root_mean_squared_error\"`로 교차검증 점수 `neg`를 구하시오. (빈칸 1개)\n- 우리가 아는 (양수) RMSE 평균을 소수 둘째 자리까지 반올림해 `cv_rmse`에 저장하시오. (빈칸 1개)",
        **mk('neg = cross_val_score(model, X_train, y_train, cv=kf, scoring=«"neg_root_mean_squared_error"»)\ncv_rmse = round(float(«-»neg.mean()), 2)\n'),
        "check": """\
check("교차검증 RMSE", cv_rmse, 4.79)""",
        "hints": ["점수 이름은 'neg_' + 'root_mean_squared_error'이고, 부호를 다시 뒤집습니다.", "빈칸은 `\"neg_root_mean_squared_error\"`와 `-`입니다."],
        "explain": "교차검증 RMSE는 4.8만 원 정도입니다. 부호를 뒤집지 않으면 −4.8이 나와 '오차가 음수'라는 이상한 보고가 됩니다.",
        "wrong": ['neg = cross_val_score(model, X_train, y_train, cv=kf, scoring="neg_root_mean_squared_error")\ncv_rmse = round(float(neg.mean()), 2)\n'],
    },
    {
        "concept": """\
---
## 🔹 `GridSearchCV`: 후보를 모두 교차검증
릿지의 `alpha`처럼 **학습 전에 사람이 정하는 값**을 하이퍼파라미터라고 합니다. 후보를 늘어놓고 후보마다 교차검증 점수를 내서 가장 좋은 것을 고르는 일을 `GridSearchCV`가 대신합니다.

파이프라인 안 단계의 인자는 **`단계이름__인자`**(밑줄 두 개)로 가리킵니다. `make_pipeline`이 붙인 단계 이름은 클래스 이름의 소문자라서 릿지는 `ridge`입니다.

```python
from sklearn.model_selection import GridSearchCV
grid = GridSearchCV(model, {"ridge__alpha": [0.01, 0.1, 1, 10, 100]},
                    cv=kf, scoring="neg_root_mean_squared_error")
grid.fit(X_train, y_train)
grid.best_params_, -grid.best_score_
```
다 고른 뒤에는 가장 좋은 alpha로 **학습용 전체에 다시 학습한** 모델이 `grid.best_estimator_`에 들어 있습니다.""",
        "title": "alpha 고르기",
        "level": "상",
        "prompt": "- 릿지의 `alpha` 후보 `[0.01, 0.1, 1, 10, 100]`을 `kf`로 교차검증하는 `grid`를 만들어 학습용으로 학습하시오. 점수는 RMSE(음수). (빈칸 2개)\n- 가장 좋은 alpha를 `best_alpha`에, 그때의 교차검증 RMSE(양수)를 소수 둘째 자리까지 `best_cv_rmse`에 저장하시오.",
        **mk('from sklearn.model_selection import GridSearchCV\n\ngrid = GridSearchCV(model, {«"ridge__alpha"»: [0.01, 0.1, 1, 10, 100]},\n                    cv=kf, scoring="neg_root_mean_squared_error")\ngrid.«fit»(X_train, y_train)\nbest_alpha = grid.best_params_["ridge__alpha"]\nbest_cv_rmse = round(float(-grid.best_score_), 2)\n'),
        "check": """\
check("후보별 RMSE", [round(float(-v), 2) for v in grid.cv_results_["mean_test_score"]], [4.78, 4.78, 4.79, 5.48, 7.87])
check("가장 좋은 alpha", best_alpha, 0.1)
check("그때의 교차검증 RMSE", best_cv_rmse, 4.78)""",
        "hints": ["파이프라인 단계 이름 `ridge` 뒤에 밑줄 두 개, 그리고 인자 이름을 씁니다. 탐색 실행도 `fit`입니다.", "빈칸은 `\"ridge__alpha\"`와 `fit`입니다."],
        "explain": "alpha가 10, 100으로 커지면 계수가 너무 눌려 교차검증 RMSE가 커집니다. 0.01~1 사이는 거의 차이가 없고, 그중 RMSE가 가장 작은 0.1(4.781, 0.01은 4.785)이 뽑혔습니다. 이렇게 차이가 작을 때는 어느 쪽을 골라도 성적이 비슷합니다. 인자 이름을 그냥 `\"alpha\"`라고 쓰면 파이프라인에 그런 인자가 없다는 오류가 납니다.",
        "wrong": ['from sklearn.model_selection import GridSearchCV\n\ngrid = GridSearchCV(model, {"alpha": [0.01, 0.1, 1, 10, 100]},\n                    cv=kf, scoring="neg_root_mean_squared_error")\ngrid.fit(X_train, y_train)\nbest_alpha = grid.best_params_["alpha"]\nbest_cv_rmse = round(float(-grid.best_score_), 2)\n'],
    },
    {
        "concept": """\
---
## 🔹 평가용은 마지막에 딱 한 번
모델과 하이퍼파라미터를 다 고른 다음에야 평가용을 꺼냅니다. 이 숫자가 '처음 보는 매물에서 이 정도 틀린다'는 보고서의 숫자입니다.

- 교차검증 점수(`best_score_`)는 **고르는 데 쓴** 점수라 살짝 낙관적일 수 있습니다.
- 평가용 점수는 고르는 데 쓰지 않았으니 공정합니다. 이 숫자를 보고 다시 모델을 바꾸면, 평가용도 '고르는 데 쓴' 데이터가 되어 버립니다.""",
        "title": "최종 평가",
        "level": "중",
        "prompt": "- `grid.best_estimator_`로 **평가용**을 예측해 RMSE를 소수 둘째 자리까지 반올림한 값을 `test_rmse`에 저장하시오. (빈칸 2개)\n- 교차검증 RMSE와의 차이(평가용 − 교차검증)를 소수 둘째 자리까지 `gap`에 저장하시오.",
        **mk('from sklearn.metrics import mean_squared_error\n\nfinal = grid.«best_estimator_»\ntest_rmse = round(float(np.sqrt(mean_squared_error(y_test, final.predict(«X_test»)))), 2)\ngap = round(test_rmse - best_cv_rmse, 2)\n'),
        "check": """\
check("평가용 RMSE", test_rmse, 5.03)
check("차이", gap, 0.25)""",
        "hints": ["다시 학습해 둔 최고 모델 속성과, 처음 보는 데이터입니다.", "빈칸은 `best_estimator_`와 `X_test`입니다."],
        "explain": "평가용 RMSE가 교차검증 RMSE와 비슷한 크기로 나왔습니다. 교차검증이 '처음 보는 데이터의 성적'을 잘 추정했다는 뜻입니다. 교차검증 점수를 그대로 평가용 성적이라고 보고하면 고르는 데 쓴 숫자를 재사용하는 셈입니다.",
        "wrong": ['from sklearn.metrics import mean_squared_error\n\nfinal = grid.best_estimator_\ntest_rmse = round(float(-grid.best_score_), 2)\ngap = round(test_rmse - best_cv_rmse, 2)\n'],
    },
]
