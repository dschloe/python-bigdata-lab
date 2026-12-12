"""시험 모드용 작업형2 문항 (창작). 학습·평가 CSV로 예측 모형을 만들어 result.csv(pred 1칸)를 만든다.

모든 데이터는 가상 자료다. 평가(test) 정답은 공개 파일에 없고 `answer_key()` 로만 얻는다(사이트에는 채점용으로 들어간다).
"""
import numpy as np
import pandas as pd

ITEMS = []


def _item(**kw):
    ITEMS.append(kw)


# ---------------------------------------------------------------- 분류 (F1)
def _gen_loan(outdir):
    rng = np.random.default_rng(2201)

    def make(n, start):
        income = np.round(rng.lognormal(3.6, 0.35, n), 1)          # 월소득(만원)
        debt = np.round(income * rng.uniform(0.5, 6.0, n), 1)       # 부채(만원)
        age = rng.integers(22, 66, n)
        late = rng.poisson(0.8, n)                                   # 과거 연체 횟수
        job = rng.choice(["정규직", "계약직", "자영업"], n, p=[0.55, 0.25, 0.2])
        eff = {"정규직": -0.5, "계약직": 0.3, "자영업": 0.6}
        z = 2.4 * (-1.1 + 0.55 * late + 0.35 * (debt / income - 3) - 0.015 * (income - 40)
                   + np.array([eff[j] for j in job]) - 0.01 * (age - 40))
        y = (rng.random(n) < 1 / (1 + np.exp(-z))).astype(int)
        df = pd.DataFrame({"고객번호": np.arange(start, start + n), "월소득": income, "부채": debt,
                           "나이": age, "과거연체": late, "직업": job})
        df.loc[rng.choice(n, int(n * 0.04), replace=False), "월소득"] = np.nan
        return df, y

    tr, ytr = make(1000, 1)
    te, yte = make(300, 5001)
    tr["연체"] = ytr
    tr.to_csv(outdir / "loan_train.csv", index=False, encoding="utf-8")
    te.to_csv(outdir / "loan_test.csv", index=False, encoding="utf-8")
    return yte


_LOAN_SOLUTION = '''import pandas as pd
from sklearn.ensemble import RandomForestClassifier

SEED = 42
train = pd.read_csv("data/loan_train.csv")
test = pd.read_csv("data/loan_test.csv")

med = train["월소득"].median()
for d in (train, test):
    d["월소득"] = d["월소득"].fillna(med)
    d["부채비율"] = d["부채"] / d["월소득"]

y = train["연체"]
X = pd.get_dummies(train.drop(columns=["고객번호", "연체"]), columns=["직업"])
X_test = pd.get_dummies(test.drop(columns=["고객번호"]), columns=["직업"]).reindex(columns=X.columns, fill_value=0)

model = RandomForestClassifier(n_estimators=300, min_samples_leaf=3, class_weight="balanced", random_state=SEED)
model.fit(X, y)
pd.DataFrame({"pred": model.predict(X_test)}).to_csv("result.csv", index=False)
'''

_item(
    id="X2-loan", type=2, title="대출 연체 예측 (분류)", gen=_gen_loan, key_is_labels=True,
    files=["loan_train.csv", "loan_test.csv"],
    statement=(
        "제공된 데이터(`loan_train.csv`, `loan_test.csv`)는 가상의 대출 고객 정보와 연체 여부에 관한 자료이다. "
        "`loan_train.csv`에는 연체 여부(`연체`, 1=연체, 0=정상)가 있고 `loan_test.csv`에는 없다.\n\n"
        "학습 데이터로 연체 여부를 예측하는 모형을 만들고, 평가 데이터(`loan_test.csv`)의 연체 여부를 예측하여 "
        "아래 형식의 CSV 파일로 제출하시오.\n\n"
        "- 평가지표: **F1-score** (연체=1을 양성으로 본다)\n"
        "- 제출 파일명: `result.csv`\n"
        "- 제출 칼럼: `pred` (예측한 0 또는 1, **칼럼 1개**)\n"
        "- 행 수: 평가 데이터의 행 수와 같아야 한다.\n"
        "- `월소득`에는 결측치가 있다. 재현을 위해 모형의 난수(`random_state`)를 **고정**하시오(SEED 미고정 시 제출 후 결과가 달라질 수 있다)."
    ),
    spec={"filename": "result.csv", "column": "pred", "metric": "f1", "higher_better": True, "kind": "label"},
    starter='import pandas as pd\n\ntrain = pd.read_csv("data/loan_train.csv")\ntest = pd.read_csv("data/loan_test.csv")\n\n# 사용자 코딩\n\n# 제출 형식: pred 칼럼 1개, index 없음\n# pd.DataFrame({"pred": ...}).to_csv("result.csv", index=False)\n',
    solution=_LOAN_SOLUTION,
    explain="결측은 학습 데이터 중앙값으로 채우고, 범주형은 원-핫으로 바꾼 뒤 학습·평가의 열을 `reindex`로 맞춥니다. 양성이 적은 데이터라 `class_weight='balanced'`가 F1에 도움이 됩니다. 마지막에 `index=False`를 빼먹지 마세요.",
)


