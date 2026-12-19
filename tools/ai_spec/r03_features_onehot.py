"""회귀 예측 3: 여러 특성과 원-핫 인코딩 (창작 문제, 가상 자료)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _aidata import ML_NOTE, mk, rent  # noqa: E402

SLUG = "r03_features_onehot"
TITLE = "3. 여러 특성과 범주형: 원-핫 인코딩"
INTRO = f"""\
**목표:** 특성을 여러 개 넣은 다중 회귀를 만들고, `구`·`유형` 같은 글자 칸을 원-핫 인코딩으로 숫자로 바꾸며, 기준 범주에 대한 계수를 읽고, 처음 보는 범주에도 견디는 인코더를 씁니다.
{ML_NOTE}

**예상 시간:** 40분 · 처음 한 번 scikit-learn·scipy·pandas 약 22MB를 받아요"""


def generate(outdir):
    rent(outdir)


DESC = "제공된 데이터(rent.csv)는 가상의 월세 매물 500건이다. 숫자 칸 `면적`(㎡)·`역거리`(m)·`층`·`연식`(년), 글자 칸 `구`(동구·서구·남구·북구)·`유형`(원룸·투룸·오피스텔), 답 `월세`(만 원)가 있다."
HEAD = (
    'import numpy as np\nimport pandas as pd\nfrom sklearn.linear_model import LinearRegression\nfrom sklearn.metrics import r2_score\n'
    'from sklearn.model_selection import train_test_split\n\nrent = pd.read_csv("data/rent.csv")\ny = rent["월세"]\n'
)
NUM = '["면적", "역거리", "층", "연식"]'

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 다중 회귀: 특성마다 기울기 하나씩
특성이 여러 개면 직선 대신 `월세 = a×면적 + b×역거리 + c×층 + d×연식 + 절편`을 찾습니다. 각 계수는 **다른 칸을 그대로 둔 채** 그 칸만 1 늘렸을 때의 변화입니다.

```python
X = rent[["면적", "역거리", "층", "연식"]]
lr = LinearRegression().fit(X_train, y_train)
dict(zip(X.columns, lr.coef_))
```
같은 `random_state`로 나누면 1·2수업과 **같은 매물**이 평가용이 되어 R²를 공정하게 비교할 수 있습니다.""",
        "title": "숫자 특성 네 개",
        "level": "하",
        "prompt": DESC
        + f"\n- 숫자 칸 {NUM}만 담은 `X_num`으로 나누고(평가용 25%, `random_state=42`) `LinearRegression`을 학습하시오. (빈칸 1개)\n- 평가용 R²를 소수 셋째 자리까지 반올림해 `r2_num`에 저장하시오. (빈칸 1개)\n- 연식의 계수를 소수 둘째 자리까지 반올림해 `coef_age`에 저장하시오.",
        **mk(HEAD + f'X_num = rent[{NUM}]\nXn_train, Xn_test, y_train, y_test = train_test_split(X_num, y, test_size=0.25, random_state=42)\nlr_num = LinearRegression().«fit»(Xn_train, y_train)\nr2_num = round(r2_score(y_test, lr_num.predict(«Xn_test»)), 3)\ncoef_age = round(float(dict(zip(X_num.columns, lr_num.coef_))["연식"]), 2)\n'),
        "check": """\
check("숫자 네 칸 R²", r2_num, 0.748)
check("연식 계수", coef_age, -0.55)""",
        "hints": ["학습은 학습용으로, R²는 평가용 예측으로 잽니다.", "빈칸은 `fit`과 `Xn_test`입니다."],
        "explain": "면적 하나일 때 0.62였던 R²가 0.75로 올랐습니다. 연식 계수 −0.55는 '면적·역거리·층이 같다면 한 해 오래될수록 월세가 약 0.55만 원 싸다'는 뜻입니다. 학습용으로 잰 R²는 모델이 이미 본 매물의 성적이라 처음 보는 매물의 성적이 아니고, 그래서 비교 기준이 될 수 없습니다(이 데이터에서는 오히려 0.732로 조금 낮게 나옵니다).",
        "wrong": [HEAD + f'X_num = rent[{NUM}]\nXn_train, Xn_test, y_train, y_test = train_test_split(X_num, y, test_size=0.25, random_state=42)\nlr_num = LinearRegression().fit(Xn_train, y_train)\nr2_num = round(r2_score(y_train, lr_num.predict(Xn_train)), 3)\ncoef_age = round(float(dict(zip(X_num.columns, lr_num.coef_))["연식"]), 2)\n'],
    },
    {
        "concept": """\
---
## 🔹 글자 칸은 숫자로: 원-핫 인코딩
`구`는 '동구·서구·남구·북구'라는 글자라 그대로는 곱셈을 못 합니다. 그렇다고 동구=0, 서구=1, 남구=2, 북구=3처럼 번호를 붙이면 **'북구가 동구의 세 배'라는 엉뚱한 크기 관계**가 생깁니다.

원-핫 인코딩은 범주마다 0/1 칸을 하나씩 만듭니다.

| 구 | 구_동구 | 구_북구 | 구_서구 |
|---|---|---|---|
| 남구 | 0 | 0 | 0 |
| 동구 | 1 | 0 | 0 |
| 서구 | 0 | 0 | 1 |

`drop_first=True`는 첫 범주(가나다순으로 정렬해 맨 앞, 여기서는 남구) 칸을 하나 뺍니다. 나머지 칸이 모두 0이면 그 범주라는 걸 알 수 있으니 칸 하나는 없어도 됩니다. 빠진 범주가 **기준 범주**가 됩니다.

```python
pd.get_dummies(rent, columns=["구", "유형"], drop_first=True, dtype=int)
```""",
        "title": "get_dummies",
        "level": "중",
        "prompt": "- `월세`를 뺀 모든 칸을 원-핫 인코딩한 `X_all`을 만드시오. `구`·`유형`을 바꾸되 첫 범주는 빼고, 0/1 정수로. (빈칸 2개)\n- `X_all`의 칸 이름 목록을 `cols`에 저장하시오.",
        **mk('X_all = pd.get_dummies(rent.drop(columns=["월세"]), columns=«["구", "유형"]», «drop_first=True», dtype=int)\ncols = list(X_all.columns)\n'),
        "check": """\
check("칸 이름", cols, ['면적', '역거리', '층', '연식', '구_동구', '구_북구', '구_서구', '유형_원룸', '유형_투룸'])""",
        "hints": ["바꿀 칸 목록을 `columns=`에, 첫 범주를 빼는 인자를 함께 줍니다.", "빈칸은 `[\"구\", \"유형\"]`과 `drop_first=True`입니다."],
        "explain": "숫자 4칸 + 구 3칸 + 유형 2칸 = 9칸입니다. 빠진 `구_남구`와 `유형_오피스텔`이 기준 범주입니다(가나다순으로 첫 번째). `drop_first`를 빼면 범주마다 칸이 다 생겨 11칸이 됩니다.",
        "wrong": ['X_all = pd.get_dummies(rent.drop(columns=["월세"]), columns=["구", "유형"], dtype=int)\ncols = list(X_all.columns)\n'],
    },
    {
        "concept": """\
---
## 🔹 범주를 넣으면 얼마나 좋아질까
같은 매물로 나눠(같은 `random_state`) 숫자 칸만 쓴 모델과 범주까지 넣은 모델의 R²를 비교합니다.

번호 붙이기(동구=0, 서구=1…)와 원-핫을 비교해 보면, 번호 붙이기는 '구가 하나 바뀔 때마다 월세가 같은 폭으로 오른다'는 직선을 억지로 긋게 되어 성능이 떨어집니다.""",
        "title": "원-핫 vs 번호 붙이기",
        "level": "중",
        "prompt": "- `X_all`을 같은 방법(평가용 25%, `random_state=42`)으로 나눠 `LinearRegression`을 학습하고, 평가용 R²를 `r2_all`(소수 셋째 자리)에 저장하시오. (빈칸 1개)\n- 비교용으로 `구`·`유형`에 번호를 붙인(`cat.codes`) `X_codes`의 R²가 `r2_codes`에 계산되어 있다. 원-핫이 더 나은지 `onehot_wins`에 저장하시오. (빈칸 1개)",
        **mk('Xa_train, Xa_test, y_train, y_test = train_test_split(«X_all», y, test_size=0.25, random_state=42)\nlr_all = LinearRegression().fit(Xa_train, y_train)\nr2_all = round(r2_score(y_test, lr_all.predict(Xa_test)), 3)\n\nX_codes = rent.drop(columns=["월세"]).copy()\nfor c in ["구", "유형"]:\n    X_codes[c] = X_codes[c].astype("category").cat.codes\nXc_train, Xc_test, _, _ = train_test_split(X_codes, y, test_size=0.25, random_state=42)\nr2_codes = round(r2_score(y_test, LinearRegression().fit(Xc_train, y_train).predict(Xc_test)), 3)\nonehot_wins = r2_all «>» r2_codes\n'),
        "check": """\
check("원-핫 R²", r2_all, 0.887)
check("번호 붙이기 R²", r2_codes, 0.784)
check("원-핫이 더 나은가", onehot_wins, True)""",
        "hints": ["나눌 표는 원-핫 인코딩한 `X_all`이고, 원-핫 R²가 더 클 때 True가 되게 비교합니다.", "빈칸은 `X_all`과 `>`입니다."],
        "explain": "범주를 원-핫으로 넣자 R²가 0.75에서 0.89로 크게 올랐습니다. 같은 정보를 번호로 넣으면 0.8 안팎에 그칩니다. 범주는 크기가 아니라 '종류'라서, 칸을 나눠 범주마다 자기 높이를 갖게 해야 합니다.",
        "wrong": ['Xa_train, Xa_test, y_train, y_test = train_test_split(X_num, y, test_size=0.25, random_state=42)\nlr_all = LinearRegression().fit(Xa_train, y_train)\nr2_all = round(r2_score(y_test, lr_all.predict(Xa_test)), 3)\n\nX_codes = rent.drop(columns=["월세"]).copy()\nfor c in ["구", "유형"]:\n    X_codes[c] = X_codes[c].astype("category").cat.codes\nXc_train, Xc_test, _, _ = train_test_split(X_codes, y, test_size=0.25, random_state=42)\nr2_codes = round(r2_score(y_test, LinearRegression().fit(Xc_train, y_train).predict(Xc_test)), 3)\nonehot_wins = r2_all > r2_codes\n'],
    },
    {
        "concept": """\
---
## 🔹 범주 계수는 '기준 범주와의 차이'
`구_서구`의 계수는 '다른 조건이 같을 때 **기준 범주(남구)**보다 서구가 몇 만 원 비싼가'입니다. 음수면 기준보다 싸다는 뜻입니다.

```python
coef = pd.Series(lr_all.coef_, index=X_all.columns)
coef["구_서구"]          # 남구 대비 서구
coef[["구_동구", "구_북구", "구_서구"]].idxmin()   # 남구 대비 가장 싼 구
```
두 범주끼리(예: 동구 vs 서구)는 두 계수를 빼서 비교합니다.""",
        "title": "범주 계수 읽기",
        "level": "중",
        "prompt": "- `lr_all`의 계수를 칸 이름이 붙은 Series `coef`로 만드시오. (빈칸 1개)\n- 남구 대비 서구의 차이를 소수 첫째 자리까지 반올림해 `west`에 저장하시오.\n- 구 셋(동·북·서) 가운데 계수가 가장 작은(남구 대비 가장 싼) 칸 이름을 `cheapest`에 저장하시오. (빈칸 1개)\n- 서구가 동구보다 몇 만 원 비싼지 소수 첫째 자리까지 `west_vs_east`에 저장하시오.",
        **mk('coef = pd.Series(lr_all.«coef_», index=X_all.columns)\nwest = round(float(coef["구_서구"]), 1)\ncheapest = coef[["구_동구", "구_북구", "구_서구"]].«idxmin»()\nwest_vs_east = round(float(coef["구_서구"] - coef["구_동구"]), 1)\n'),
        "check": """\
check("남구 대비 서구", west, -5.2)
check("가장 싼 구", cheapest, '구_북구')
check("서구 − 동구", west_vs_east, 5.5)""",
        "hints": ["계수 속성은 `coef_`, 가장 작은 값의 이름표는 `idxmin`입니다.", "빈칸은 `coef_`와 `idxmin`입니다."],
        "explain": "세 계수가 모두 음수라 남구가 가장 비싼 구입니다. 북구가 남구보다 약 16만 원 싸 가장 싸고, 서구는 동구보다 약 5.5만 원 비쌉니다. 계수 하나만 보고 '서구는 5만 원 싸다'고 말하면 **무엇보다** 싼지가 빠진 말이 됩니다.",
        "wrong": ['coef = pd.Series(lr_all.coef_, index=X_all.columns)\nwest = round(float(coef["구_서구"]), 1)\ncheapest = coef[["구_동구", "구_북구", "구_서구"]].idxmax()\nwest_vs_east = round(float(coef["구_서구"] - coef["구_동구"]), 1)\n'],
    },
    {
        "concept": """\
---
## 🔹 처음 보는 범주가 오면: `OneHotEncoder`
`get_dummies`는 학습용과 평가용을 따로 바꾸면 칸이 어긋날 수 있고, 새로 생긴 `중구` 매물이 오면 칸 자체가 없습니다. scikit-learn의 `OneHotEncoder`는 **학습용에서 본 범주를 기억**하고, `handle_unknown="ignore"`면 처음 보는 범주는 그 칸들을 모두 0으로 둡니다. `drop_first`처럼 칸을 빼지 않고 네 구에 모두 칸을 만들었으므로 기준 범주가 따로 없습니다. 그래서 '모두 0'은 어느 구와도 같지 않은, **구 효과가 꺼진** 상태입니다.

`ColumnTransformer`로 '숫자 칸은 그대로, 글자 칸은 원-핫'을 정해 파이프라인에 넣습니다.

```python
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import make_pipeline

prep = ColumnTransformer([
    ("num", "passthrough", ["면적", "역거리", "층", "연식"]),
    ("cat", OneHotEncoder(handle_unknown="ignore"), ["구", "유형"]),
])
model = make_pipeline(prep, LinearRegression())
```""",
        "title": "새 범주에 견디는 파이프라인",
        "level": "상",
        "prompt": "- 숫자 네 칸은 그대로, `구`·`유형`은 처음 보는 범주를 무시하는 `OneHotEncoder`로 바꾸는 `prep`을 완성하시오. (빈칸 2개)\n- 원래 표 `rent`(월세 제외)를 같은 방법으로 나눠 `model`을 학습하고 평가용 R²를 `r2_pipe`(소수 셋째 자리)에 저장하시오.\n- 아래 두 매물의 예측 월세를 소수 첫째 자리까지 `new_pred`에 저장하시오. 두 번째는 학습 때 없던 `중구`다.",
        **mk(f'from sklearn.compose import ColumnTransformer\nfrom sklearn.pipeline import make_pipeline\nfrom sklearn.preprocessing import OneHotEncoder\n\nprep = ColumnTransformer([\n    ("num", "passthrough", {NUM}),\n    ("cat", «OneHotEncoder»(«handle_unknown="ignore"»), ["구", "유형"]),\n])\nmodel = make_pipeline(prep, LinearRegression())\nXr_train, Xr_test, y_train, y_test = train_test_split(rent.drop(columns=["월세"]), y, test_size=0.25, random_state=42)\nmodel.fit(Xr_train, y_train)\nr2_pipe = round(r2_score(y_test, model.predict(Xr_test)), 3)\nnew = pd.DataFrame({{"면적": [25, 25], "역거리": [300, 300], "층": [5, 5], "연식": [10, 10], "구": ["서구", "중구"], "유형": ["원룸", "원룸"]}})\nnew_pred = [round(float(v), 1) for v in model.predict(new)]\n'),
        "check": """\
check("파이프라인 R²", r2_pipe, 0.887)
check("새 매물 예측", new_pred, [59.2, 56.4])""",
        "hints": ["인코더 이름은 '원-핫 인코더'를 붙여 쓴 것이고, 처음 보는 범주를 다루는 인자는 `handle_unknown`입니다.", "빈칸은 `OneHotEncoder`와 `handle_unknown=\"ignore\"`입니다."],
        "explain": "파이프라인 R²는 `get_dummies` 모델과 같은 0.887입니다(같은 정보, 같은 모델). `handle_unknown`을 빼면 기본값이 'error'라서 `중구` 매물에서 '모르는 범주'라는 오류가 납니다. `ignore`로 두면 중구는 구 칸이 모두 0이 되어 **구 효과가 꺼진 상태**로 예측됩니다. 같은 조건에서 서구 59.2, 남구 64.4, 동구 53.7인데 중구는 56.4로, 어느 구와도 같지 않은 중간쯤 값이 나옵니다.",
        "wrong": [f'from sklearn.compose import ColumnTransformer\nfrom sklearn.pipeline import make_pipeline\nfrom sklearn.preprocessing import OneHotEncoder\n\nprep = ColumnTransformer([\n    ("num", "passthrough", {NUM}),\n    ("cat", OneHotEncoder(), ["구", "유형"]),\n])\nmodel = make_pipeline(prep, LinearRegression())\nXr_train, Xr_test, y_train, y_test = train_test_split(rent.drop(columns=["월세"]), y, test_size=0.25, random_state=42)\nmodel.fit(Xr_train, y_train)\nr2_pipe = round(r2_score(y_test, model.predict(Xr_test)), 3)\nnew = pd.DataFrame({{"면적": [25, 25], "역거리": [300, 300], "층": [5, 5], "연식": [10, 10], "구": ["서구", "중구"], "유형": ["원룸", "원룸"]}})\nnew_pred = [round(float(v), 1) for v in model.predict(new)]\n'],
    },
]
