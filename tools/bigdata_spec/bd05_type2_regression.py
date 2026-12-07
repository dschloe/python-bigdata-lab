"""작업형2: 회귀 모델링 — 가상 아파트 가격 예측 (창작 문제)"""
import numpy as np
import pandas as pd

SLUG = "t2_02_regression"
TITLE = "작업형2 · 2세트. 아파트 가격 회귀"
INTRO = """\
**유형:** 작업형2 (회귀 모델링 후 예측 결과 제출) · **도구:** pandas, scikit-learn  
**진행 방식:** 데이터 확인 → 전처리·분할 → 선형회귀 → 랜덤포레스트 RMSE → 예측 파일 저장을 **단계별 문제**로 나눴습니다. 앞 문제의 변수를 이어서 씁니다.
1. `____` 빈칸을 채워 완성합니다. (상 난이도는 직접 작성)
2. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다.

> 모든 데이터는 직접 만든 **가상 자료**이며 실제 시험 문제가 아닙니다.  
> `연식`에는 결측 6%, `면적`에는 입력 오류(이상치) 약 1%가 들어 있습니다. **예상 시간:** 40분"""

RMSE_MAX = 4200


def _make(rng, n, with_label, start_id):
    area = np.round(rng.normal(70, 20, n).clip(25, 160), 1)
    rooms = np.clip(np.round(area / 30 + rng.normal(0, 0.5, n)), 1, 6).astype(int)
    age = rng.integers(1, 36, n).astype(float)
    dist = np.round(rng.exponential(600, n).clip(50, 3000))
    floor = rng.integers(1, 21, n)
    region = rng.choice(["강남", "마포", "노원"], n, p=[0.25, 0.35, 0.4])
    bonus = {"강남": 9000, "마포": 4000, "노원": 0}
    df = pd.DataFrame({
        "id": np.arange(start_id, start_id + n), "면적": area, "방수": rooms, "연식": age,
        "역거리": dist, "층": floor, "지역": region,
    })
    if with_label:
        price = (4000 + 380 * area + 800 * rooms - 120 * age - 2.0 * dist + 15 * floor
                 + np.array([bonus[r] for r in region]) + rng.normal(0, 2500, n))
        df["가격"] = np.round(price).astype(int)
        bad = rng.choice(n, max(1, int(n * 0.01)), replace=False)  # 면적 입력 오류 1%
        df.loc[bad, "면적"] = np.round(df.loc[bad, "면적"] * 2.5, 1)
    miss = rng.choice(n, int(n * 0.06), replace=False)  # 연식 결측 6%
    df.loc[miss, "연식"] = np.nan
    return df


def generate(outdir):
    rng = np.random.default_rng(505)
    _make(rng, 800, True, 1).to_csv(outdir / "house_train.csv", index=False, encoding="utf-8")
    _make(rng, 200, False, 1001).to_csv(outdir / "house_test.csv", index=False, encoding="utf-8")


DATA_DESC = ("제공된 데이터(house_train.csv, house_test.csv)는 가상의 아파트 매물 정보와 가격(만원)에 관한 자료이다. "
             "`house_train.csv`에는 정답 `가격`이 있고 `house_test.csv`에는 없다.")

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 상관계수
`a.corr(b)`는 두 컬럼의 피어슨 상관계수(−1~1)입니다. 1에 가까울수록 같이 커집니다.

