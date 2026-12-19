"""회귀 예측 7: 트리와 앙상블 (창작 문제, 가상 자료)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _aidata import ML_NOTE, mk, rent  # noqa: E402

SLUG = "r07_tree_ensemble"
TITLE = "7. 트리와 앙상블로 숫자 예측하기"
INTRO = f"""\
**목표:** 회귀 트리가 잎마다 '평균'을 말한다는 것을 확인하고, 깊이에 따른 과적합, 랜덤 포레스트의 OOB 점수, 부스팅이 단계마다 오차를 줄이는 모습, 순열 중요도를 차례로 봅니다.
{ML_NOTE}

**예상 시간:** 40분 · 처음 한 번 scikit-learn·scipy·pandas 약 22MB를 받아요"""


def generate(outdir):
    rent(outdir)


DESC = "제공된 데이터(rent.csv)는 가상의 월세 매물 500건이다. 글자 칸(`구`·`유형`)을 원-핫으로 바꾼 `X`(9칸)와 `월세` `y`, 평가용 25%(`random_state=42`) 분할이 준비되어 있다. 트리는 표준화가 필요 없다."
HEAD = (
    'import numpy as np\nimport pandas as pd\nfrom sklearn.metrics import mean_squared_error\nfrom sklearn.model_selection import train_test_split\n'
    'from sklearn.tree import DecisionTreeRegressor\n\n'
    'rent = pd.read_csv("data/rent.csv")\nX = pd.get_dummies(rent.drop(columns=["월세"]), columns=["구", "유형"], drop_first=True, dtype=int)\ny = rent["월세"]\n'
    'X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)\n\n\n'
    'def rmse(model, X_, y_):\n    return round(float(np.sqrt(mean_squared_error(y_, model.predict(X_)))), 2)\n\n\n'
)

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 회귀 트리: 잎마다 평균을 말한다
분류 트리는 잎에서 다수결을 했습니다. **회귀 트리**는 잎에 모인 학습용 매물들의 **평균 월세**를 말합니다. 질문은 불순도 대신 '잎 안의 제곱 오차 합'을 가장 많이 줄이는 것으로 고릅니다.

```
              면적 ≤ 31.25?
            /              \\
     연식 ≤ 9.5?         연식 ≤ 5.5?
      /      \\           /       \\
  평균 63.31 평균 51.77 평균 93.41 평균 75.99   ← 예측값은 이 네 개뿐
```
그래서 깊이 2짜리 트리는 **서로 다른 예측값을 최대 4개만** 냅니다. 계단 모양 예측입니다.

```python
leaf = tree.apply(X_test.iloc[[0]])[0]           # 첫 평가용 매물이 떨어진 잎 번호
y_train[tree.apply(X_train) == leaf].mean()       # 그 잎에 모인 학습용의 평균
```""",
        "title": "잎의 평균",
        "level": "하",
        "prompt": DESC
        + "\n- 깊이 2, `random_state=0`인 회귀 트리 `tree`를 학습하시오.\n- 서로 다른 예측값 개수를 `n_values`에 저장하시오. (빈칸 1개)\n- 첫 평가용 매물이 떨어진 잎에 모인 **학습용 월세의 평균**을 소수 둘째 자리까지 `leaf_mean`에 저장하시오. (빈칸 1개)",
        **mk(HEAD + 'tree = DecisionTreeRegressor(max_depth=2, random_state=0).fit(X_train, y_train)\nn_values = len(np.«unique»(tree.predict(X_test)))\nleaf = tree.apply(X_test.iloc[[0]])[0]\nleaf_mean = round(float(y_train[tree.apply(X_train) == leaf].«mean»()), 2)\n'),
        "check": """\
check("서로 다른 예측값 수", n_values, 4)
check("잎의 평균", leaf_mean, 93.41)
check("트리의 예측과 같은가", leaf_mean == round(float(tree.predict(X_test.iloc[[0]])[0]), 2), True)""",
        "hints": ["중복을 없애는 numpy 함수와, 잎에 모인 값들을 요약하는 통계입니다.", "빈칸은 `unique`와 `mean`입니다."],
        "explain": "깊이 2 트리의 예측값은 4가지뿐이고, 첫 매물의 예측은 그 잎에 모인 학습용 월세의 평균과 정확히 같습니다. 중앙값(`median`)을 쓰면 값이 달라집니다. 회귀 트리의 기본 기준(제곱 오차)에서는 평균이 가장 좋은 대표값이기 때문입니다.",
        "wrong": [HEAD + 'tree = DecisionTreeRegressor(max_depth=2, random_state=0).fit(X_train, y_train)\nn_values = len(np.unique(tree.predict(X_test)))\nleaf = tree.apply(X_test.iloc[[0]])[0]\nleaf_mean = round(float(y_train[tree.apply(X_train) == leaf].median()), 2)\n'],
    },
    {
        "concept": """\
---
## 🔹 깊이와 과적합 (회귀 편)
분류 트리처럼 회귀 트리도 깊어질수록 학습용 오차가 0으로 다가갑니다. 깊이 제한이 없으면 잎 하나에 매물 하나가 남을 때까지 쪼개, 학습용 RMSE가 0이 됩니다. 평가용 RMSE를 보면 어디서 멈춰야 할지 보입니다.""",
        "title": "깊이별 RMSE",
        "level": "중",
        "prompt": "- 깊이 `[2, 3, 4, 6, 8, None]`마다 `random_state=0` 회귀 트리를 학습해 학습용·평가용 RMSE를 `train_e`, `test_e`에 담으시오. (빈칸 1개)\n- 평가용 RMSE가 가장 작은 깊이를 `best_depth`에 저장하시오. (빈칸 1개)",
        **mk('depths = [2, 3, 4, 6, 8, None]\ntrain_e, test_e = [], []\nfor d in depths:\n    m = DecisionTreeRegressor(max_depth=d, random_state=0).fit(X_train, y_train)\n    train_e.append(rmse(m, X_train, y_train))\n    test_e.append(rmse(m, «X_test, y_test»))\nbest_depth = depths[int(np.argmin(«test_e»))]\n'),
        "check": """\
check("학습용 RMSE", train_e, [10.2, 8.46, 7.04, 4.48, 2.49, 0.0])
check("평가용 RMSE", test_e, [11.85, 10.42, 9.4, 8.79, 9.02, 9.48])
check("가장 좋은 깊이", best_depth, 6)""",
        "hints": ["평가용 오차는 평가용으로 재고, 고를 때도 평가용 목록을 씁니다.", "빈칸은 `X_test, y_test`와 `test_e`입니다."],
        "explain": "제한 없는 트리는 학습용 RMSE가 0이지만 평가용에서는 중간 깊이보다 나쁩니다. 3수업의 선형회귀(R² 0.89, RMSE 약 6)와 비교하면 트리 하나는 계단 모양이라 매끈한 관계를 흉내 내기 어렵습니다. 학습용 목록으로 고르면 제한 없는 트리(None)가 뽑힙니다.",
        "wrong": ['depths = [2, 3, 4, 6, 8, None]\ntrain_e, test_e = [], []\nfor d in depths:\n    m = DecisionTreeRegressor(max_depth=d, random_state=0).fit(X_train, y_train)\n    train_e.append(rmse(m, X_train, y_train))\n    test_e.append(rmse(m, X_test, y_test))\nbest_depth = depths[int(np.argmin(train_e))]\n'],
    },
    {
        "concept": """\
---
## 🔹 랜덤 포레스트와 OOB 점수
회귀용 랜덤 포레스트는 나무들의 예측을 **평균**합니다. 나무마다 부트스트랩 표본으로 학습하므로, 각 나무가 **보지 못한 약 1/3의 매물**(out-of-bag, OOB)이 생깁니다. 매물마다 '그 매물을 못 본 나무들'만의 평균 예측으로 채점하면, 평가용을 따로 떼지 않고도 공정한 점수를 얻습니다.

```python
from sklearn.ensemble import RandomForestRegressor
rf = RandomForestRegressor(n_estimators=200, oob_score=True, random_state=0)
rf.fit(X_train, y_train)
rf.oob_score_        # OOB R²
```""",
        "title": "숲의 OOB 점수",
        "level": "중",
        "prompt": "- 나무 200그루, OOB 점수를 켜고 `random_state=0`인 랜덤 포레스트 `rf`를 학습하시오. (빈칸 1개)\n- OOB R²를 소수 셋째 자리까지 `oob_r2`에, 평가용 R²를 소수 셋째 자리까지 `test_r2_rf`에, 평가용 RMSE를 `rmse_rf`에 저장하시오. (빈칸 1개)",
        **mk('from sklearn.ensemble import RandomForestRegressor\n\nrf = RandomForestRegressor(n_estimators=200, «oob_score=True», random_state=0).fit(X_train, y_train)\noob_r2 = round(float(rf.oob_score_), 3)\ntest_r2_rf = round(rf.score(«X_test, y_test»), 3)\nrmse_rf = rmse(rf, X_test, y_test)\n'),
        "check": """\
check("OOB R²", oob_r2, 0.852)
check("평가용 R²", test_r2_rf, 0.86)
check("평가용 RMSE", rmse_rf, 7.05)""",
        "hints": ["OOB 점수를 켜는 인자와, 평가용 데이터입니다.", "빈칸은 `oob_score=True`와 `X_test, y_test`입니다."],
        "explain": "OOB R²와 평가용 R²가 비슷한 크기입니다. OOB가 '처음 보는 데이터의 성적'을 잘 흉내 낸다는 뜻입니다. 숲은 나무 한 그루(RMSE 8.8)보다 훨씬 낫지만, 이 데이터는 관계가 대체로 직선이라 3수업의 선형회귀(R² 0.887)보다는 조금 낮습니다. 학습용 R²는 1에 가깝게 부풀어 비교에 쓰면 안 됩니다.",
        "wrong": ['from sklearn.ensemble import RandomForestRegressor\n\nrf = RandomForestRegressor(n_estimators=200, oob_score=True, random_state=0).fit(X_train, y_train)\noob_r2 = round(float(rf.oob_score_), 3)\ntest_r2_rf = round(rf.score(X_train, y_train), 3)\nrmse_rf = rmse(rf, X_test, y_test)\n'],
    },
    {
        "concept": """\
---
## 🔹 부스팅: 단계마다 오차를 깎는다
그레이디언트 부스팅은 얕은 나무를 하나씩 더하며 **앞 단계의 잔차(실제 − 예측)를 맞히는** 방식입니다. `staged_predict`는 1단계, 2단계, … 마지막 단계까지의 예측을 차례로 돌려줘서, 나무가 늘수록 오차가 어떻게 줄어드는지 볼 수 있습니다.

```python
from sklearn.ensemble import GradientBoostingRegressor
gb = GradientBoostingRegressor(n_estimators=300, learning_rate=0.05, max_depth=3, random_state=0)
gb.fit(X_train, y_train)
errs = [np.sqrt(mean_squared_error(y_test, p)) for p in gb.staged_predict(X_test)]
```
`learning_rate`는 한 단계에 얼마나 크게 고칠지입니다. 작을수록 천천히, 대신 나무가 더 많이 필요합니다.""",
        "title": "단계별 오차",
        "level": "상",
        "prompt": "- 나무 300, `learning_rate=0.05`, `max_depth=3`, `random_state=0`인 부스팅 `gb`를 학습하시오.\n- `staged_predict`로 **평가용** 단계별 RMSE 목록 `errs`를 만들고 (빈칸 2개)\n- 10·50·300단계의 RMSE를 소수 둘째 자리까지 `at_stage`에 담으시오.",
        **mk('from sklearn.ensemble import GradientBoostingRegressor\n\ngb = GradientBoostingRegressor(n_estimators=300, learning_rate=0.05, max_depth=3, random_state=0).fit(X_train, y_train)\nerrs = [np.sqrt(mean_squared_error(y_test, p)) for p in gb.«staged_predict»(«X_test»)]\nat_stage = [round(float(errs[k - 1]), 2) for k in (10, 50, 300)]\n'),
        "check": """\
check("단계 수", len(errs), 300)
check("10·50·300단계 RMSE", at_stage, [14.01, 7.63, 5.96])""",
        "hints": ["단계마다 예측을 돌려주는 메서드에 평가용 X를 넣습니다.", "빈칸은 `staged_predict`와 `X_test`입니다."],
        "explain": "10단계까지는 아직 평균 근처라 오차가 크고, 50단계쯤에서 크게 줄어든 뒤 300단계에서는 천천히 내려갑니다. 학습용을 넣으면 단계가 갈수록 끝없이 줄어드는 곡선만 보여 과적합 여부를 알 수 없습니다.",
        "wrong": ['from sklearn.ensemble import GradientBoostingRegressor\n\ngb = GradientBoostingRegressor(n_estimators=300, learning_rate=0.05, max_depth=3, random_state=0).fit(X_train, y_train)\nerrs = [np.sqrt(mean_squared_error(y_train, p)) for p in gb.staged_predict(X_train)]\nat_stage = [round(float(errs[k - 1]), 2) for k in (10, 50, 300)]\n'],
    },
    {
        "concept": """\
---
## 🔹 순열 중요도: 섞어 보면 안다
트리의 `feature_importances_`는 학습 중 불순도를 얼마나 줄였는지라서, 값이 다양한 숫자 칸(역거리처럼)을 부풀리는 경향이 있습니다. **순열 중요도**는 더 직접적으로 묻습니다.

> 평가용에서 한 칸의 값만 **무작위로 섞어** 그 칸의 정보를 망가뜨리면, 성적이 얼마나 떨어지나?

많이 떨어질수록 모델이 그 칸에 많이 기대고 있다는 뜻입니다.

```python
from sklearn.inspection import permutation_importance
r = permutation_importance(rf, X_test, y_test, n_repeats=5, random_state=0)
pd.Series(r.importances_mean, index=X.columns).sort_values(ascending=False)
```""",
        "title": "순열 중요도",
        "level": "중",
        "prompt": "- 숲 `rf`의 순열 중요도를 **평가용**으로 `n_repeats=5`, `random_state=0`으로 구하시오. (빈칸 1개)\n- 중요도 평균이 **큰** 순서로 칸 이름 3개를 `top3`에 담으시오. (빈칸 1개)",
        **mk('from sklearn.inspection import permutation_importance\n\nr = «permutation_importance»(rf, X_test, y_test, n_repeats=5, random_state=0)\nimp = pd.Series(r.importances_mean, index=X.columns)\ntop3 = imp.sort_values(«ascending=False»).head(3).index.tolist()\n'),
        "check": """\
check("순열 중요도 상위 3", top3, ['면적', '연식', '유형_원룸'])
check("면적 중요도(R² 감소량)", round(float(imp["면적"]), 2), 0.74)""",
        "hints": ["함수 이름은 '순열 중요도'를 영어로 붙여 쓴 것이고, 큰 순서는 내림차순입니다.", "빈칸은 `permutation_importance`와 `ascending=False`입니다."],
        "explain": "면적을 섞으면 R²가 크게 떨어져 단연 1등입니다. 그다음은 연식과 구·유형 칸들입니다. 오름차순으로 정렬하면 가장 덜 중요한 칸 셋, `유형_투룸`(−0.001)·`구_서구`(0.002)·`층`(0.003)이 나옵니다. 중요도가 0 근처나 음수라는 건 섞어도 성적이 거의 그대로, 모델이 그 칸에 거의 기대지 않는다는 뜻입니다.",
        "wrong": ['from sklearn.inspection import permutation_importance\n\nr = permutation_importance(rf, X_test, y_test, n_repeats=5, random_state=0)\nimp = pd.Series(r.importances_mean, index=X.columns)\ntop3 = imp.sort_values().head(3).index.tolist()\n'],
    },
]
