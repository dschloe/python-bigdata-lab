"""분류 6: 혼동행렬과 정밀도·재현율 (창작 문제, scikit-learn 내장 데이터)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _aidata import ML_NOTE, mk  # noqa: E402

SLUG = "c06_metrics"
TITLE = "6. 혼동행렬: 정확도 말고 무엇을 볼까"
INTRO = f"""\
**목표:** 혼동행렬의 네 칸(TN·FP·FN·TP)을 읽고, 정밀도·재현율·F1을 손으로 계산한 뒤 scikit-learn 함수와 맞춰 보고, 혼동행렬을 그림으로 그립니다.
{ML_NOTE}

**예상 시간:** 35분 · 처음 한 번 scikit-learn·scipy·pandas·matplotlib 약 27MB를 받아요"""

DESC = "scikit-learn의 위스콘신 유방 종양 자료(`load_breast_cancer`)에서 **악성을 1**로 두고, 표준화 + 로지스틱 회귀 파이프라인으로 평가용 143개를 예측한 `pred`가 준비되어 있다."
HEAD = (
    "import numpy as np\nimport pandas as pd\nfrom sklearn.datasets import load_breast_cancer\nfrom sklearn.linear_model import LogisticRegression\n"
    "from sklearn.model_selection import train_test_split\nfrom sklearn.pipeline import make_pipeline\nfrom sklearn.preprocessing import StandardScaler\n\n"
    "data = load_breast_cancer(as_frame=True)\nX = data.data\ny = (data.target == 0).astype(int)\n"
    "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, stratify=y, random_state=42)\n"
    "model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)).fit(X_train, y_train)\npred = model.predict(X_test)\n"
)

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 혼동행렬: 맞힘과 틀림을 네 칸으로
정확도 하나로는 **어떤 쪽으로 틀렸는지**가 안 보입니다. 악성을 양성으로 놓친 것(위험)과 양성을 악성으로 잘못 짚은 것(추가 검사)은 무게가 전혀 다릅니다.

| | 예측 0 | 예측 1 |
|---|---|---|
| **실제 0** | TN (맞게 0) | FP (헛짚음) |
| **실제 1** | FN (놓침) | TP (맞게 1) |

```python
from sklearn.metrics import confusion_matrix
cm = confusion_matrix(y_test, pred)      # 순서: (실제, 예측)
tn, fp, fn, tp = cm.ravel()
```
⚠️ 인자 순서는 **(실제, 예측)**입니다. 바꿔 넣으면 행렬이 뒤집혀 FP와 FN이 서로 바뀝니다.""",
        "title": "혼동행렬 네 칸",
        "level": "하",
        "prompt": DESC
        + "\n- 평가용 실제 답 `y_test`와 예측 `pred`로 혼동행렬 `cm`을 만들고 (빈칸 1개)\n- 네 칸을 `tn, fp, fn, tp`로 풀어 정수로 저장하시오. (빈칸 1개)",
        **mk(HEAD + 'from sklearn.metrics import confusion_matrix\n\ncm = confusion_matrix(«y_test, pred»)\ntn, fp, fn, tp = [int(v) for v in cm.«ravel»()]\n'),
        "check": """\
check("TN, FP, FN, TP", (tn, fp, fn, tp), (89, 1, 4, 49))""",
        "hints": ["인자는 (실제, 예측) 순서이고, 2×2 행렬을 한 줄로 펴는 메서드가 필요합니다.", "빈칸은 `y_test, pred`와 `ravel`입니다."],
        "explain": "143개 중 대부분이 TN·TP이고, 헛짚음(FP)과 놓침(FN)은 몇 개뿐입니다. 인자를 `(pred, y_test)`로 바꾸면 FP와 FN이 서로 뒤바뀌어 '몇 명을 놓쳤나'를 잘못 보고하게 됩니다.",
        "wrong": [HEAD + 'from sklearn.metrics import confusion_matrix\n\ncm = confusion_matrix(pred, y_test)\ntn, fp, fn, tp = [int(v) for v in cm.ravel()]\n'],
    },
    {
        "concept": """\
---
## 🔹 정밀도와 재현율
같은 네 칸을 두 방향에서 읽습니다.

- **정밀도(precision)** = TP / (TP + FP): "악성이라고 말한 것 중 진짜 악성은 몇 %?" → 경보의 **믿음직함**
- **재현율(recall)** = TP / (TP + FN): "진짜 악성 중 찾아낸 것은 몇 %?" → **놓치지 않음**

외우는 요령: 정밀도의 분모는 **예측 1**(혼동행렬의 오른쪽 세로줄), 재현율의 분모는 **실제 1**(아래 가로줄)입니다.

```python
from sklearn.metrics import precision_score, recall_score
precision_score(y_test, pred), recall_score(y_test, pred)
```""",
        "title": "정밀도·재현율 손계산",
        "level": "중",
        "prompt": "- 네 칸으로 정밀도 `prec`과 재현율 `rec`을 직접 계산하시오. (빈칸 2개)\n- 두 값은 소수 셋째 자리까지 반올림한다. scikit-learn 함수 값과 같은지 채점에서 함께 확인한다.",
        **mk('from sklearn.metrics import precision_score, recall_score\n\nprec = round(tp / («tp + fp»), 3)\nrec = round(tp / («tp + fn»), 3)\n'),
        "check": """\
check("정밀도", prec, 0.98)
check("재현율", rec, 0.925)
check("함수 값과 같은가", (prec, rec) == (round(precision_score(y_test, pred), 3), round(recall_score(y_test, pred), 3)), True)""",
        "hints": ["정밀도의 분모는 '1이라고 예측한 수', 재현율의 분모는 '실제 1인 수'입니다.", "빈칸은 `tp + fp`와 `tp + fn`입니다."],
        "explain": "정밀도와 재현율 모두 높지만 같지는 않습니다. 둘의 분모를 바꿔 쓰는 실수가 가장 흔한데, 이 데이터처럼 FP와 FN 개수가 다르면 숫자가 달라져 바로 드러납니다.",
        "wrong": ['from sklearn.metrics import precision_score, recall_score\n\nprec = round(tp / (tp + fn), 3)\nrec = round(tp / (tp + fp), 3)\n'],
    },
    {
        "concept": """\
---
## 🔹 F1: 둘을 하나로
정밀도와 재현율을 한 숫자로 줄일 때는 산술평균이 아니라 **조화평균**을 씁니다.

F1 = 2 × 정밀도 × 재현율 / (정밀도 + 재현율)

조화평균은 **작은 쪽에 끌려갑니다.** 정밀도 1.0, 재현율 0.1인 모델의 산술평균은 0.55로 그럴듯하지만 F1은 약 0.18입니다. 한쪽을 버린 모델이 좋은 점수를 받지 못하게 하는 장치입니다.

```python
from sklearn.metrics import f1_score
f1_score(y_test, pred)
```""",
        "title": "F1 점수",
        "level": "중",
        "prompt": "- 반올림하기 전의 정밀도·재현율 `p`, `r`로 F1을 직접 계산해 소수 셋째 자리까지 반올림한 값을 `f1`에 저장하시오. (빈칸 1개)\n- 정밀도 1.0, 재현율 0.1인 경우의 F1도 같은 방법으로 `f1_lopsided`에 저장하시오.",
        **mk('from sklearn.metrics import f1_score\n\np = tp / (tp + fp)\nr = tp / (tp + fn)\n\n\ndef harmonic(p, r):\n    return «2 * p * r / (p + r)»\n\n\nf1 = round(harmonic(p, r), 3)\nf1_lopsided = round(harmonic(1.0, 0.1), 3)\n'),
        "check": """\
check("F1", f1, 0.951)
check("f1_score와 같은가", f1 == round(f1_score(y_test, pred), 3), True)
check("한쪽으로 치우친 F1", f1_lopsided, 0.182)""",
        "hints": ["2 × 곱 ÷ 합입니다.", "빈칸은 `2 * p * r / (p + r)`입니다."],
        "explain": "직접 계산한 F1이 `f1_score`와 같습니다. 치우친 모델(1.0, 0.1)은 산술평균이면 0.55지만 F1은 0.182로 떨어집니다. 산술평균 `(p + r) / 2`로 계산하면 이 차이를 놓칩니다.",
        "wrong": ['from sklearn.metrics import f1_score\n\np = tp / (tp + fp)\nr = tp / (tp + fn)\n\n\ndef harmonic(p, r):\n    return (p + r) / 2\n\n\nf1 = round(harmonic(p, r), 3)\nf1_lopsided = round(harmonic(1.0, 0.1), 3)\n'],
    },
    {
        "concept": """\
---
## 🔹 `classification_report`: 한 장 요약
클래스별 정밀도·재현율·F1과 개수(support)를 표로 한 번에 보여 줍니다. `output_dict=True`면 사전으로 받아 값을 꺼낼 수 있습니다.

```python
from sklearn.metrics import classification_report
print(classification_report(y_test, pred, target_names=["benign", "malignant"]))
rep = classification_report(y_test, pred, output_dict=True)
rep["1"]["recall"]          # 클래스 1의 재현율 (키는 문자열)
rep["macro avg"]["f1-score"] # 두 클래스 F1의 단순 평균
```
클래스 0의 재현율은 '실제 양성 종양 중 양성이라고 맞힌 비율'로, 특이도(specificity)라고도 부릅니다.""",
        "title": "한 장 요약표",
        "level": "하",
        "prompt": "- `output_dict=True`로 요약표 사전 `rep`를 만드시오. (빈칸 1개)\n- **악성(1)**의 재현율과 macro 평균 F1을 소수 셋째 자리까지 반올림해 `rec_1`, `macro_f1`에 저장하시오. (빈칸 1개)",
        **mk('from sklearn.metrics import classification_report\n\nprint(classification_report(y_test, pred, target_names=["benign", "malignant"]))\nrep = classification_report(y_test, pred, «output_dict=True»)\nrec_1 = round(rep[«"1"»]["recall"], 3)\nmacro_f1 = round(rep["macro avg"]["f1-score"], 3)\n'),
        "check": """\
check("악성 재현율", rec_1, 0.925)
check("macro F1", macro_f1, 0.962)""",
        "hints": ["사전으로 받는 인자와, 클래스 1을 가리키는 **문자열** 키입니다.", "빈칸은 `output_dict=True`와 `\"1\"`입니다."],
        "explain": "`rep[\"1\"][\"recall\"]`은 2번 문제의 재현율과 같습니다. 키가 정수 1이 아니라 문자열 `\"1\"`이라는 점에 주의하세요. `rep[\"0\"]`을 보면 양성 종양을 맞힌 비율(특이도)이 나옵니다.",
        "wrong": ['from sklearn.metrics import classification_report\n\nprint(classification_report(y_test, pred, target_names=["benign", "malignant"]))\nrep = classification_report(y_test, pred, output_dict=True)\nrec_1 = round(rep["0"]["recall"], 3)\nmacro_f1 = round(rep["macro avg"]["f1-score"], 3)\n'],
    },
    {
        "concept": """\
---
## 🔹 혼동행렬 그림
숫자 네 개도 그림으로 보면 한눈에 들어옵니다. `ConfusionMatrixDisplay`는 칸마다 개수를 적고 색을 칠해 줍니다.

```python
import matplotlib.pyplot as plt
from sklearn.metrics import ConfusionMatrixDisplay

fig, ax = plt.subplots()
disp = ConfusionMatrixDisplay.from_predictions(y_test, pred, display_labels=["benign", "malignant"], ax=ax)
[t.get_text() for t in disp.text_.ravel()]   # 칸에 적힌 글자
```
`normalize="true"`를 주면 개수 대신 **실제 줄마다의 비율**을 적습니다(아래 줄 오른쪽 칸이 곧 재현율).""",
        "title": "혼동행렬 그림",
        "level": "중",
        "prompt": "- 실제 `y_test`와 예측 `pred`로 혼동행렬 그림을 `ax5`에 그리고, 칸에는 **개수**를 적으시오. 라벨은 `[\"benign\", \"malignant\"]`. (빈칸 2개)\n- 칸에 적힌 글자 4개를 목록 `cells`에 담으시오.",
        **mk('import matplotlib.pyplot as plt\nfrom sklearn.metrics import ConfusionMatrixDisplay\n\nfig5, ax5 = plt.subplots()\ndisp = ConfusionMatrixDisplay.«from_predictions»(y_test, pred, display_labels=["benign", "malignant"], «ax=ax5»)\ncells = [t.get_text() for t in disp.text_.ravel()]\n'),
        "check": """\
check("칸의 글자", cells, ['89', '1', '4', '49'])
check("x축 이름", ax5.get_xlabel(), 'Predicted label')""",
        "hints": ["예측값에서 바로 그리는 생성 메서드 이름은 `from_` + '예측들'이고, 그릴 축은 `ax=`로 줍니다.", "빈칸은 `from_predictions`와 `ax=ax5`입니다."],
        "explain": "그림의 네 칸 숫자가 1번 문제의 TN·FP·FN·TP와 같습니다. `normalize=\"true\"`를 주면 비율로 바뀌어 칸 글자가 달라집니다. 개수를 물었으니 정규화하지 않습니다.",
        "wrong": ['import matplotlib.pyplot as plt\nfrom sklearn.metrics import ConfusionMatrixDisplay\n\nfig5, ax5 = plt.subplots()\ndisp = ConfusionMatrixDisplay.from_predictions(y_test, pred, display_labels=["benign", "malignant"], normalize="true", ax=ax5)\ncells = [t.get_text() for t in disp.text_.ravel()]\n'],
    },
]
