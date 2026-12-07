"""작업형2: 분류 모델링 — 가상 통신사 고객 이탈 예측 (창작 문제)"""
import numpy as np
import pandas as pd

SLUG = "t2_01_classification"
TITLE = "작업형2 · 1세트. 고객 이탈 분류"
INTRO = """\
**유형:** 작업형2 (분류 모델링 후 예측 결과 제출) · **도구:** pandas, scikit-learn  
**진행 방식:** 실제 시험처럼 하나의 흐름(데이터 확인 → 전처리 → 학습·검증 → 예측 파일 저장)을 **단계별 문제**로 나눴습니다. 앞 문제의 변수를 이어서 씁니다.
1. `____` 빈칸을 채워 완성합니다. (상 난이도는 직접 작성)
2. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다.

> 모든 데이터는 직접 만든 **가상 자료**이며 실제 시험 문제가 아닙니다.  
> `월요금`에는 결측치가 일부러 들어 있습니다. **예상 시간:** 40분"""

AUC_MIN = 0.8
F1_MIN = 0.6


def _make(rng, n, with_label, start_id):
    months = rng.integers(1, 73, n)
    fee = np.round(rng.normal(60, 18, n).clip(20, 130), 1)
    calls = rng.poisson(2.2, n)
    contract = rng.choice(["월단위", "1년", "2년"], n, p=[0.5, 0.3, 0.2])
    df = pd.DataFrame({
        "고객ID": [f"C{start_id + i:05d}" for i in range(n)],
        "가입개월": months, "월요금": fee, "문의횟수": calls, "계약유형": contract,
    })
    if with_label:
        eff = {"월단위": 1.4, "1년": 0.0, "2년": -1.6}
        logit = (-1.6 + 1.0 * (calls - 2) - 0.07 * (months - 24) + 0.045 * (fee - 60)
                 + np.array([eff[c] for c in contract]))
        prob = 1 / (1 + np.exp(-logit))
        df["이탈"] = (rng.random(n) < prob).astype(int)
    miss = rng.choice(n, int(n * 0.05), replace=False)  # 월요금 결측 5%
    df.loc[miss, "월요금"] = np.nan
    return df


def generate(outdir):
    rng = np.random.default_rng(404)
    _make(rng, 1200, True, 1).to_csv(outdir / "churn_train.csv", index=False, encoding="utf-8")
    _make(rng, 300, False, 2001).to_csv(outdir / "churn_test.csv", index=False, encoding="utf-8")


DATA_DESC = ("제공된 데이터(churn_train.csv, churn_test.csv)는 가상의 통신사 고객의 이용 정보와 이탈 여부에 관한 자료이다. "
             "`churn_train.csv`에는 정답 `이탈`(1=이탈, 0=유지)이 있고 `churn_test.csv`에는 없다.")

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 데이터 확인
`shape[0]`은 행 수입니다. 0/1로 된 컬럼의 `mean()`은 1의 **비율**입니다.

