"""회귀 예측 8: 종합 과제 (창작 문제, 가상 자료)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _aidata import ML_NOTE, mk, rent  # noqa: E402

SLUG = "r08_project"
TITLE = "8. 종합: 월세 예측 파이프라인"
INTRO = f"""\
**목표:** 전처리(표준화·원-핫)와 모델을 한 파이프라인으로 묶고, 세 모델을 교차검증으로 비교해 고른 뒤, 평가용으로 한 번 점검하고, 새 매물 예측과 '보통 이 정도 틀린다'는 오차 범위까지 냅니다.
{ML_NOTE}

**예상 시간:** 45분 · 처음 한 번 scikit-learn·scipy·pandas 약 22MB를 받아요"""


def generate(outdir):
    rent(outdir)


DESC = "제공된 데이터(rent.csv)는 가상의 월세 매물 500건이다. 숫자 칸 `면적`·`역거리`·`층`·`연식`, 글자 칸 `구`·`유형`, 답 `월세`(만 원). 평가용 25%(`random_state=42`)는 마지막까지 쓰지 않는다."
NUM = '["면적", "역거리", "층", "연식"]'
HEAD = (
    'import numpy as np\nimport pandas as pd\nfrom sklearn.compose import ColumnTransformer\nfrom sklearn.model_selection import KFold, train_test_split\n'
    'from sklearn.pipeline import make_pipeline\nfrom sklearn.preprocessing import OneHotEncoder, StandardScaler\n\n'
    'rent = pd.read_csv("data/rent.csv")\nX = rent.drop(columns=["월세"])\ny = rent["월세"]\n'
    'X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)\n'
    'kf = KFold(n_splits=5, shuffle=True, random_state=0)\n'
)

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 전처리를 칸별로: `ColumnTransformer`
실제 데이터는 숫자 칸과 글자 칸이 섞여 있습니다. `ColumnTransformer`는 **칸 묶음마다 다른 전처리**를 붙이고 결과를 옆으로 이어 붙입니다.

```python
prep = ColumnTransformer([
    ("num", StandardScaler(), ["면적", "역거리", "층", "연식"]),
    ("cat", OneHotEncoder(handle_unknown="ignore"), ["구", "유형"]),
])
Z = prep.fit_transform(X_train)        # 학습용으로 맞추고 바꾸기
prep.get_feature_names_out()           # num__면적, …, cat__구_남구, …
```
여기서는 원-핫에서 칸을 빼지 않습니다(`drop` 없음). 릿지·트리 모델은 칸이 하나 겹쳐도 문제없이 학습합니다.""",
        "title": "칸별 전처리",
        "level": "중",
        "prompt": DESC
        + f"\n- 숫자 칸 {NUM}은 표준화, `구`·`유형`은 처음 보는 범주를 무시하는 원-핫으로 바꾸는 `prep`을 완성하시오. (빈칸 2개)\n- 학습용을 변환한 `Z`의 모양을 `z_shape`에 저장하시오.",
        **mk(HEAD + f'prep = ColumnTransformer([\n    ("num", «StandardScaler()», {NUM}),\n    ("cat", OneHotEncoder(handle_unknown="ignore"), «["구", "유형"]»),\n])\nZ = prep.fit_transform(X_train)\nz_shape = Z.shape\n'),
        "check": """\
check("변환 뒤 모양", z_shape, (375, 11))
check("칸 이름 앞부분", list(prep.get_feature_names_out())[:5], ['num__면적', 'num__역거리', 'num__층', 'num__연식', 'cat__구_남구'])""",
        "hints": ["숫자 칸에는 표준화 객체를, 원-핫에는 글자 칸 두 개의 이름 목록을 줍니다.", "빈칸은 `StandardScaler()`와 `[\"구\", \"유형\"]`입니다."],
        "explain": "숫자 4칸 + 구 4칸 + 유형 3칸 = 11칸이 되었습니다. 글자 칸 목록을 빠뜨리면 숫자 4칸만 남아 구·유형 정보가 통째로 사라집니다(`ColumnTransformer`는 목록에 없는 칸을 기본으로 버립니다).",
        "wrong": [HEAD + f'prep = ColumnTransformer([\n    ("num", StandardScaler(), {NUM}),\n])\nZ = prep.fit_transform(X_train)\nz_shape = Z.shape\n'],
    },
    {
        "concept": """\
---
## 🔹 후보 셋을 교차검증으로 고르기
같은 전처리 `prep` 뒤에 모델만 바꿔 끼운 파이프라인 세 개를 만들고, 학습용 교차검증 RMSE로 비교합니다.

```python
from sklearn.base import clone
pipe = make_pipeline(clone(prep), Ridge(alpha=1.0))
```
`clone`은 '학습 전 상태의 복사본'을 만듭니다. 같은 `prep` 객체를 여러 파이프라인이 나눠 쓰면 하나를 학습할 때 다른 파이프라인의 전처리까지 바뀌어 헷갈리니, 파이프라인마다 복사본을 줍니다.

고르는 기준은 **교차검증 점수**입니다. 학습용 점수로 고르면 학습용을 가장 잘 외우는 모델(대개 숲)이 뽑힙니다.""",
        "title": "모델 고르기",
        "level": "상",
        "prompt": "- 릿지(`alpha=1.0`), 랜덤 포레스트(나무 100, `random_state=0`), 그레이디언트 부스팅(`random_state=0`) 파이프라인의 교차검증 RMSE(양수)를 소수 둘째 자리까지 `cv`에 담았다. (빈칸 1개)\n- 교차검증 RMSE가 가장 **작은** 모델 이름을 `best_name`에 저장하시오. (빈칸 1개)",
        **mk('from sklearn.base import clone\nfrom sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor\nfrom sklearn.linear_model import Ridge\nfrom sklearn.model_selection import cross_val_score\n\ncandidates = {\n    "ridge": Ridge(alpha=1.0),\n    "rf": RandomForestRegressor(n_estimators=100, random_state=0),\n    "gb": GradientBoostingRegressor(random_state=0),\n}\npipes = {k: make_pipeline(clone(prep), m) for k, m in candidates.items()}\ncv = {k: round(float(-cross_val_score(p, «X_train, y_train», cv=kf, scoring="neg_root_mean_squared_error").mean()), 2) for k, p in pipes.items()}\nbest_name = «min»(cv, key=cv.get)\n'),
        "check": """\
check("교차검증 RMSE", cv, {'ridge': 6.47, 'rf': 6.37, 'gb': 5.7})
check("고른 모델", best_name, 'gb')""",
        "hints": ["교차검증은 학습용으로, RMSE는 작을수록 좋으니 가장 작은 키를 고릅니다.", "빈칸은 `X_train, y_train`과 `min`입니다."],
        "explain": "부스팅의 교차검증 오차가 가장 작습니다. 이 데이터는 역 가까이에서 월세가 급하게 오르고 연식 효과도 휘어 있어서, 곡선을 잡는 부스팅이 직선 모델(릿지)보다 낫습니다. 숲은 교차검증에서 6.37로 릿지(6.47)와 비슷한 수준입니다. 그런데 학습용 RMSE로 고르면 숲이 가장 작아 보여(숲 2.41, 부스팅 2.96, 릿지 6.34) 숲이 뽑힙니다. 숲은 학습용을 특히 잘 외우기 때문입니다. 한 가지 더: 여기서 고른 부스팅(교차검증 5.70)도 6수업의 2차 다항 특성 + 릿지(교차검증 4.78, 평가용 5.03)보다는 못합니다. 6수업의 다항+릿지가 더 나았던 것처럼, 복잡한 모델이 늘 이기지는 않습니다.",
        "wrong": ['from sklearn.base import clone\nfrom sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor\nfrom sklearn.linear_model import Ridge\nfrom sklearn.model_selection import cross_val_score\n\ncandidates = {\n    "ridge": Ridge(alpha=1.0),\n    "rf": RandomForestRegressor(n_estimators=100, random_state=0),\n    "gb": GradientBoostingRegressor(random_state=0),\n}\npipes = {k: make_pipeline(clone(prep), m) for k, m in candidates.items()}\ncv = {}\nfor k, p in pipes.items():\n    p.fit(X_train, y_train)\n    cv[k] = round(float(np.sqrt(((y_train - p.predict(X_train)) ** 2).mean())), 2)\nbest_name = min(cv, key=cv.get)\n'],
    },
    {
        "concept": """\
---
## 🔹 고른 모델을 학습용 전체로, 평가용으로 한 번
교차검증은 '어떤 모델이 나은가'를 정하는 데 썼습니다. 이제 고른 파이프라인을 **학습용 전체**로 다시 학습하고, 아껴 둔 평가용으로 한 번 채점합니다.

⚠️ 평가용까지 합친 전체 데이터로 학습한 뒤 평가용으로 채점하면, 모델이 이미 본 답으로 시험을 보는 셈이라 점수가 부풀려집니다. (평가를 다 끝낸 뒤 서비스에 내보낼 때는 전체로 다시 학습하는 경우가 많지만, 그때는 평가 점수를 새로 재지 않습니다.)""",
        "title": "최종 평가",
        "level": "중",
        "prompt": "- 고른 파이프라인 `final`을 **학습용**으로 학습하시오. (빈칸 1개)\n- 평가용 RMSE(소수 둘째 자리)를 `test_rmse`, R²(소수 셋째 자리)를 `test_r2`에 저장하시오. (빈칸 1개)",
        **mk('from sklearn.metrics import mean_squared_error, r2_score\n\nfinal = pipes[best_name]\nfinal.fit(«X_train, y_train»)\npred = final.predict(«X_test»)\ntest_rmse = round(float(np.sqrt(mean_squared_error(y_test, pred))), 2)\ntest_r2 = round(float(r2_score(y_test, pred)), 3)\n'),
        "check": """\
check("평가용 RMSE", test_rmse, 5.78)
check("평가용 R²", test_r2, 0.906)""",
        "hints": ["학습은 학습용으로만, 예측은 평가용으로 합니다.", "빈칸은 `X_train, y_train`과 `X_test`입니다."],
        "explain": "평가용 RMSE가 교차검증 RMSE와 비슷하게 나와, 고르는 과정이 공정했음을 확인했습니다. 전체 `X`, `y`로 학습하고 평가용으로 채점하면 RMSE가 더 작게 나오지만, 그건 이미 본 답을 맞힌 숫자입니다.",
        "wrong": ['from sklearn.metrics import mean_squared_error, r2_score\n\nfinal = pipes[best_name]\nfinal.fit(X, y)\npred = final.predict(X_test)\ntest_rmse = round(float(np.sqrt(mean_squared_error(y_test, pred))), 2)\ntest_r2 = round(float(r2_score(y_test, pred)), 3)\n'],
    },
    {
        "concept": """\
---
## 🔹 새 매물 예측
파이프라인은 **원래 모양의 표**를 그대로 받습니다. 표준화·원-핫은 안에서 학습 때와 똑같이 처리됩니다. 칸 이름만 학습 때와 같으면 되고, 칸 순서는 `ColumnTransformer`가 이름으로 찾으니 달라도 괜찮습니다. 하지만 **칸이 빠지면** 오류가 납니다.

```python
new = pd.DataFrame({"면적": [24.0], "역거리": [350], "층": [4], "연식": [8], "구": ["서구"], "유형": ["원룸"]})
final.predict(new)
```""",
        "title": "새 매물",
        "level": "하",
        "prompt": "아래 두 매물의 예측 월세를 소수 첫째 자리까지 반올림한 목록 `new_pred`를 만드시오. (빈칸 1개)\n\n| 면적 | 역거리 | 층 | 연식 | 구 | 유형 |\n|---|---|---|---|---|---|\n| 24.0 | 350 | 4 | 8 | 서구 | 원룸 |\n| 45.0 | 900 | 12 | 20 | 북구 | 투룸 |",
        **mk('new = pd.DataFrame({\n    "면적": [24.0, 45.0], "역거리": [350, 900], "층": [4, 12], "연식": [8, 20],\n    "구": ["서구", "북구"], "유형": ["원룸", "투룸"],\n})\nnew_pred = [round(float(v), 1) for v in final.«predict»(new)]\n'),
        "check": """\
check("새 매물 예측", new_pred, [56.6, 75.0])""",
        "hints": ["파이프라인에 원래 모양 표를 그대로 넣어 예측합니다.", "빈칸은 `predict`입니다."],
        "explain": "작고 비교적 새 원룸은 50만 원대, 넓지만 오래되고 북구에 있는 투룸은 70만 원대로 예측됩니다. `유형` 칸을 빠뜨린 표를 넣으면 '칸이 없다'는 오류가 납니다.",
        "wrong": ['new = pd.DataFrame({\n    "면적": [24.0, 45.0], "역거리": [350, 900], "층": [4, 12], "연식": [8, 20],\n    "구": ["서구", "북구"],\n})\nnew_pred = [round(float(v), 1) for v in final.predict(new)]\n'],
    },
    {
        "concept": """\
---
## 🔹 '보통 이 정도 틀린다': 오차 범위 내기
예측 하나만 말하면 듣는 사람은 얼마나 믿어야 할지 모릅니다. 간단한 방법은 **처음 보는 데이터에서의 잔차**를 모아, 그 절댓값의 90% 지점(분위수)을 '±오차 범위'로 붙이는 것입니다.

이 범위는 **평가용을 보지 않고** 정해야 합니다. 학습용으로 `cross_val_predict`를 하면 매물마다 '그 매물을 못 본 모델'의 예측이 나오므로, 처음 보는 데이터의 잔차를 학습용 안에서 얻을 수 있습니다.

```python
from sklearn.model_selection import cross_val_predict
oof = cross_val_predict(final, X_train, y_train, cv=kf)   # 못 본 모델의 예측
q90 = np.quantile(np.abs(y_train - oof), 0.9)
```
그런 다음 평가용에서 실제로 몇 %가 ±q90 안에 들어오는지 확인합니다. 90% 근처면 범위가 정직하다는 뜻입니다.""",
        "title": "오차 범위와 확인",
        "level": "상",
        "prompt": "- 학습용 교차검증 예측 `oof`로 잔차 절댓값의 90% 분위수 `q90`을 소수 둘째 자리까지 구하시오. (빈칸 2개)\n- 평가용에서 |실제 − 예측|이 `q90` 이하인 비율을 소수 셋째 자리까지 `coverage`에 저장하시오.",
        **mk('from sklearn.model_selection import cross_val_predict\n\noof = «cross_val_predict»(final, X_train, y_train, cv=kf)\nq90 = round(float(np.quantile(np.abs(«y_train - oof»), 0.9)), 2)\ncoverage = round(float((np.abs(y_test - pred) <= q90).mean()), 3)\n'),
        "check": """\
check("90% 오차 범위(±만 원)", q90, 9.35)
check("평가용에서 범위 안 비율", coverage, 0.904)""",
        "hints": ["'교차검증 예측' 함수로 학습용 매물마다 못 본 모델의 예측을 얻고, 학습용 실제값과 빼서 잔차를 만듭니다.", "빈칸은 `cross_val_predict`와 `y_train - oof`입니다."],
        "explain": "새 매물 예측에 '±9만 원 남짓(90%)'을 붙일 수 있게 되었고, 평가용에서도 실제로 90% 가까이 그 범위 안에 들어왔습니다. 평가용 잔차로 범위를 정하면 평가용에서 딱 90%가 나오는 게 당연해, 그 확인은 아무 의미가 없어집니다.",
        "wrong": ['from sklearn.model_selection import cross_val_predict\n\noof = cross_val_predict(final, X_train, y_train, cv=kf)\nq90 = round(float(np.quantile(np.abs(y_test - pred), 0.9)), 2)\ncoverage = round(float((np.abs(y_test - pred) <= q90).mean()), 3)\n'],
    },
]
