"""작업형2: 불균형 분류와 평가지표 — 가상 대출 부도 예측 (창작 문제)"""
import numpy as np
import pandas as pd

SLUG = "t2_03_classification_metrics"
TITLE = "작업형2 · 3세트. 불균형 분류와 평가지표"
INTRO = """\
**유형:** 작업형2 (분류 모델링 평가) · **도구:** pandas, scikit-learn
**진행 방식:** 부도(1)가 전체의 약 15%뿐인 **불균형** 자료로 혼동행렬 → 정밀도·재현율·F1 → 임계값 → AUC → 모델 학습까지 단계별로 연습합니다. 각 문제는 **독립적으로 실행**됩니다.
1. `____` 빈칸을 채워 완성합니다. (상 난이도는 직접 작성)
2. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다.

> 모든 데이터는 직접 만든 **가상 자료**이며 실제 시험 문제가 아닙니다. **예상 시간:** 40분"""


def _feats(rng, n):
    income = np.round(rng.normal(45, 12, n).clip(15, 90), 1)
    debt = np.round(rng.beta(2.2, 3.5, n), 3)
    late = rng.poisson(0.9, n)
    z = -3.3 + 6.0 * (debt - 0.4) - 0.06 * (income - 45) + 0.9 * late
    return income, debt, late, z


def generate(outdir):
    rng = np.random.default_rng(1400)
    # (1) 이미 계산된 예측확률이 들어 있는 평가표
    n = 800
    _, _, _, z = _feats(rng, n)
    y = (rng.random(n) < 1 / (1 + np.exp(-z))).astype(int)
    score = 1 / (1 + np.exp(-(z + rng.normal(0, 0.8, n))))
    pd.DataFrame({"고객ID": [f"L{i + 1:04d}" for i in range(n)], "부도": y, "예측확률": np.round(score, 3)}).to_csv(
        outdir / "default_scores.csv", index=False, encoding="utf-8")
    # (2) 모델 학습용 자료
    n = 1000
    income, debt, late, z = _feats(rng, n)
    y = (rng.random(n) < 1 / (1 + np.exp(-z))).astype(int)
    pd.DataFrame({"소득": income, "부채비율": debt, "연체횟수": late, "부도": y}).to_csv(
        outdir / "default_data.csv", index=False, encoding="utf-8")


SCORE_DESC = ("제공된 데이터(default_scores.csv)는 가상의 대출 고객 800명의 실제 부도 여부(`부도`, 1=부도)와 "
              "어떤 모형이 계산해 둔 부도 예측확률(`예측확률`)에 관한 자료이다. 부도는 약 15%인 불균형 자료이다.")
DATA_DESC = ("제공된 데이터(default_data.csv)는 가상의 대출 고객 1,000명의 소득(백만원), 부채비율, 연체횟수와 "
             "부도 여부(`부도`, 1=부도)에 관한 자료이다. 부도는 약 13%인 불균형 자료이다.")

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 혼동행렬 (TP, FP, FN, TN)
예측과 실제를 비교해 네 칸으로 셉니다. 양성(1)이 '찾고 싶은 쪽'입니다.

| | 실제 1 | 실제 0 |
|---|---|---|
| **예측 1** | TP | FP |
| **예측 0** | FN | TN |