```python
df.shape[0]          # 행 수
df["y"].mean()       # 1의 비율
```""",
        "title": "학습 데이터 확인",
        "level": "하",
        "prompt": DATA_DESC + "\n- ① `churn_train.csv`의 행 수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 이탈(`이탈`=1) 고객의 비율(%)을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림",
        "stub": 'import pandas as pd\n\ndf = pd.read_csv("data/churn_train.csv")\nans1_rows = df.shape[____]\nans1_rate = round(df["이탈"].____() * 100, 1)\n',
        "solution": 'import pandas as pd\n\ndf = pd.read_csv("data/churn_train.csv")\nans1_rows = df.shape[0]\nans1_rate = round(df["이탈"].mean() * 100, 1)\n',
        "check": 'check("① 학습 데이터 행 수", ans1_rows, {a})\ncheck("② 이탈 비율(%)", ans1_rate, {b})\n',
        "explain": "학습 데이터는 1,200행이고, 이탈 비율은 불균형(약 3~4할)입니다. 이런 데이터에서는 정확도만 보면 위험해서 AUC·F1을 씁니다.",
        "hints": [
            "행 수는 `shape`의 어느 위치일까요? 0/1 컬럼의 평균은 1의 비율입니다.",
            "첫 번째 빈칸은 `0`, 두 번째 빈칸은 `mean`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 전처리: 결측·범주형·정답 분리
결측은 `fillna`, 범주형은 `pd.get_dummies`로 0/1 컬럼(원-핫)으로 바꿉니다. 정답 컬럼은 `y`로 따로 빼고, 학습에 쓸 필요 없는 ID와 정답은 `X`에서 뺍니다.

```python
df["x"] = df["x"].fillna(df["x"].median())
X = pd.get_dummies(df.drop(columns=["id", "y"]), columns=["cat"])
```""",
        "title": "전처리와 X, y 만들기",
        "level": "중",
        "prompt": DATA_DESC + "\n- ① `월요금`의 결측치를 중앙값으로 채우고, 정답 `이탈`은 `y`로 분리하시오. (빈칸 1개)\n- ② `고객ID`와 `이탈`을 뺀 나머지로 `X`를 만들되 `계약유형`은 원-핫 인코딩하시오. (빈칸 1개)\n- ③ 만들어진 `X`의 컬럼 수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)",
        "stub": 'df = pd.read_csv("data/churn_train.csv")\ndf["월요금"] = df["월요금"].fillna(df["월요금"].____())\ny = df["이탈"]\nX = pd.get_dummies(df.drop(columns=["고객ID", "____"]), columns=["계약유형"])\nans2_features = X.shape[1]\n',
        "solution": 'df = pd.read_csv("data/churn_train.csv")\ndf["월요금"] = df["월요금"].fillna(df["월요금"].median())\ny = df["이탈"]\nX = pd.get_dummies(df.drop(columns=["고객ID", "이탈"]), columns=["계약유형"])\nans2_features = X.shape[1]\n',
        "check": 'check("③ X의 컬럼 수", ans2_features, {a})\n',
        "explain": "수치형 3개(가입개월·월요금·문의횟수) + `계약유형` 원-핫 3개 = 6개입니다. 정답(`이탈`)을 X에 남기면 '정답 누수'가 생겨 성능이 부풀려집니다.",
        "hints": [
            "첫 빈칸은 결측을 채울 대표값(중앙값), 둘째 빈칸은 X에서 빼야 하는 정답 컬럼 이름입니다.",
            "첫 번째 빈칸은 `median`, 두 번째 빈칸은 `이탈`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 검증 분할, 랜덤포레스트, AUC
`train_test_split`으로 학습/검증을 나누고(`stratify=y`는 정답 비율 유지), 모델을 학습한 뒤 `predict_proba(...)[:, 1]`(이탈 확률)로 `roc_auc_score`를 계산합니다.

```python
X_tr, X_va, y_tr, y_va = train_test_split(X, y, test_size=0.2, random_state=1, stratify=y)
model = RandomForestClassifier(n_estimators=100, random_state=1).fit(X_tr, y_tr)
roc_auc_score(y_va, model.predict_proba(X_va)[:, 1])
```""",
        "title": "학습·검증과 AUC",
        "level": "중",
        "prompt": DATA_DESC + f"\n- ① 앞 문제의 `X`, `y`를 검증용 20%로 나누시오(`random_state=42`, `stratify=y`). (빈칸 2개)\n- ② `RandomForestClassifier`(`n_estimators=200`, `random_state=42`)로 학습하시오. (빈칸 1개)\n- ③ 검증 데이터의 행 수와, 검증 AUC가 {AUC_MIN} 이상인지 구하시오.  \n  ☞ **【제출 형식】** 행 수는 정수, AUC 통과 여부는 True/False",
        "stub": 'from sklearn.model_selection import train_test_split\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.metrics import roc_auc_score\n\nX_train, X_valid, y_train, y_valid = train_test_split(X, y, test_size=____, random_state=____, stratify=y)\nmodel = RandomForestClassifier(n_estimators=____, random_state=42)\nmodel.fit(X_train, y_train)\nauc = roc_auc_score(y_valid, model.predict_proba(X_valid)[:, 1])\nans3_valid_rows = len(X_valid)\nans3_auc_ok = bool(auc >= ' + str(AUC_MIN) + ')\n',
        "solution": 'from sklearn.model_selection import train_test_split\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.metrics import roc_auc_score\n\nX_train, X_valid, y_train, y_valid = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)\nmodel = RandomForestClassifier(n_estimators=200, random_state=42)\nmodel.fit(X_train, y_train)\nauc = roc_auc_score(y_valid, model.predict_proba(X_valid)[:, 1])\nans3_valid_rows = len(X_valid)\nans3_auc_ok = bool(auc >= ' + str(AUC_MIN) + ')\n',
        "check": 'check("③ 검증 데이터 행 수", ans3_valid_rows, {a})\ncheck("③ 검증 AUC 통과", ans3_auc_ok, {b})\n',
        "explain": "1,200행의 20%는 240행입니다. 이탈에 영향을 주는 변수(계약유형·문의횟수 등)가 뚜렷하게 들어 있어서 랜덤포레스트로도 AUC가 충분히 높게 나옵니다.",
        "hints": [
            "검증용 20%는 `test_size`에 0.2, 시드는 문제에 적혀 있고, 나무 개수도 적혀 있습니다.",
            "빈칸은 차례로 `0.2`, `42`, `200`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 테스트 데이터 예측과 제출 파일
테스트 데이터에도 **학습 때와 똑같은 전처리**를 합니다. 원-핫 인코딩 후 컬럼이 달라질 수 있어서 `reindex(columns=X.columns, fill_value=0)`로 맞춥니다. 결측은 **학습 데이터의 중앙값**을 씁니다. 결과는 `to_csv(..., index=False)`로 저장합니다.

```python
X_test = pd.get_dummies(test.drop(columns=["id"]), columns=["cat"])
X_test = X_test.reindex(columns=X.columns, fill_value=0)
```""",
        "title": "예측 결과 파일 만들기",
        "level": "중",
        "prompt": DATA_DESC + "\n- ① `churn_test.csv`에 같은 전처리를 하고(결측은 학습 `월요금` 중앙값, 컬럼은 `X`와 동일하게) 위에서 학습한 `model`로 이탈 확률을 예측하시오. (빈칸 2개)\n- ② `고객ID`, `이탈확률` 두 컬럼의 `submission.csv`로 저장하시오(인덱스 제외). (빈칸 1개)\n- ③ 제출 파일의 컬럼 목록·행 수·확률이 모두 0~1 범위인지 구하시오.",
        "stub": 'test = pd.read_csv("data/churn_test.csv")\ntest["월요금"] = test["월요금"].fillna(df["월요금"].____())\nX_test = pd.get_dummies(test.drop(columns=["고객ID"]), columns=["계약유형"])\nX_test = X_test.reindex(columns=X.columns, fill_value=____)\nproba = model.predict_proba(X_test)[:, 1]\nsubmission = pd.DataFrame({"고객ID": test["고객ID"], "이탈확률": proba})\nsubmission.to_csv("submission.csv", index=____)\nsaved = pd.read_csv("submission.csv")\nans4_cols = list(saved.columns)\nans4_rows = len(saved)\nans4_prob_ok = bool(saved["이탈확률"].between(0, 1).all())\n',
        "solution": 'test = pd.read_csv("data/churn_test.csv")\ntest["월요금"] = test["월요금"].fillna(df["월요금"].median())\nX_test = pd.get_dummies(test.drop(columns=["고객ID"]), columns=["계약유형"])\nX_test = X_test.reindex(columns=X.columns, fill_value=0)\nproba = model.predict_proba(X_test)[:, 1]\nsubmission = pd.DataFrame({"고객ID": test["고객ID"], "이탈확률": proba})\nsubmission.to_csv("submission.csv", index=False)\nsaved = pd.read_csv("submission.csv")\nans4_cols = list(saved.columns)\nans4_rows = len(saved)\nans4_prob_ok = bool(saved["이탈확률"].between(0, 1).all())\n',
        "check": 'check("③ 제출 파일 컬럼", ans4_cols, {a})\ncheck("③ 제출 파일 행 수", ans4_rows, {b})\ncheck("③ 확률이 모두 0~1", ans4_prob_ok, {c})\n',
        "explain": "테스트 300행 전부에 대한 확률이 한 행씩 있어야 합니다. 학습·테스트의 컬럼을 `reindex`로 맞추는 것이 작업형2에서 가장 자주 하는 실수 방지책입니다.",
        "hints": [
            "결측은 학습 데이터의 대표값으로 채우고(중앙값), 없는 원-핫 컬럼은 0으로 채우며, 인덱스는 파일에 저장하지 않습니다.",
            "빈칸은 차례로 `median`, `0`, `False`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 불균형 데이터와 F1
이탈처럼 한쪽이 적은 데이터에서는 `class_weight="balanced"`로 적은 쪽에 가중치를 줄 수 있습니다. F1은 정밀도와 재현율의 조화평균이고 `f1_score(정답, 예측)`로 구합니다.

```python
from sklearn.metrics import f1_score
f1_score(y_valid, model.predict(X_valid))
```""",
        "title": "불균형을 고려한 F1",
        "level": "상",
        "prompt": DATA_DESC + f"\n- ① 앞에서 만든 `X_train`, `X_valid`, `y_train`, `y_valid`를 그대로 쓰시오.\n- ② `class_weight=\"balanced\"`, `n_estimators=200`, `random_state=42`인 `RandomForestClassifier`를 학습하고 검증 데이터를 예측(`predict`)하시오.\n- ③ 검증 F1이 {F1_MIN} 이상인지 구하시오.  \n  ☞ **【제출 형식】** True/False\n- ④ 예측 결과의 개수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)",
        "stub": '# 사용자 코딩\nans5_f1_ok = None    # ③ 여기에 작성\nans5_pred_rows = None  # ④ 여기에 작성\n',
        "solution": 'from sklearn.metrics import f1_score\n\nmodel2 = RandomForestClassifier(n_estimators=200, random_state=42, class_weight="balanced")\nmodel2.fit(X_train, y_train)\npred = model2.predict(X_valid)\nf1 = f1_score(y_valid, pred)\nans5_f1_ok = bool(f1 >= ' + str(F1_MIN) + ')\nans5_pred_rows = len(pred)\n',
        "check": 'check("③ 검증 F1 통과", ans5_f1_ok, {a})\ncheck("④ 예측 개수", ans5_pred_rows, {b})\n',
        "explain": "`predict`는 0/1 클래스를 바로 돌려주고, F1은 클래스 예측으로 계산합니다(AUC는 확률로 계산). 가중치 덕분에 적은 클래스(이탈)를 더 잘 잡습니다.",
        "hints": [
            "모델을 `class_weight='balanced'`로 만들어 `fit`한 뒤 `predict(X_valid)`로 예측하고 `f1_score(y_valid, 예측)`을 구하세요.",
            "`ans5_f1_ok = bool(f1 >= 임계값)`, `ans5_pred_rows = len(pred)`.",
        ],
    },
]

# <EXP> (tools 스크립트가 정답 코드를 실행해 자동으로 채우는 기대값)
_EXP = [
    {'a': 1200, 'b': 26.7},
    {'a': 6},
    {'a': 240, 'b': True},
    {'a': ['고객ID', '이탈확률'], 'b': 300, 'c': True},
    {'a': True, 'b': 240},
]
# </EXP>
for _p, _e in zip(PROBLEMS, _EXP):
    _p["check"] = _p["check"].format(**{k: repr(v) for k, v in _e.items()})