```python
df["x"].corr(df["y"])
```""",
        "title": "상관계수와 평균 가격",
        "level": "하",
        "prompt": DATA_DESC + "\n- ① `house_train.csv`에서 `면적`과 `가격`의 상관계수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림\n- ② `가격`의 평균을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림",
        "stub": 'import pandas as pd\n\ndf = pd.read_csv("data/house_train.csv")\nans1_corr = round(df["면적"].corr(df["____"]), 2)\nans1_mean = round(df["가격"].____(), 1)\n',
        "solution": 'import pandas as pd\n\ndf = pd.read_csv("data/house_train.csv")\nans1_corr = round(df["면적"].corr(df["가격"]), 2)\nans1_mean = round(df["가격"].mean(), 1)\n',
        "check": 'check("① 면적-가격 상관계수", ans1_corr, {a})\ncheck("② 가격 평균", ans1_mean, {b})\n',
        "explain": "면적이 클수록 가격이 오르지만, 면적에 입력 오류(약 2.5배 값)가 약 1%(8행) 섞여 있어서 상관계수가 1보다 낮게 나옵니다.",
        "hints": [
            "상관을 구할 상대 컬럼은 문제에 적힌 두 번째 변수입니다. 평균을 구하는 메서드는?",
            "첫 번째 빈칸은 `가격`, 두 번째 빈칸은 `mean`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 전처리와 학습·검증 분할
결측은 중앙값으로 채우고 범주형은 원-핫으로 바꿉니다. 회귀에서는 `stratify`를 쓰지 않습니다.

```python
X = pd.get_dummies(df.drop(columns=["id", "y"]), columns=["cat"])
X_tr, X_va, y_tr, y_va = train_test_split(X, y, test_size=0.25, random_state=1)
```""",
        "title": "X, y 만들고 나누기",
        "level": "중",
        "prompt": DATA_DESC + "\n- ① `연식`의 결측치를 중앙값으로 채우시오. (빈칸 1개)\n- ② `id`와 `가격`을 뺀 나머지로 `X`를 만들되 `지역`을 원-핫 인코딩하고, `가격`은 `y`로 하시오. (빈칸 1개)\n- ③ 학습:검증을 75:25(`random_state=42`)로 나누어 학습 데이터 행 수와 `X`의 컬럼 수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)",
        "stub": 'from sklearn.model_selection import train_test_split\n\ndf = pd.read_csv("data/house_train.csv")\ndf["연식"] = df["연식"].fillna(df["연식"].____())\nX = pd.get_dummies(df.drop(columns=["id", "가격"]), columns=["____"])\ny = df["가격"]\nX_train, X_valid, y_train, y_valid = train_test_split(X, y, test_size=0.25, random_state=42)\nans2_train_rows = len(X_train)\nans2_features = X.shape[1]\n',
        "solution": 'from sklearn.model_selection import train_test_split\n\ndf = pd.read_csv("data/house_train.csv")\ndf["연식"] = df["연식"].fillna(df["연식"].median())\nX = pd.get_dummies(df.drop(columns=["id", "가격"]), columns=["지역"])\ny = df["가격"]\nX_train, X_valid, y_train, y_valid = train_test_split(X, y, test_size=0.25, random_state=42)\nans2_train_rows = len(X_train)\nans2_features = X.shape[1]\n',
        "check": 'check("③ 학습 데이터 행 수", ans2_train_rows, {a})\ncheck("③ X의 컬럼 수", ans2_features, {b})\n',
        "explain": "800행의 75%는 600행입니다. 수치형 5개(면적·방수·연식·역거리·층) + 지역 원-핫 3개 = 8개 컬럼입니다.",
        "hints": [
            "첫 빈칸은 결측을 채울 대표값(중앙값), 둘째 빈칸은 원-핫 인코딩할 범주형 컬럼 이름입니다.",
            "첫 번째 빈칸은 `median`, 두 번째 빈칸은 `지역`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 선형회귀의 계수
`LinearRegression`을 학습하면 `coef_`에 컬럼 순서대로 계수가 들어갑니다. 계수는 "다른 조건이 같을 때 그 변수가 1 늘면 예측이 얼마 변하는지"입니다.

```python
model = LinearRegression()
model.fit(X_tr, y_tr)
model.coef_[list(X.columns).index("x")]
```""",
        "title": "선형회귀 면적 계수",
        "level": "중",
        "prompt": DATA_DESC + "\n- ① 학습 데이터로 `LinearRegression`을 학습하시오. (빈칸 2개)\n- ② `면적` 컬럼의 회귀계수를 구하시오.  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림",
        "stub": 'from sklearn.linear_model import LinearRegression\n\nmodel = ____()\nmodel.____(X_train, y_train)\nans3_coef = round(float(model.coef_[list(X.columns).index("면적")]), 1)\n',
        "solution": 'from sklearn.linear_model import LinearRegression\n\nmodel = LinearRegression()\nmodel.fit(X_train, y_train)\nans3_coef = round(float(model.coef_[list(X.columns).index("면적")]), 1)\n',
        "check": 'check("② 면적 회귀계수", ans3_coef, {a})\n',
        "explain": "원래 면적 1㎡당 약 380만원이 되도록 데이터를 만들었지만, 입력 오류(약 2.5배)가 섞여 있어 추정 계수가 조금 다르게 나옵니다. 이상치가 선형회귀를 얼마나 흔드는지 보여주는 예입니다.",
        "hints": [
            "모델 클래스 이름과, 학습을 시키는 메서드 이름이 각각 필요합니다.",
            "첫 번째 빈칸은 `LinearRegression`, 두 번째 빈칸은 `fit`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 RMSE
`mean_squared_error`의 제곱근이 RMSE이고, 예측 오차의 평균적인 크기(가격과 같은 단위)입니다.

```python
rmse = mean_squared_error(y_va, pred) ** 0.5
```""",
        "title": "랜덤포레스트 RMSE",
        "level": "중",
        "prompt": DATA_DESC + f"\n- ① `RandomForestRegressor`(`n_estimators=200`, `random_state=42`)를 학습하고 검증 데이터의 RMSE를 구하시오. (빈칸 1개)\n- ② RMSE가 {RMSE_MAX} 이하인지 구하시오.  \n  ☞ **【제출 형식】** True/False",
        "stub": 'from sklearn.ensemble import RandomForestRegressor\nfrom sklearn.metrics import mean_squared_error\n\nrf = RandomForestRegressor(n_estimators=____, random_state=42)\nrf.fit(X_train, y_train)\nrmse = mean_squared_error(y_valid, rf.predict(X_valid)) ** 0.5\nans4_rmse_ok = bool(rmse <= ' + str(RMSE_MAX) + ')\n',
        "solution": 'from sklearn.ensemble import RandomForestRegressor\nfrom sklearn.metrics import mean_squared_error\n\nrf = RandomForestRegressor(n_estimators=200, random_state=42)\nrf.fit(X_train, y_train)\nrmse = mean_squared_error(y_valid, rf.predict(X_valid)) ** 0.5\nans4_rmse_ok = bool(rmse <= ' + str(RMSE_MAX) + ')\n',
        "check": 'check("② RMSE 통과", ans4_rmse_ok, {a})\n',
        "explain": "데이터에 넣은 잡음의 표준편차가 약 2,500만원이라 RMSE가 그보다 크게 줄어들 수는 없습니다. 임계값은 그 정도를 감안해 잡았습니다.",
        "hints": [
            "`n_estimators`는 나무 개수이고 문제에 적힌 값을 씁니다.",
            "빈칸에는 `200`을 쓰세요.",
        ],
    },
    {
        "concept": """\
---
## 🔹 전체 학습 후 테스트 예측
최종 제출에서는 검증 분할 없이 **전체 학습 데이터**로 다시 학습한 모델로 테스트를 예측합니다. 테스트 전처리는 학습과 똑같이 하고 컬럼은 `reindex`로 맞춥니다.

```python
final = Model().fit(X, y)
final.predict(X_test)
```""",
        "title": "제출 파일 만들기",
        "level": "상",
        "prompt": DATA_DESC + "\n- ① `house_test.csv`의 `연식` 결측을 **학습 데이터 `연식`의 중앙값**으로 채우고, `지역`을 원-핫 인코딩한 뒤 컬럼을 `X`와 같게 맞추시오.\n- ② 전체 학습 데이터(`X`, `y`)로 `RandomForestRegressor`(`n_estimators=200`, `random_state=42`)를 학습해 테스트를 예측하시오.\n- ③ `id`, `예측가격` 두 컬럼의 `submission.csv`로 저장하시오(인덱스 제외).\n- ④ 저장한 파일의 컬럼 목록, 행 수, 예측가격에 결측이 없는지 구하시오.",
        "stub": 'test = pd.read_csv("data/house_test.csv")\n# 사용자 코딩\nans5_cols = None    # ④ 여기에 작성\nans5_rows = None    # ④ 여기에 작성\nans5_no_nan = None  # ④ 여기에 작성\n',
        "solution": 'test = pd.read_csv("data/house_test.csv")\ntest["연식"] = test["연식"].fillna(df["연식"].median())\nX_test = pd.get_dummies(test.drop(columns=["id"]), columns=["지역"])\nX_test = X_test.reindex(columns=X.columns, fill_value=0)\nfinal = RandomForestRegressor(n_estimators=200, random_state=42)\nfinal.fit(X, y)\nsubmission = pd.DataFrame({"id": test["id"], "예측가격": final.predict(X_test)})\nsubmission.to_csv("submission.csv", index=False)\nsaved = pd.read_csv("submission.csv")\nans5_cols = list(saved.columns)\nans5_rows = len(saved)\nans5_no_nan = bool(saved["예측가격"].notna().all())\n',
        "check": 'check("④ 제출 파일 컬럼", ans5_cols, {a})\ncheck("④ 제출 파일 행 수", ans5_rows, {b})\ncheck("④ 예측가격 결측 없음", ans5_no_nan, {c})\n',
        "explain": "테스트 200행 전체에 예측값이 한 줄씩 있어야 합니다. 테스트 결측은 반드시 '학습 데이터의 중앙값'으로 채웁니다(테스트 자신의 통계로 채우면 안 됩니다).",
        "hints": [
            "테스트 전처리 → `fit(X, y)`로 전체 학습 → `predict` → DataFrame → `to_csv(index=False)` 순서로 하세요.",
            "`test['연식'].fillna(df['연식'].median())`, `pd.get_dummies(..., columns=['지역']).reindex(columns=X.columns, fill_value=0)`, 마지막에 파일을 다시 읽어 검사하세요.",
        ],
    },
]

# <EXP> (tools 스크립트가 정답 코드를 실행해 자동으로 채우는 기대값)
_EXP = [
    {'a': 0.81, 'b': 33365.0},
    {'a': 600, 'b': 8},
    {'a': 287.8},
    {'a': True},
    {'a': ['id', '예측가격'], 'b': 200, 'c': True},
]
# </EXP>
for _p, _e in zip(PROBLEMS, _EXP):
    _p["check"] = _p["check"].format(**{k: repr(v) for k, v in _e.items()})
