"""분류 7: 불균형 데이터 (창작 문제, 가상 자료)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _aidata import ML_NOTE, fraud, mk  # noqa: E402

SLUG = "c07_imbalance"
TITLE = "7. 불균형 데이터: 95점짜리 엉터리 모델"
INTRO = f"""\
**목표:** 1이 아주 드문 데이터에서 정확도가 왜 속이는지 확인하고, 층화 분할·`class_weight`·임계값 조정·균형 정확도로 드문 쪽을 제대로 찾는 법을 익힙니다.
{ML_NOTE}

**예상 시간:** 40분 · 처음 한 번 scikit-learn·scipy·pandas 약 22MB를 받아요"""


def generate(outdir):
    fraud(outdir)


DESC = "제공된 데이터(fraud.csv)는 가상의 카드 거래 3,000건이다. `금액`(원), `시각`(0~23시), `해외`(1/0), `최근1시간`(직전 1시간 거래 수)과 이상거래 여부 `이상`(1/0)이 있다."
HEAD = 'import numpy as np\nimport pandas as pd\n\ndf = pd.read_csv("data/fraud.csv")\nX = df.drop(columns=["이상"])\ny = df["이상"]\n'

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 정확도의 함정
이상거래가 100건 중 3건이라면, **모두 정상이라고 말하는 모델**도 정확도가 97%입니다. 그런데 이 모델은 이상거래를 하나도 잡지 못합니다(재현율 0).

```
실제: ○○○○○○○○○○ … ○○● ●●    (● 이상거래 3%)
예측: ○○○○○○○○○○ … ○○○ ○○    → 정확도 0.97, 재현율 0
```
드문 쪽을 찾는 문제(이상거래, 불량품, 희귀 질환)에서는 **정확도만 보면 안 됩니다.** 늘 기준선(가장 흔한 답)의 정확도와 재현율을 함께 확인하세요.""",
        "title": "다 정상이라고 하면",
        "level": "하",
        "prompt": DESC
        + "\n- 이상거래(1)의 비율을 소수 셋째 자리까지 반올림해 `rate`에 저장하시오. (빈칸 1개)\n- 전체 데이터에서 '모두 0'이라고 예측했을 때의 정확도 `dummy_acc`(소수 셋째 자리)와 재현율 `dummy_rec`을 구하시오. (빈칸 1개)",
        **mk(HEAD + 'from sklearn.metrics import accuracy_score, recall_score\n\nrate = round(float(y.«mean»()), 3)\nall_zero = np.zeros(len(y), dtype=int)\ndummy_acc = round(accuracy_score(y, all_zero), 3)\ndummy_rec = float(«recall_score»(y, all_zero))\n'),
        "check": """\
check("이상거래 비율", rate, 0.053)
check("모두 0의 정확도", dummy_acc, 0.947)
check("모두 0의 재현율", dummy_rec, 0.0)""",
        "hints": ["0/1 칸의 평균은 1의 비율이고, '실제 1 중 찾은 비율'을 재는 함수가 필요합니다.", "빈칸은 `mean`과 `recall_score`입니다."],
        "explain": "이상거래는 5.3%뿐이라 '모두 정상'이라고만 해도 정확도 0.947을 받습니다. 그러나 재현율은 0, 즉 이상거래를 하나도 못 찾습니다. 이 데이터에서는 정확도 0.95가 '아무것도 안 했다'는 뜻일 수 있습니다.",
        "wrong": [HEAD + 'from sklearn.metrics import accuracy_score, recall_score\n\nrate = round(float(y.value_counts(normalize=True)[0]), 3)\nall_zero = np.zeros(len(y), dtype=int)\ndummy_acc = round(accuracy_score(y, all_zero), 3)\ndummy_rec = float(recall_score(y, all_zero))\n'],
    },
    {
        "concept": """\
---
## 🔹 층화 분할은 선택이 아니라 필수
1이 160건뿐인 데이터를 그냥 섞어 나누면, 평가용에 1이 30건이 들어갈 수도 50건이 들어갈 수도 있습니다. 그러면 같은 모델도 나눌 때마다 성적이 들쭉날쭉합니다.

`stratify=y`는 학습용·평가용의 1 비율을 원래와 똑같이 맞춥니다.

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, stratify=y, random_state=0)
int(y_test.sum())     # 평가용의 1 개수
```""",
        "title": "층화 분할",
        "level": "하",
        "prompt": "- 평가용 25%, `random_state=0`으로 나누되 1의 비율을 유지하시오. (빈칸 1개)\n- 평가용의 이상거래 수를 `n_pos_test`에 정수로 저장하시오.",
        **mk('from sklearn.model_selection import train_test_split\n\nX_train, X_test, y_train, y_test = train_test_split(\n    X, y, test_size=0.25, «stratify=y», random_state=0)\nn_pos_test = int(y_test.sum())\n'),
        "check": """\
check("평가용 이상거래 수", n_pos_test, 40)
check("학습용 이상거래 수", int(y_train.sum()), 120)""",
        "hints": ["답 비율을 유지하는 `train_test_split`의 인자입니다.", "빈칸은 `stratify=y`입니다."],
        "explain": "160건이 학습용 120건, 평가용 40건으로 원래 비율대로 나뉘었습니다. `stratify`를 빼면 같은 `random_state`에서도 개수가 달라지고, 1이 몇 건 안 되는 평가용에서는 한두 건 차이가 재현율을 크게 흔듭니다.",
        "wrong": ['from sklearn.model_selection import train_test_split\n\nX_train, X_test, y_train, y_test = train_test_split(\n    X, y, test_size=0.25, random_state=0)\nn_pos_test = int(y_test.sum())\n'],
    },
    {
        "concept": """\
---
## 🔹 `class_weight="balanced"`: 드문 쪽을 무겁게
모델은 틀린 개수를 줄이려 하므로, 드문 1을 몇 개 틀려도 별로 아파하지 않습니다. `class_weight="balanced"`는 **드문 클래스의 실수를 더 무겁게** 쳐서(대략 개수의 반비례만큼) 1을 놓치지 않게 만듭니다.

```python
model = make_pipeline(StandardScaler(),
                      LogisticRegression(class_weight="balanced", max_iter=1000))
```
대가도 있습니다. 1이라고 말하는 일이 늘어 **정확도와 정밀도는 내려가고 재현율은 올라갑니다.** 어느 쪽이 나은지는 정확도가 아니라 '무엇을 놓치면 안 되는가'로 정합니다.""",
        "title": "가중치로 균형 잡기",
        "level": "중",
        "prompt": "- 표준화 + 로지스틱 회귀(`max_iter=1000`) 파이프라인을 가중치 없이(`plain`), `class_weight=\"balanced\"`로(`bal`) 각각 학습하시오. (빈칸 1개)\n- 두 모델의 평가용 정확도와 재현율을 사전 `scores`에 소수 셋째 자리까지 담았다.\n- 이상거래를 놓치지 않는 것이 목표일 때 더 나은 모델 이름(`\"plain\"` 또는 `\"bal\"`)을 **재현율 기준**으로 골라 `better`에 저장하시오. (빈칸 1개)",
        **mk('from sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import accuracy_score, recall_score\nfrom sklearn.pipeline import make_pipeline\nfrom sklearn.preprocessing import StandardScaler\n\nplain = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)).fit(X_train, y_train)\nbal = make_pipeline(StandardScaler(), LogisticRegression(«class_weight="balanced"», max_iter=1000)).fit(X_train, y_train)\nscores = {}\nfor name, m in [("plain", plain), ("bal", bal)]:\n    p = m.predict(X_test)\n    scores[name] = {"acc": round(accuracy_score(y_test, p), 3), "rec": round(recall_score(y_test, p), 3)}\nbetter = max(scores, key=lambda k: scores[k][«"rec"»])\n'),
        "check": """\
check("가중치 없음", scores["plain"], {'acc': 0.948, 'rec': 0.125})
check("balanced", scores["bal"], {'acc': 0.78, 'rec': 0.65})
check("놓치지 않는 모델", better, 'bal')""",
        "hints": ["드문 클래스를 무겁게 치는 인자와, 비교 기준이 될 지표 키입니다.", "빈칸은 `class_weight=\"balanced\"`와 `\"rec\"`입니다."],
        "explain": "가중치 없는 모델은 정확도가 기준선(0.947)과 거의 같지만 재현율은 0.125, 이상거래 여덟 건 중 한 건만 잡습니다. `balanced` 모델은 정확도가 0.78로 떨어지는 대신 열 건 중 예닐곱 건(0.65)을 잡아냅니다. **정확도로 고르면** 놓치는 모델이 뽑히는 것이 이 수업의 핵심 함정입니다.",
        "wrong": ['from sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import accuracy_score, recall_score\nfrom sklearn.pipeline import make_pipeline\nfrom sklearn.preprocessing import StandardScaler\n\nplain = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)).fit(X_train, y_train)\nbal = make_pipeline(StandardScaler(), LogisticRegression(class_weight="balanced", max_iter=1000)).fit(X_train, y_train)\nscores = {}\nfor name, m in [("plain", plain), ("bal", bal)]:\n    p = m.predict(X_test)\n    scores[name] = {"acc": round(accuracy_score(y_test, p), 3), "rec": round(recall_score(y_test, p), 3)}\nbetter = max(scores, key=lambda k: scores[k]["acc"])\n'],
    },
    {
        "concept": """\
---
## 🔹 임계값으로 조절하기
가중치를 주지 않아도, **확률의 임계값(기준)을 낮추면** 1이라고 말하는 일이 늘어 재현율이 오릅니다. 이상거래 확률이 0.5는 안 돼도 0.1만 넘으면 '확인 문자'를 보내는 식입니다.

```python
proba = plain.predict_proba(X_test)[:, 1]
for t in [0.5, 0.3, 0.1]:
    p = (proba >= t).astype(int)
    recall_score(y_test, p), precision_score(y_test, p)
```
기준을 낮출수록 재현율은 오르고 정밀도는 대체로 내려갑니다. 두 값의 줄다리기를 표로 보면 업무에 맞는 기준을 고를 수 있습니다.""",
        "title": "임계값별 재현율·정밀도",
        "level": "중",
        "prompt": "- 가중치 없는 모델 `plain`의 이상거래 확률 `proba`를 구하시오. (빈칸 1개)\n- 기준 0.5, 0.3, 0.1마다 재현율과 정밀도를 소수 셋째 자리까지 반올림해 `recalls`, `precisions` 목록에 담으시오. (빈칸 1개)",
        **mk('from sklearn.metrics import precision_score\n\nproba = plain.predict_proba(X_test)«[:, 1]»\nrecalls, precisions = [], []\nfor t in [0.5, 0.3, 0.1]:\n    p = («proba >= t»).astype(int)\n    recalls.append(round(recall_score(y_test, p), 3))\n    precisions.append(round(precision_score(y_test, p, zero_division=0), 3))\n'),
        "check": """\
check("재현율", recalls, [0.125, 0.225, 0.525])
check("정밀도", precisions, [0.556, 0.409, 0.212])""",
        "hints": ["1일 확률은 두 번째 칸이고, 기준과 비교한 True/False를 정수로 바꿉니다.", "빈칸은 `[:, 1]`과 `proba >= t`입니다."],
        "explain": "기준을 0.5 → 0.1로 낮추자 재현율이 크게 오르고 정밀도는 내려갔습니다. 모델을 바꾸지 않고도 '얼마나 예민하게 경보를 울릴지'를 조절할 수 있습니다. 기준마다 `plain.predict`를 쓰면 늘 0.5 기준이라 세 값이 모두 같게 나옵니다.",
        "wrong": ['from sklearn.metrics import precision_score\n\nproba = plain.predict_proba(X_test)[:, 1]\nrecalls, precisions = [], []\nfor t in [0.5, 0.3, 0.1]:\n    p = plain.predict(X_test)\n    recalls.append(round(recall_score(y_test, p), 3))\n    precisions.append(round(precision_score(y_test, p, zero_division=0), 3))\n'],
    },
    {
        "concept": """\
---
## 🔹 균형 정확도: 클래스마다 따로 채점해 평균
불균형 데이터에서 정확도 대신 한 숫자를 쓰고 싶다면 **균형 정확도(balanced accuracy)**가 있습니다. 클래스별 재현율(0을 0으로 맞힌 비율, 1을 1로 맞힌 비율)을 **같은 무게로 평균**합니다.

```
모두 0 모델:  0의 재현율 1.0, 1의 재현율 0.0 → 균형 정확도 0.5
```
'모두 0'은 정확도 0.95였지만 균형 정확도로는 동전 던지기(0.5)와 같습니다.

```python
from sklearn.metrics import balanced_accuracy_score
balanced_accuracy_score(y_test, pred)
```""",
        "title": "균형 정확도",
        "level": "중",
        "prompt": "- 평가용에서 '모두 0' 예측, `plain`, `bal` 세 모델의 **균형 정확도**를 소수 셋째 자리까지 반올림해 사전 `bacc`에 담으시오. (빈칸 1개)",
        **mk('from sklearn.metrics import balanced_accuracy_score\n\nzeros = np.zeros(len(y_test), dtype=int)\nbacc = {\n    "zeros": round(«balanced_accuracy_score»(y_test, zeros), 3),\n    "plain": round(balanced_accuracy_score(y_test, plain.predict(X_test)), 3),\n    "bal": round(balanced_accuracy_score(y_test, bal.predict(X_test)), 3),\n}\n'),
        "check": """\
check("균형 정확도", bacc, {'zeros': 0.5, 'plain': 0.56, 'bal': 0.719})""",
        "hints": ["함수 이름은 '균형 잡힌 정확도 점수'입니다.", "빈칸은 `balanced_accuracy_score`입니다."],
        "explain": "'모두 0'은 균형 정확도 0.5로 내려앉고, 가중치를 준 `bal`이 가장 높습니다. 같은 세 모델을 보통 정확도로 재면 `bal`이 꼴찌(0.78)이고, '모두 0'(0.947)이 `plain`(0.948)과 거의 같습니다. 불균형 문제에서는 어떤 지표로 재느냐가 결론을 바꿉니다.",
        "wrong": ['from sklearn.metrics import accuracy_score\n\nzeros = np.zeros(len(y_test), dtype=int)\nbacc = {\n    "zeros": round(accuracy_score(y_test, zeros), 3),\n    "plain": round(accuracy_score(y_test, plain.predict(X_test)), 3),\n    "bal": round(accuracy_score(y_test, bal.predict(X_test)), 3),\n}\n'],
    },
]