# ---------------------------------------------------------------- 회귀 (RMSE)
def _gen_car(outdir):
    rng = np.random.default_rng(2202)

    def make(n, start, label):
        year = rng.integers(2008, 2025, n)
        km = np.round(rng.gamma(4, 18000, n).clip(2000, 320000), -2)
        cc = rng.choice([1000, 1600, 2000, 2500], n, p=[0.2, 0.4, 0.3, 0.1])
        fuel = rng.choice(["가솔린", "디젤", "하이브리드"], n, p=[0.5, 0.35, 0.15])
        fe = {"가솔린": 0, "디젤": 90, "하이브리드": 260}
        df = pd.DataFrame({"차량번호": np.arange(start, start + n), "연식": year, "주행거리": km,
                           "배기량": cc, "연료": fuel})
        price = (420 + 62 * (year - 2008) - 0.0035 * km + 0.19 * cc
                 + np.array([fe[f] for f in fuel]) + rng.normal(0, 70, n))
        df.loc[rng.choice(n, int(n * 0.05), replace=False), "주행거리"] = np.nan
        return df, np.round(price)

    tr, ptr = make(800, 1, True)
    te, pte = make(200, 9001, False)
    tr["가격"] = ptr
    tr.to_csv(outdir / "car_train.csv", index=False, encoding="utf-8")
    te.to_csv(outdir / "car_test.csv", index=False, encoding="utf-8")
    return pte


_CAR_SOLUTION = '''import pandas as pd
from sklearn.ensemble import GradientBoostingRegressor

SEED = 7
train = pd.read_csv("data/car_train.csv")
test = pd.read_csv("data/car_test.csv")

med = train["주행거리"].median()
for d in (train, test):
    d["주행거리"] = d["주행거리"].fillna(med)

y = train["가격"]
X = pd.get_dummies(train.drop(columns=["차량번호", "가격"]), columns=["연료"])
X_test = pd.get_dummies(test.drop(columns=["차량번호"]), columns=["연료"]).reindex(columns=X.columns, fill_value=0)

model = GradientBoostingRegressor(n_estimators=300, max_depth=3, learning_rate=0.05, random_state=SEED)
model.fit(X, y)
pd.DataFrame({"pred": model.predict(X_test)}).to_csv("result.csv", index=False)
'''

_item(
    id="X2-car", type=2, title="중고차 가격 예측 (회귀)", gen=_gen_car, key_is_labels=False,
    files=["car_train.csv", "car_test.csv"],
    statement=(
        "제공된 데이터(`car_train.csv`, `car_test.csv`)는 가상의 중고차 매물 정보와 판매 가격(만원)에 관한 자료이다. "
        "`car_train.csv`에는 `가격`이 있고 `car_test.csv`에는 없다.\n\n"
        "학습 데이터로 가격을 예측하는 모형을 만들고, 평가 데이터(`car_test.csv`)의 가격을 예측하여 아래 형식의 CSV 파일로 제출하시오.\n\n"
        "- 평가지표: **RMSE** (작을수록 좋다)\n"
        "- 제출 파일명: `result.csv`\n"
        "- 제출 칼럼: `pred` (예측한 가격, **칼럼 1개**)\n"
        "- 행 수: 평가 데이터의 행 수와 같아야 한다.\n"
        "- `주행거리`에는 결측치가 있다. 재현을 위해 모형의 난수(`random_state`)를 **고정**하시오."
    ),
    spec={"filename": "result.csv", "column": "pred", "metric": "rmse", "higher_better": False, "kind": "value"},
    starter='import pandas as pd\n\ntrain = pd.read_csv("data/car_train.csv")\ntest = pd.read_csv("data/car_test.csv")\n\n# 사용자 코딩\n\n# 제출 형식: pred 칼럼 1개, index 없음\n# pd.DataFrame({"pred": ...}).to_csv("result.csv", index=False)\n',
    solution=_CAR_SOLUTION,
    explain="회귀는 RMSE로 채점합니다. 연료는 원-핫으로, 결측 주행거리는 학습 데이터 중앙값으로 채웠습니다. 평가 데이터에도 학습 때와 똑같은 전처리를 하고 열 순서를 맞추는 것이 핵심입니다.",
)
