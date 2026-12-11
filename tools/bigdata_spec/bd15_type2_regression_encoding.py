"""작업형2: 회귀 전처리(인코딩·스케일링·로그변환)와 평가지표 — 가상 중고차 가격 (창작 문제)"""
import numpy as np
import pandas as pd

SLUG = "t2_04_regression_encoding"
TITLE = "작업형2 · 4세트. 회귀 전처리와 평가지표"
INTRO = """\
**유형:** 작업형2 (회귀 모델링 전처리·평가) · **도구:** pandas, scikit-learn
**진행 방식:** 중고차 가격 예측을 위해 **범주형 인코딩 → 스케일링 → RMSE·MAE → 로그변환 타깃** 순서로 연습합니다. 각 문제는 **독립적으로 실행**됩니다.
1. `____` 빈칸을 채워 완성합니다. (상 난이도는 직접 작성)
2. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다.

> 모든 데이터는 직접 만든 **가상 자료**이며 실제 시험 문제가 아닙니다. 분할은 앞 480행=학습, 뒤 120행=검증으로 고정합니다. **예상 시간:** 40분"""


def generate(outdir):
    rng = np.random.default_rng(1500)
    n = 600
    year = rng.integers(2012, 2026, n)
    km = np.round(((2026 - year) * 1.2 + rng.normal(0, 1.5, n)).clip(0.1, None), 1)
    fuel = rng.choice(["가솔린", "디젤", "전기"], n, p=[0.55, 0.30, 0.15])
    kind = rng.choice(["경차", "준중형", "SUV"], n, p=[0.25, 0.45, 0.30])
    fe = {"가솔린": 0.0, "디젤": 0.07, "전기": 0.35}
    ke = {"경차": -0.45, "준중형": 0.0, "SUV": 0.30}
    lnp = (7.0 + 0.09 * (year - 2018) - 0.035 * km + np.array([fe[f] for f in fuel])
           + np.array([ke[k] for k in kind]) + rng.normal(0, 0.18, n))
    price = np.round(np.exp(lnp)).astype(int)
    pd.DataFrame({"연식": year, "주행거리": km, "연료": fuel, "차종": kind, "가격": price}).to_csv(
        outdir / "used_cars.csv", index=False, encoding="utf-8")


DATA_DESC = ("제공된 데이터(used_cars.csv)는 가상의 중고차 600대의 연식, 주행거리(만km), 연료, 차종과 판매가격(만원)에 관한 자료이다. "
             "앞 480행을 학습(`train`), 뒤 120행을 검증(`test`)으로 사용한다.")

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 범주형 → 숫자: 원-핫 인코딩 `pd.get_dummies`
문자 범주를 모델에 넣으려면 숫자로 바꿔야 합니다. 원-핫 인코딩은 범주마다 0/1 열을 만듭니다. `drop_first=True`는 첫 범주 열을 지워 **중복(다중공선성)** 을 피합니다.

