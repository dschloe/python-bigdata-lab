"""분류 8: ROC 곡선과 AUC (창작 문제, 가상 자료)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _aidata import ML_NOTE, fraud, mk  # noqa: E402

SLUG = "c08_roc_auc"
TITLE = "8. ROC 곡선과 AUC: 기준과 상관없는 성적표"
INTRO = f"""\
**목표:** 임계값 하나에서 TPR·FPR을 손으로 계산하고, 모든 임계값을 이은 ROC 곡선을 그리며, AUC가 '무작위 1이 무작위 0보다 높은 점수를 받을 확률'임을 직접 확인합니다.
{ML_NOTE}

**예상 시간:** 40분 · 처음 한 번 scikit-learn·scipy·pandas·matplotlib 약 27MB를 받아요"""


def generate(outdir):
    fraud(outdir)


DESC = "제공된 데이터(fraud.csv)는 가상의 카드 거래 3,000건(`금액`·`시각`·`해외`·`최근1시간`, 이상거래 여부 `이상`)이다. 층화 분할(평가용 25%, `random_state=0`)과 표준화 + 로지스틱 회귀 모델 `logit`, 평가용 이상거래 확률 `proba`가 준비되어 있다."
HEAD = (
    'import numpy as np\nimport pandas as pd\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.model_selection import train_test_split\n'
    'from sklearn.pipeline import make_pipeline\nfrom sklearn.preprocessing import StandardScaler\n\n'
    'df = pd.read_csv("data/fraud.csv")\nX = df.drop(columns=["이상"])\ny = df["이상"]\n'
    'X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, stratify=y, random_state=0)\n'
    'logit = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)).fit(X_train, y_train)\n'
    'proba = logit.predict_proba(X_test)[:, 1]\n'
)

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 TPR과 FPR: 한 임계값에서 두 숫자
임계값 하나를 정하면 혼동행렬이 하나 생기고, 거기서 두 비율을 뽑습니다.

- **TPR**(진양성률) = TP / (TP + FN) = 재현율. 실제 1 중 경보가 울린 비율
- **FPR**(위양성률) = FP / (FP + TN). **실제 0 중** 괜히 경보가 울린 비율

두 분모가 모두 '실제' 기준이라는 점이 중요합니다. 그래서 1이 아주 드물어도 두 비율은 각자의 무리 안에서 계산됩니다.""",
        "title": "기준 0.1의 TPR·FPR",
        "level": "하",
        "prompt": DESC
        + "\n- 기준 0.1로 자른 예측 `p`의 TP, FN, FP, TN을 세어 두었다.\n- TPR과 FPR을 직접 계산해 소수 셋째 자리까지 반올림한 값을 `tpr_01`, `fpr_01`에 저장하시오. (빈칸 2개)",
        **mk(HEAD + 'p = (proba >= 0.1).astype(int)\nyt = y_test.to_numpy()\ntp = int(((p == 1) & (yt == 1)).sum())\nfn = int(((p == 0) & (yt == 1)).sum())\nfp = int(((p == 1) & (yt == 0)).sum())\ntn = int(((p == 0) & (yt == 0)).sum())\ntpr_01 = round(tp / («tp + fn»), 3)\nfpr_01 = round(fp / («fp + tn»), 3)\n'),
        "check": """\
check("TPR(0.1)", tpr_01, 0.525)
check("FPR(0.1)", fpr_01, 0.11)""",
        "hints": ["TPR의 분모는 실제 1인 수, FPR의 분모는 **실제 0인 수**입니다.", "빈칸은 `tp + fn`과 `fp + tn`입니다."],
        "explain": "기준 0.1에서 이상거래의 절반쯤(TPR 0.525)을 잡으면서, 정상 거래 중 경보가 울리는 비율(FPR)은 10%대에 머뭅니다. FPR의 분모를 `fp + tp`로 쓰면 '경보 중 헛경보 비율'(1 − 정밀도)이라는 전혀 다른 숫자가 됩니다.",
        "wrong": [HEAD + 'p = (proba >= 0.1).astype(int)\nyt = y_test.to_numpy()\ntp = int(((p == 1) & (yt == 1)).sum())\nfn = int(((p == 0) & (yt == 1)).sum())\nfp = int(((p == 1) & (yt == 0)).sum())\ntn = int(((p == 0) & (yt == 0)).sum())\ntpr_01 = round(tp / (tp + fn), 3)\nfpr_01 = round(fp / (fp + tp), 3)\n'],
    },
    {
        "concept": """\
---
## 🔹 ROC 곡선과 AUC
임계값을 1에서 0까지 내리면서 (FPR, TPR) 점을 모두 찍어 이은 것이 **ROC 곡선**입니다.

```
TPR 1 ┤   ______----‾‾‾   ← 좋은 모델: 왼쪽 위로 불룩
      │  /       .·´
      │ /    .·´          ← 대각선: 동전 던지기
    0 ┼·´──────────────── FPR 1
```
곡선 아래 넓이가 **AUC**입니다. 1이면 완벽, 0.5면 동전 던지기 수준입니다. 임계값 하나를 고르지 않고 **모든 기준을 통틀어** 모델을 비교할 수 있다는 점이 장점입니다.

```python
from sklearn.metrics import roc_curve, roc_auc_score
fpr, tpr, thresholds = roc_curve(y_test, proba)
roc_auc_score(y_test, proba)       # 0/1 예측이 아니라 '확률'을 넣는다
```""",
        "title": "AUC 구하기",
        "level": "중",
        "prompt": "- 평가용 정답과 **확률** `proba`로 ROC 곡선의 `fpr, tpr, thresholds`를 구하시오. (빈칸 1개)\n- AUC를 소수 셋째 자리까지 반올림해 `auc`에 저장하시오. (빈칸 1개)",
        **mk('from sklearn.metrics import roc_auc_score, roc_curve\n\nfpr, tpr, thresholds = «roc_curve»(y_test, proba)\nauc = round(roc_auc_score(y_test, «proba»), 3)\n'),
        "check": """\
check("곡선의 시작·끝", (float(fpr[0]), float(tpr[0]), float(fpr[-1]), float(tpr[-1])), (0.0, 0.0, 1.0, 1.0))
check("AUC", auc, 0.823)""",
        "hints": ["곡선 함수 이름은 그대로 'roc_curve'이고, AUC에는 0/1 예측 대신 확률을 넣습니다.", "빈칸은 `roc_curve`와 `proba`입니다."],
        "explain": "곡선은 (0, 0)에서 시작해 (1, 1)에서 끝나고, AUC는 0.8대입니다. `roc_auc_score(y_test, logit.predict(X_test))`처럼 0/1 예측을 넣으면 곡선이 점 하나짜리로 꺾여 AUC가 훨씬 낮게 나옵니다. 그 숫자는 모델의 실력이 아니라 기준 0.5 하나의 성적입니다.",
        "wrong": ['from sklearn.metrics import roc_auc_score, roc_curve\n\nfpr, tpr, thresholds = roc_curve(y_test, proba)\nauc = round(roc_auc_score(y_test, logit.predict(X_test)), 3)\n'],
    },
    {
        "concept": """\
---
## 🔹 ROC 곡선 그리기
x축이 FPR, y축이 TPR입니다. 비교용으로 (0,0)–(1,1) 대각선(동전 던지기)을 점선으로 함께 그립니다.

```python
fig, ax = plt.subplots()
ax.plot(fpr, tpr, label="logistic")
ax.plot([0, 1], [0, 1], linestyle="--", label="chance")
ax.set_xlabel("FPR"); ax.set_ylabel("TPR"); ax.legend()
```
그린 선의 넓이는 `np.trapezoid(y값, x값)`(사다리꼴 넓이의 합)으로 다시 잴 수 있습니다. 첫 선의 넓이가 AUC와 같으면 x·y를 제대로 넣은 것입니다.""",
        "title": "ROC 곡선 그림",
        "level": "중",
        "prompt": "- `ax3`에 x는 `fpr`, y는 `tpr`인 ROC 곡선을 먼저 그리고, 대각선 `[0, 1]`–`[0, 1]`을 점선으로 그리시오. (빈칸 1개)\n- x축 이름 `\"FPR\"`, y축 이름 `\"TPR\"`을 다시오. (빈칸 1개)",
        **mk('import matplotlib.pyplot as plt\n\nfig3, ax3 = plt.subplots()\nax3.plot(«fpr, tpr», label="logistic")\nax3.plot([0, 1], [0, 1], linestyle="--", label="chance")\nax3.set_xlabel(«"FPR"»)\nax3.set_ylabel("TPR")\nax3.legend()\n'),
        "check": """\
check("선 개수", len(ax3.lines), 2)
check("축 이름", (ax3.get_xlabel(), ax3.get_ylabel()), ('FPR', 'TPR'))
check("첫 선의 넓이 = AUC", round(float(np.trapezoid(ax3.lines[0].get_ydata(), ax3.lines[0].get_xdata())), 3), 0.823)""",
        "hints": ["x값을 먼저, y값을 나중에 넣습니다. ROC의 x축은 FPR입니다.", "빈칸은 `fpr, tpr`과 `\"FPR\"`입니다."],
        "explain": "곡선 아래 넓이를 다시 재 보니 `roc_auc_score`와 같습니다. x와 y를 바꿔 `plot(tpr, fpr)`으로 그리면 곡선이 대각선 아래로 뒤집혀 넓이가 1 − AUC가 됩니다.",
        "wrong": ['import matplotlib.pyplot as plt\n\nfig3, ax3 = plt.subplots()\nax3.plot(tpr, fpr, label="logistic")\nax3.plot([0, 1], [0, 1], linestyle="--", label="chance")\nax3.set_xlabel("FPR")\nax3.set_ylabel("TPR")\nax3.legend()\n'],
    },
    {
        "concept": """\
---
## 🔹 AUC의 뜻: 줄 세우기 시험
AUC에는 넓이 말고 더 직관적인 뜻이 있습니다.

> 이상거래 하나와 정상 거래 하나를 무작위로 골랐을 때, **이상거래 쪽 점수(확률)가 더 높을 확률**

즉 AUC는 '모델이 1들을 0들보다 위에 줄 세우는 능력'입니다. 점수가 같으면 반만 맞힌 것으로 칩니다.

```python
pos = proba[y_test == 1]          # 이상거래들의 점수
neg = proba[y_test == 0]          # 정상들의 점수
wins = (pos[:, None] > neg[None, :]).mean()       # 모든 짝에서 이긴 비율
ties = (pos[:, None] == neg[None, :]).mean()
wins + 0.5 * ties
```""",
        "title": "짝 비교로 AUC 다시 계산",
        "level": "상",
        "prompt": "- 이상거래 점수 `pos`와 정상 점수 `neg`를 나누고 (빈칸 1개)\n- 모든 (이상, 정상) 짝 중 이상 쪽 점수가 더 높은 비율에 같은 경우의 절반을 더해 `pair_auc`(소수 셋째 자리)에 저장하시오. (빈칸 1개)",
        **mk('yt = y_test.to_numpy()\npos = proba[yt == «1»]\nneg = proba[yt == 0]\nwins = (pos[:, None] > neg[None, :]).mean()\nties = (pos[:, None] == neg[None, :]).mean()\npair_auc = round(float(wins + «0.5 * ties»), 3)\n'),
        "check": """\
check("짝 개수", len(pos) * len(neg), 28400)
check("짝 비교 AUC", pair_auc, 0.823)
check("roc_auc_score와 같은가", pair_auc == auc, True)""",
        "hints": ["이상거래는 1이고, 같은 점수는 절반만 이긴 것으로 칩니다.", "빈칸은 `1`과 `0.5 * ties`입니다."],
        "explain": "평가용 이상거래 40건 × 정상 710건 = 28,400개 짝을 모두 비교한 결과가 `roc_auc_score`와 똑같습니다. 그래서 AUC는 임계값과 상관없고, 1이 드물어도 쓸 수 있습니다. 다만 1이 아주 드물면 AUC가 높아도 정밀도는 낮을 수 있으니(기준 0.1에서 재현율 0.525, 정밀도 0.212), 7수업의 정밀도·재현율도 함께 봅니다. 반대로 '확률의 평균 차이' 같은 것은 AUC가 아닙니다.",
        "wrong": ['yt = y_test.to_numpy()\npos = proba[yt == 1]\nneg = proba[yt == 0]\nwins = (pos[:, None] > neg[None, :]).mean()\nties = (pos[:, None] == neg[None, :]).mean()\npair_auc = round(float(pos.mean() - neg.mean() + 0.5), 3)\n'],
    },
    {
        "concept": """\
---
## 🔹 AUC로 모델 비교하기
임계값을 고르기 전에, **어떤 모델이 1을 더 잘 줄 세우는지**를 AUC로 먼저 비교합니다. 모델마다 확률의 크기 감각이 달라 같은 기준 0.5로 비교하면 불공평할 수 있지만, AUC는 순서만 보므로 공정합니다.

```python
rf = RandomForestClassifier(n_estimators=200, min_samples_leaf=5, random_state=0).fit(X_train, y_train)
roc_auc_score(y_test, rf.predict_proba(X_test)[:, 1])
```
`min_samples_leaf=5`는 잎 하나에 최소 5건이 남도록 해 나무가 드문 1을 하나하나 외우지 못하게 합니다.""",
        "title": "로지스틱 vs 랜덤 포레스트",
        "level": "중",
        "prompt": "- 나무 200그루, `min_samples_leaf=5`, `random_state=0`인 랜덤 포레스트 `rf`를 학습하시오.\n- `rf`의 **이상거래 확률**로 AUC를 구해 소수 셋째 자리까지 반올림한 값을 `auc_rf`에 저장하시오. (빈칸 1개)\n- 로지스틱(`auc`)과 비교해 AUC가 더 높은 모델 이름(`\"logit\"` 또는 `\"rf\"`)을 `winner`에 저장하시오. (빈칸 1개)",
        **mk('from sklearn.ensemble import RandomForestClassifier\n\nrf = RandomForestClassifier(n_estimators=200, min_samples_leaf=5, random_state=0).fit(X_train, y_train)\nauc_rf = round(roc_auc_score(y_test, rf.predict_proba(X_test)«[:, 1]»), 3)\nwinner = "rf" if auc_rf «>» auc else "logit"\n'),
        "check": """\
check("랜덤 포레스트 AUC", auc_rf, 0.836)
check("AUC가 높은 모델", winner, 'rf')""",
        "hints": ["이상거래(1)일 확률 칸을 고르고, 숲이 더 높을 때 `\"rf\"`가 되도록 비교합니다.", "빈칸은 `[:, 1]`과 `>`입니다."],
        "explain": "두 모델의 AUC를 비교해 더 잘 줄 세우는 모델을 골랐습니다. `[:, 0]`(정상일 확률)을 넣으면 순서가 뒤집혀 AUC가 0.5 아래로 떨어집니다. AUC가 0.5보다 한참 낮게 나오면 확률 칸을 거꾸로 골랐는지부터 의심하세요.",
        "wrong": ['from sklearn.ensemble import RandomForestClassifier\n\nrf = RandomForestClassifier(n_estimators=200, min_samples_leaf=5, random_state=0).fit(X_train, y_train)\nauc_rf = round(roc_auc_score(y_test, rf.predict_proba(X_test)[:, 0]), 3)\nwinner = "rf" if auc_rf > auc else "logit"\n'],
    },
]