```python
pred = (score >= 0.5).astype(int)          # 확률 → 0/1
tp = ((pred == 1) & (y == 1)).sum()        # 예측 1, 실제 1
fp = ((pred == 1) & (y == 0)).sum()        # 예측 1, 실제 0
```""",
        "title": "혼동행렬 직접 세기",
        "level": "하",
        "prompt": SCORE_DESC + "\n- 예측확률이 0.5 이상이면 부도(1)로 예측합니다. (빈칸 1개)\n- ① TP(예측 1, 실제 1)의 개수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)\n- ② FP(예측 1, 실제 0)의 개수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)\n- ③ FN(예측 0, 실제 1)의 개수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)",
        "stub": 'import pandas as pd\n\ndf = pd.read_csv("data/default_scores.csv")\npred = (df["예측확률"] >= ____).astype(int)\nans1_tp = int(((pred == ____) & (df["부도"] == 1)).sum())\nans1_fp = int(((pred == 1) & (df["부도"] == ____)).sum())\nans1_fn = int(((pred == ____) & (df["부도"] == 1)).sum())\n',
        "solution": 'import pandas as pd\n\ndf = pd.read_csv("data/default_scores.csv")\npred = (df["예측확률"] >= 0.5).astype(int)\nans1_tp = int(((pred == 1) & (df["부도"] == 1)).sum())\nans1_fp = int(((pred == 1) & (df["부도"] == 0)).sum())\nans1_fn = int(((pred == 0) & (df["부도"] == 1)).sum())\n',
        "check": 'check("① TP", ans1_tp, {a})\ncheck("② FP", ans1_fp, {b})\ncheck("③ FN", ans1_fn, {c})\n',
        "explain": "TP는 예측도 1, 실제도 1인 칸, FP는 예측 1·실제 0, FN은 예측 0·실제 1입니다. 두 조건을 `&`로 묶고 각각 괄호를 쳐서 True 개수를 `sum()`으로 셉니다.",
        "hints": [
            "첫 빈칸은 문제에 적힌 기준값입니다. TP는 '예측 1, 실제 1', FP는 '예측 1, 실제 0', FN은 '예측 0, 실제 1'입니다.",
            "빈칸은 순서대로 `0.5`, `1`, `0`, `0`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 정확도, 정밀도, 재현율, F1
- 정확도 = (TP+TN) / 전체 → 불균형 자료에서는 **높게 나와도 소용없을 수** 있습니다.
- 정밀도(precision) = TP / (TP+FP): 부도라고 한 것 중 진짜 부도 비율
- 재현율(recall) = TP / (TP+FN): 진짜 부도 중 찾아낸 비율
- F1 = 2 × 정밀도 × 재현율 / (정밀도 + 재현율)

```python
precision = tp / (tp + fp)
recall    = tp / (tp + fn)
```""",
        "title": "정밀도·재현율·F1 직접 계산",
        "level": "중",
        "prompt": SCORE_DESC + "\n- 예측확률이 0.5 이상이면 부도(1)로 예측하고 TP, FP, FN, TN을 구한 뒤 지표를 계산합니다. (빈칸 2개)\n- ① 정확도를 구하시오.  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림\n- ② 정밀도를 구하시오.  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림\n- ③ 재현율을 구하시오.  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림\n- ④ F1 점수를 구하시오.  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림",
        "stub": 'import pandas as pd\n\ndf = pd.read_csv("data/default_scores.csv")\npred = (df["예측확률"] >= 0.5).astype(int)\ny = df["부도"]\ntp = ((pred == 1) & (y == 1)).sum()\nfp = ((pred == 1) & (y == 0)).sum()\nfn = ((pred == 0) & (y == 1)).sum()\ntn = ((pred == 0) & (y == 0)).sum()\nprecision = tp / (tp + ____)\nrecall = tp / (tp + ____)\nans2_acc = round((tp + tn) / len(df), 3)\nans2_precision = round(precision, 3)\nans2_recall = round(recall, 3)\nans2_f1 = round(2 * precision * recall / (precision + recall), 3)\n',
        "solution": 'import pandas as pd\n\ndf = pd.read_csv("data/default_scores.csv")\npred = (df["예측확률"] >= 0.5).astype(int)\ny = df["부도"]\ntp = ((pred == 1) & (y == 1)).sum()\nfp = ((pred == 1) & (y == 0)).sum()\nfn = ((pred == 0) & (y == 1)).sum()\ntn = ((pred == 0) & (y == 0)).sum()\nprecision = tp / (tp + fp)\nrecall = tp / (tp + fn)\nans2_acc = round((tp + tn) / len(df), 3)\nans2_precision = round(precision, 3)\nans2_recall = round(recall, 3)\nans2_f1 = round(2 * precision * recall / (precision + recall), 3)\n',
        "check": 'check("① 정확도", ans2_acc, {a})\ncheck("② 정밀도", ans2_precision, {b})\ncheck("③ 재현율", ans2_recall, {c})\ncheck("④ F1", ans2_f1, {d})\n',
        "explain": "정확도는 높게 나오지만(부도가 적어서 대부분 0으로 맞히기 때문) 재현율은 훨씬 낮습니다. 부도를 놓치지 않는 것이 중요하면 정확도가 아니라 재현율·F1을 봐야 합니다.",
        "hints": [
            "정밀도의 분모는 '1이라고 예측한 전부' = TP + (실제는 0인데 1로 예측한 것). 재현율의 분모는 '실제 1 전부' = TP + (실제 1인데 놓친 것)입니다.",
            "빈칸은 순서대로 `fp`, `fn`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 임계값을 바꾸면?
확률을 0/1로 바꾸는 기준(임계값)을 낮추면 부도를 더 많이 잡아 **재현율은 오르고 정밀도는 내려가는** 경향이 있습니다. sklearn 함수를 쓰면 편합니다.

```python
from sklearn.metrics import precision_score, recall_score
precision_score(y, pred)   # 정밀도
recall_score(y, pred)      # 재현율
```""",
        "title": "임계값 0.2로 낮추기",
        "level": "중",
        "prompt": SCORE_DESC + "\n- 예측확률이 **0.2 이상**이면 부도(1)로 예측합니다.\n- ① 부도로 예측한 고객 수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 정밀도를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림\n- ③ 재현율을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림",
        "stub": 'import pandas as pd\nfrom sklearn.metrics import precision_score, recall_score\n\ndf = pd.read_csv("data/default_scores.csv")\npred = (df["예측확률"] >= 0.2).astype(int)\nans3_flagged = int(pred.____())\nans3_precision = round(____(df["부도"], pred), 3)\nans3_recall = round(____(df["부도"], pred), 3)\n',
        "solution": 'import pandas as pd\nfrom sklearn.metrics import precision_score, recall_score\n\ndf = pd.read_csv("data/default_scores.csv")\npred = (df["예측확률"] >= 0.2).astype(int)\nans3_flagged = int(pred.sum())\nans3_precision = round(precision_score(df["부도"], pred), 3)\nans3_recall = round(recall_score(df["부도"], pred), 3)\n',
        "check": 'check("① 부도 예측 고객 수", ans3_flagged, {a})\ncheck("② 정밀도", ans3_precision, {b})\ncheck("③ 재현율", ans3_recall, {c})\n',
        "explain": "임계값을 0.5에서 0.2로 낮추면 부도로 예측하는 고객이 크게 늘어 재현율은 오르고 정밀도는 내려갑니다. 어느 지표를 중시하는지에 따라 임계값을 정합니다.",
        "hints": [
            "① 0/1 예측을 모두 더하는 메서드는? 정밀도와 재현율 함수는 위에서 import한 두 개입니다. 순서는 문제 순서(정밀도, 재현율)를 따릅니다.",
            "빈칸은 순서대로 `sum`, `precision_score`, `recall_score`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 ROC-AUC
AUC는 임계값에 상관없이 '부도 고객에게 더 높은 확률을 주는가'를 보는 지표입니다. 0.5는 무작위, 1에 가까울수록 좋습니다. **확률(점수)** 을 넣어야 하고, 0/1로 바꾼 값을 넣으면 정보가 줄어듭니다.

```python
from sklearn.metrics import roc_auc_score
roc_auc_score(y, score)            # 확률로 계산
roc_auc_score(y, (score >= 0.5))   # 0/1로 바꾸면 값이 작아짐
```""",
        "title": "AUC와 0/1로 바꾼 AUC",
        "level": "중",
        "prompt": SCORE_DESC + "\n- ① `예측확률`로 계산한 ROC-AUC를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림\n- ② 예측확률을 0.5 기준으로 0/1로 바꾼 값으로 계산한 ROC-AUC를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림",
        "stub": 'import pandas as pd\nfrom sklearn.metrics import roc_auc_score\n\ndf = pd.read_csv("data/default_scores.csv")\nans4_auc = round(roc_auc_score(df["부도"], df["____"]), 3)\nans4_auc_hard = round(roc_auc_score(df["부도"], (df["예측확률"] >= ____).astype(int)), 3)\n',
        "solution": 'import pandas as pd\nfrom sklearn.metrics import roc_auc_score\n\ndf = pd.read_csv("data/default_scores.csv")\nans4_auc = round(roc_auc_score(df["부도"], df["예측확률"]), 3)\nans4_auc_hard = round(roc_auc_score(df["부도"], (df["예측확률"] >= 0.5).astype(int)), 3)\n',
        "check": 'check("① 확률 AUC", ans4_auc, {a})\ncheck("② 0/1 AUC", ans4_auc_hard, {b})\n',
        "explain": "AUC는 점수의 순서만 보므로 확률 그대로 넣어야 합니다. 0/1로 바꾸면 순위 정보가 사라져 AUC가 (재현율 + 특이도) / 2 수준으로 낮아집니다.",
        "hints": [
            "첫 번째는 확률이 들어 있는 열 이름, 두 번째는 문제에서 정한 기준값입니다.",
            "빈칸은 순서대로 `예측확률`, `0.5`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 불균형 자료 학습: 층화 분할과 확률 예측
부도가 적으면 `train_test_split`에서 `stratify=y`로 **부도 비율을 같게** 나눕니다. 분류 확률은 `predict_proba(X)[:, 1]`(1일 확률)입니다.

```python
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)
model = LogisticRegression(max_iter=1000).fit(X_tr, y_tr)
proba = model.predict_proba(X_te)[:, 1]
```
작업형2에서는 예측 결과를 `result.csv`로 저장합니다. 이 문제에서는 열 이름을 `pred`로 합니다.""",
        "title": "로지스틱 회귀 학습과 검증",
        "level": "상",
        "prompt": DATA_DESC + "\n- 입력 변수는 `소득`, `부채비율`, `연체횟수`, 목표 변수는 `부도`입니다.\n- `train_test_split(test_size=0.2, stratify=y, random_state=42)`로 나누고 `LogisticRegression(max_iter=1000)`을 학습하시오.\n- ① 검증 자료(hold-out)에서 부도 확률을 예측해 ROC-AUC를 구하시오.  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림\n- ② 검증 자료에서 확률 0.3 이상을 부도로 예측했을 때 재현율을 구하시오.  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림\n- ③ 검증 자료의 예측 확률을 `pred` 열 하나로 `result.csv`에 저장(`index=False`)하고, 저장한 파일을 다시 읽어 행 수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)",
        "stub": 'import pandas as pd\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import recall_score, roc_auc_score\nfrom sklearn.model_selection import train_test_split\n\ndf = pd.read_csv("data/default_data.csv")\n# 사용자 코딩\nans5_auc = None      # ① 여기에 작성\nans5_recall = None   # ② 여기에 작성\nans5_rows = None     # ③ 여기에 작성\n',
        "solution": 'import pandas as pd\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import recall_score, roc_auc_score\nfrom sklearn.model_selection import train_test_split\n\ndf = pd.read_csv("data/default_data.csv")\nX = df[["소득", "부채비율", "연체횟수"]]\ny = df["부도"]\nX_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)\nmodel = LogisticRegression(max_iter=1000).fit(X_tr, y_tr)\nproba = model.predict_proba(X_te)[:, 1]\nans5_auc = round(roc_auc_score(y_te, proba), 2)\nans5_recall = round(recall_score(y_te, (proba >= 0.3).astype(int)), 2)\npd.DataFrame({"pred": proba}).to_csv("result.csv", index=False)\nans5_rows = len(pd.read_csv("result.csv"))\n',
        "check": 'check("① hold-out AUC", ans5_auc, {a})\ncheck("② 임계값 0.3 재현율", ans5_recall, {b})\ncheck("③ result.csv 행 수", ans5_rows, {c})\n',
        "explain": "`stratify=y`로 학습·검증의 부도 비율을 같게 맞추고, AUC는 `predict_proba`의 1열(부도 확률)로 계산합니다. 임계값을 0.5에서 0.3으로 낮추면 재현율이 올라갑니다. 검증 자료는 전체의 20%이므로 200행입니다.",
        "hints": [
            "`X`는 세 변수 열, `y`는 `부도`. `train_test_split`에 `stratify=y`를 잊지 마세요. 확률은 `model.predict_proba(X_te)[:, 1]`이고, ②는 `(proba >= 0.3).astype(int)`로 0/1을 만든 뒤 `recall_score`에 넣습니다.",
            "`pd.DataFrame({'pred': proba}).to_csv('result.csv', index=False)` 후 `len(pd.read_csv('result.csv'))`가 ③입니다. AUC는 `roc_auc_score(y_te, proba)`.",
        ],
    },
]

# <EXP> (tools 스크립트가 정답 코드를 실행해 자동으로 채우는 기대값)
_EXP = [
    {'a': 36, 'b': 32, 'c': 92},
    {'a': 0.845, 'b': 0.529, 'c': 0.281, 'd': 0.367},
    {'a': 197, 'b': 0.386, 'c': 0.594},
    {'a': 0.782, 'b': 0.617},
    {'a': 0.82, 'b': 0.46, 'c': 200},
]
# </EXP>
for _p, _e in zip(PROBLEMS, _EXP):
    _p["check"] = _p["check"].format(**{k: repr(v) for k, v in _e.items()})