```python
d = pd.DataFrame({"색": ["빨강", "파랑", "빨강"]})
pd.get_dummies(d, columns=["색"], drop_first=True)   # 색_파랑 열 하나만 생김
```
범주 이름은 정렬 순서로 첫 번째가 지워집니다. (영문 대문자 → 한글 순)""",
        "title": "원-핫 인코딩으로 열 늘리기",
        "level": "하",
        "prompt": DATA_DESC + "\n- `연료`와 `차종`을 원-핫 인코딩(`drop_first=True`)한 `dum`을 만드시오. (빈칸 2개)\n- ① `dum`의 전체 열 개수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 연료가 디젤인 차의 수를 `dum`의 `연료_디젤` 열로 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ③ 차종이 경차인 차의 수를 `dum`의 `차종_경차` 열로 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)",
        "stub": 'import pandas as pd\n\ndf = pd.read_csv("data/used_cars.csv")\ndum = pd.____(df, columns=["연료", "차종"], drop_first=____)\nans1_cols = int(dum.shape[1])\nans1_diesel = int(dum["연료_디젤"].sum())\nans1_mini = int(dum["차종_경차"].sum())\n',
        "solution": 'import pandas as pd\n\ndf = pd.read_csv("data/used_cars.csv")\ndum = pd.get_dummies(df, columns=["연료", "차종"], drop_first=True)\nans1_cols = int(dum.shape[1])\nans1_diesel = int(dum["연료_디젤"].sum())\nans1_mini = int(dum["차종_경차"].sum())\n',
        "check": 'check("① 열 개수", ans1_cols, {a})\ncheck("② 디젤 차 수", ans1_diesel, {b})\ncheck("③ 경차 수", ans1_mini, {c})\n',
        "explain": "원래 5열(연식, 주행거리, 연료, 차종, 가격) 중 범주 2열이 사라지고 연료는 2열(디젤, 전기), 차종은 2열(경차, 준중형)로 바뀌어 3 + 2 + 2 = 7열입니다. 가솔린과 SUV는 첫 범주라 지워져 '둘 다 0'으로 표현됩니다.",
        "hints": [
            "첫 빈칸은 원-핫 인코딩 함수 이름, 둘째 빈칸은 첫 범주 열을 지우는 옵션 값(True/False)입니다.",
            "빈칸은 순서대로 `get_dummies`, `True`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 스케일링: `StandardScaler`, `MinMaxScaler`
- `StandardScaler`: 평균 0, 표준편차 1로 맞춤
- `MinMaxScaler`: 최솟값 0, 최댓값 1로 맞춤

**학습 자료로만 `fit`** 하고 검증 자료에는 `transform`만 합니다. 검증 자료로 다시 `fit`하면 정보가 새어 나갑니다(데이터 누수).

```python
sc = StandardScaler()
tr = sc.fit_transform(train[["x"]])   # 학습: 계산 + 변환
te = sc.transform(test[["x"]])        # 검증: 변환만
```""",
        "title": "학습 자료로 fit, 검증 자료는 transform",
        "level": "중",
        "prompt": DATA_DESC + "\n- `주행거리`만 사용합니다.\n- ① `StandardScaler`를 학습 자료로 `fit`한 뒤 검증 자료를 변환했을 때, 변환된 검증 값의 평균을 구하시오. (빈칸 2개)  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림\n- ② `MinMaxScaler`를 학습 자료로만 `fit`하고 검증 자료를 변환했을 때, 변환된 검증 값의 최댓값을 구하시오.  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림",
        "stub": 'import pandas as pd\nfrom sklearn.preprocessing import MinMaxScaler, StandardScaler\n\ndf = pd.read_csv("data/used_cars.csv")\ntrain, test = df.iloc[:480], df.iloc[480:]\nsc = StandardScaler()\ntr_s = sc.____(train[["주행거리"]])\nte_s = sc.____(test[["주행거리"]])\nans2_te_mean = round(float(te_s.mean()), 3)\nmm = MinMaxScaler().fit(train[["주행거리"]])\nans2_mm_max = round(float(mm.transform(test[["주행거리"]]).max()), 3)\n',
        "solution": 'import pandas as pd\nfrom sklearn.preprocessing import MinMaxScaler, StandardScaler\n\ndf = pd.read_csv("data/used_cars.csv")\ntrain, test = df.iloc[:480], df.iloc[480:]\nsc = StandardScaler()\ntr_s = sc.fit_transform(train[["주행거리"]])\nte_s = sc.transform(test[["주행거리"]])\nans2_te_mean = round(float(te_s.mean()), 3)\nmm = MinMaxScaler().fit(train[["주행거리"]])\nans2_mm_max = round(float(mm.transform(test[["주행거리"]]).max()), 3)\n',
        "check": 'check("① 변환된 검증 값 평균", ans2_te_mean, {a})\ncheck("② MinMax 검증 최댓값", ans2_mm_max, {b})\n',
        "explain": "학습 자료로 `fit_transform`, 검증 자료는 `transform`만 합니다. 그래서 변환된 검증 평균은 정확히 0이 아니고, MinMax로 바꾼 검증 값도 학습 범위를 벗어나면 1을 넘거나 0보다 작아질 수 있습니다.",
        "hints": [
            "학습 자료에는 '기준 계산과 변환을 한 번에' 하는 메서드, 검증 자료에는 '이미 계산한 기준으로 변환만' 하는 메서드를 씁니다.",
            "빈칸은 순서대로 `fit_transform`, `transform`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 회귀 평가지표: RMSE, MAE, R²
- **MAE** = 오차 절댓값의 평균 (단위는 가격과 같음)
- **RMSE** = 오차 제곱 평균의 제곱근 (큰 오차에 더 민감)
- **R²** = 설명력, 1에 가까울수록 좋음

```python
from sklearn.metrics import mean_squared_error, mean_absolute_error
rmse = mean_squared_error(y, pred) ** 0.5   # 제곱근
mae = mean_absolute_error(y, pred)
```""",
        "title": "선형회귀 RMSE·MAE·R²",
        "level": "중",
        "prompt": DATA_DESC + "\n- 입력 변수는 `연식`, `주행거리`, 목표 변수는 `가격`입니다. 학습 자료로 `LinearRegression`을 학습하고 검증 자료에서 평가합니다.\n- ① RMSE를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림\n- ② MAE를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림\n- ③ 검증 자료의 R²(`model.score`)를 구하시오.  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림",
        "stub": 'import pandas as pd\nfrom sklearn.linear_model import LinearRegression\nfrom sklearn.metrics import mean_absolute_error, mean_squared_error\n\ndf = pd.read_csv("data/used_cars.csv")\ntrain, test = df.iloc[:480], df.iloc[480:]\nfeat = ["연식", "주행거리"]\nmodel = LinearRegression().fit(train[feat], train["가격"])\npred = model.predict(test[feat])\nans3_rmse = round(mean_squared_error(test["가격"], pred) ** ____, 1)\nans3_mae = round(____(test["가격"], pred), 1)\nans3_r2 = round(model.score(test[feat], test["가격"]), 3)\n',
        "solution": 'import pandas as pd\nfrom sklearn.linear_model import LinearRegression\nfrom sklearn.metrics import mean_absolute_error, mean_squared_error\n\ndf = pd.read_csv("data/used_cars.csv")\ntrain, test = df.iloc[:480], df.iloc[480:]\nfeat = ["연식", "주행거리"]\nmodel = LinearRegression().fit(train[feat], train["가격"])\npred = model.predict(test[feat])\nans3_rmse = round(mean_squared_error(test["가격"], pred) ** 0.5, 1)\nans3_mae = round(mean_absolute_error(test["가격"], pred), 1)\nans3_r2 = round(model.score(test[feat], test["가격"]), 3)\n',
        "check": 'check("① RMSE", ans3_rmse, {a})\ncheck("② MAE", ans3_mae, {b})\ncheck("③ R²", ans3_r2, {c})\n',
        "explain": "`mean_squared_error`는 MSE(제곱 평균)이므로 `** 0.5`로 제곱근을 취해 RMSE를 만듭니다. RMSE는 MAE보다 항상 크거나 같고, 큰 오차가 있을수록 차이가 벌어집니다.",
        "hints": [
            "RMSE는 MSE의 제곱근입니다. 거듭제곱으로 제곱근을 쓰려면 지수는 몇일까요? 두 번째는 '오차 절댓값 평균'을 구하는 함수입니다(import한 것 중 하나).",
            "빈칸은 순서대로 `0.5`, `mean_absolute_error`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 로그변환 타깃 `np.log1p` / `np.expm1`
가격처럼 오른쪽으로 길게 치우친 값은 `np.log1p(y)`로 변환해 학습하면 안정적입니다. 예측값은 `np.expm1(...)`로 **원래 단위로 되돌린 뒤** 평가해야 합니다.

```python
model.fit(X_tr, np.log1p(y_tr))
pred = np.expm1(model.predict(X_te))     # 원래 단위 가격
```
범주형은 `pd.get_dummies(..., drop_first=True, dtype=int)`로 숫자 열로 바꿉니다.""",
        "title": "로그변환 타깃 vs 원래 타깃",
        "level": "상",
        "prompt": DATA_DESC + "\n- 입력 변수는 `연식`, `주행거리`, `연료`, `차종`(범주형은 `drop_first=True`, `dtype=int`로 원-핫 인코딩), 목표 변수는 `가격`입니다.\n- ① 가격 그대로 `LinearRegression`을 학습했을 때 검증 자료의 RMSE를 구하시오.  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림\n- ② `np.log1p(가격)`을 목표로 학습한 뒤 예측을 `np.expm1`로 되돌렸을 때 검증 자료의 RMSE를 구하시오.  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림\n- ③ ②의 되돌린 예측값을 `pred` 열 하나로 `result.csv`에 저장(`index=False`)하고, 저장한 파일을 다시 읽어 행 수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)",
        "stub": 'import numpy as np\nimport pandas as pd\nfrom sklearn.linear_model import LinearRegression\nfrom sklearn.metrics import mean_squared_error\n\ndf = pd.read_csv("data/used_cars.csv")\n# 사용자 코딩\nans4_rmse_raw = None   # ① 여기에 작성\nans4_rmse_log = None   # ② 여기에 작성\nans4_rows = None       # ③ 여기에 작성\n',
        "solution": 'import numpy as np\nimport pandas as pd\nfrom sklearn.linear_model import LinearRegression\nfrom sklearn.metrics import mean_squared_error\n\ndf = pd.read_csv("data/used_cars.csv")\nX = pd.get_dummies(df[["연식", "주행거리", "연료", "차종"]], columns=["연료", "차종"], drop_first=True, dtype=int)\ny = df["가격"]\nX_tr, X_te, y_tr, y_te = X.iloc[:480], X.iloc[480:], y.iloc[:480], y.iloc[480:]\nm_raw = LinearRegression().fit(X_tr, y_tr)\nans4_rmse_raw = round(mean_squared_error(y_te, m_raw.predict(X_te)) ** 0.5, 1)\nm_log = LinearRegression().fit(X_tr, np.log1p(y_tr))\npred = np.expm1(m_log.predict(X_te))\nans4_rmse_log = round(mean_squared_error(y_te, pred) ** 0.5, 1)\npd.DataFrame({"pred": pred}).to_csv("result.csv", index=False)\nans4_rows = len(pd.read_csv("result.csv"))\n',
        "check": 'check("① 원래 타깃 RMSE", ans4_rmse_raw, {a})\ncheck("② 로그 타깃 RMSE", ans4_rmse_log, {b})\ncheck("③ result.csv 행 수", ans4_rows, {c})\n',
        "explain": "가격은 연식·연료·차종이 곱해지듯 영향을 주므로 로그를 취하면 선형 관계에 가깝습니다. 로그 타깃 모델이 원래 타깃 모델보다 RMSE가 작게 나옵니다. 되돌린 예측 120개가 `result.csv`로 저장됩니다.",
        "hints": [
            "`pd.get_dummies`를 `df[[...]]`에 적용해 `X`를 만든 뒤 `iloc[:480]`, `iloc[480:]`로 나눕니다. ②는 `LinearRegression().fit(X_tr, np.log1p(y_tr))` 후 `np.expm1(예측)`으로 되돌린 값으로 RMSE를 계산합니다.",
            "RMSE = `mean_squared_error(y_te, pred) ** 0.5`. ③은 `pd.DataFrame({'pred': pred}).to_csv('result.csv', index=False)` 후 `len(pd.read_csv('result.csv'))`.",
        ],
    },
]

# <EXP> (tools 스크립트가 정답 코드를 실행해 자동으로 채우는 기대값)
_EXP = [
    {'a': 7, 'b': 179, 'c': 149},
    {'a': -0.154, 'b': 0.888},
    {'a': 494.6, 'b': 329.8, 'c': 0.579},
    {'a': 371.0, 'b': 241.6, 'c': 120},
]
# </EXP>
for _p, _e in zip(PROBLEMS, _EXP):
    _p["check"] = _p["check"].format(**{k: repr(v) for k, v in _e.items()})
