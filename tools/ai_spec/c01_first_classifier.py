"""분류 1: 첫 분류 모델 (창작 문제, 가상 자료)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _aidata import ML_NOTE, coupon, mk  # noqa: E402

SLUG = "c01_first_classifier"
TITLE = "1. 첫 분류 모델: 이웃에게 물어보기"
INTRO = f"""\
**목표:** 특성(X)과 정답(y)을 나누고, 학습용·평가용 데이터로 쪼갠 뒤, '가장 흔한 답'이라는 기준선과 K-최근접 이웃(KNN) 모델을 비교합니다.
{ML_NOTE}

**예상 시간:** 30분 · 처음 한 번 scikit-learn·scipy·pandas 약 22MB를 받아요(그다음부터는 브라우저에 저장돼 빨라요)"""


def generate(outdir):
    coupon(outdir)


DESC = "제공된 데이터(coupon.csv)는 가상의 카페 앱 회원 600명의 한 달 기록이다. `방문횟수`(회), `최근방문`(마지막 방문 뒤 지난 날수), `평균결제`(천 원), `앱알림`(알림 수신 1/0), 그리고 이번 달 쿠폰을 썼는지 `쿠폰사용`(1/0)이 있다."
HEAD = 'import pandas as pd\n\ndf = pd.read_csv("data/coupon.csv")\n'

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 분류란: 표의 마지막 칸을 맞히는 일
회원 한 명을 표의 한 줄이라고 생각해 봅시다. 방문횟수·최근방문·평균결제 같은 칸은 **이미 아는 정보**이고, `쿠폰사용`은 **맞히고 싶은 답**입니다. 답이 '썼다/안 썼다'처럼 몇 개의 이름표 중 하나이면 **분류(classification)**, 월세처럼 숫자이면 회귀입니다.

| 회원 | 방문횟수 | 최근방문 | 평균결제 | 앱알림 | 쿠폰사용 |
|---|---|---|---|---|---|
| U001 | 4 | 45 | 57 | 0 | **0** |
| U004 | 5 | 19 | 43 | 1 | **1** |

머신러닝 코드는 늘 이 두 덩어리로 시작합니다.
- **X**: 답을 맞히는 데 쓰는 칸들(특성, feature). 이름표처럼 정보가 없는 `회원ID`와 **답 칸은 반드시 뺍니다.** 답이 X에 들어가면 모델이 답을 보고 베끼게 됩니다.
- **y**: 답 칸 하나(타깃, target).

```python
X = df.drop(columns=["ID", "답"])
y = df["답"]
y.mean()      # 0/1 답이면 평균이 곧 1의 비율
```""",
        "title": "X와 y 나누기",
        "level": "하",
        "prompt": DESC
        + "\n- `회원ID`와 `쿠폰사용`을 뺀 나머지 칸을 `X`로, `쿠폰사용`을 `y`로 두시오. (빈칸 2개)\n- 쿠폰을 쓴 회원의 비율을 소수 셋째 자리까지 반올림해 `rate`에 저장하시오. (빈칸 1개)",
        **mk(HEAD + 'X = df.«drop»(columns=["회원ID", "쿠폰사용"])\ny = df["«쿠폰사용»"]\nrate = round(float(y.«mean»()), 3)\n'),
        "check": """\
check("X의 모양", X.shape, (600, 4))
check("X의 칸 이름", list(X.columns), ['방문횟수', '최근방문', '평균결제', '앱알림'])
check("쿠폰 사용 비율", rate, 0.378)""",
        "hints": ["`drop(columns=[...])`은 칸을 빼고, 0/1 칸의 평균은 1의 비율입니다.", "빈칸은 차례로 `drop`, `쿠폰사용`, `mean`입니다."],
        "explain": "X는 600행 4열(방문횟수·최근방문·평균결제·앱알림), y는 600개의 0/1입니다. 0/1의 평균은 1의 비율이라 약 38%가 쿠폰을 썼습니다. 이 38%는 뒤에서 '아무 생각 없이 찍는 모델'의 성적을 가늠하는 데 다시 씁니다.",
        "wrong": [
            # 답 칸을 X에 남김 (정보 누수)
            HEAD + 'X = df.drop(columns=["회원ID"])\ny = df["쿠폰사용"]\nrate = round(float(y.mean()), 3)\n',
        ],
    },
    {
        "concept": """\
---
## 🔹 학습용과 평가용으로 쪼개기: `train_test_split`
시험 문제를 미리 보고 공부한 학생의 점수는 실력이 아닙니다. 모델도 같아서, **학습에 쓴 데이터로 채점하면 점수가 부풀려집니다.** 그래서 데이터를 처음부터 두 덩어리로 나눕니다.

- 학습용(train): 모델이 보고 배우는 부분 (보통 70~80%)
- 평가용(test): 끝까지 숨겨 두었다가 마지막에 한 번 채점하는 부분

```python
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, stratify=y, random_state=42)
```
- `test_size=0.25`: 25%를 평가용으로
- `stratify=y`: 두 덩어리의 **답 비율을 원래와 같게** 맞춥니다. 1이 적은 데이터일수록 꼭 필요합니다.
- `random_state`: 섞는 순서를 고정해 다시 돌려도 같은 결과""",
        "title": "학습용·평가용 나누기",
        "level": "하",
        "prompt": "- `X`, `y`를 평가용 25%로 나누되, 답 비율을 유지하고(`stratify`) `random_state=42`로 고정하시오. (빈칸 2개)\n- 평가용 정답 `y_test`에서 1의 비율을 소수 셋째 자리까지 반올림해 `test_rate`에 저장하시오.",
        **mk('from sklearn.model_selection import «train_test_split»\n\nX_train, X_test, y_train, y_test = train_test_split(\n    X, y, test_size=0.25, «stratify=y», random_state=42)\ntest_rate = round(float(y_test.mean()), 3)\n'),
        "check": """\
check("학습용 크기", X_train.shape, (450, 4))
check("평가용 크기", X_test.shape, (150, 4))
check("평가용 1의 비율", test_rate, 0.38)""",
        "hints": ["함수 이름은 '학습/평가 나누기'를 그대로 영어로 쓴 것이고, 답 비율 유지는 `stratify=` 인자입니다.", "빈칸은 `train_test_split`와 `stratify=y`입니다."],
        "explain": "600행의 25%인 150행이 평가용이 되었습니다. `stratify=y` 덕분에 평가용의 1 비율(0.38)이 전체 비율과 거의 같습니다. 이 인자를 빼면 우연에 따라 평가용에 1이 몰리거나 모자랄 수 있습니다.",
        "wrong": [
            'from sklearn.model_selection import train_test_split\n\nX_train, X_test, y_train, y_test = train_test_split(\n    X, y, test_size=0.25, random_state=42)\ntest_rate = round(float(y_test.mean()), 3)\n',
        ],
    },
    {
        "concept": """\
---
## 🔹 기준선: 아무 생각 없이 찍으면 몇 점?
모델 점수 0.7이 좋은지 나쁜지는 **비교 대상**이 있어야 압니다. 가장 쉬운 비교 대상은 '늘 가장 흔한 답만 말하기'입니다. 쿠폰을 안 쓴 회원(0)이 62%라면, 모두에게 0이라고 말해도 정확도가 0.62입니다.

```python
from sklearn.dummy import DummyClassifier

dummy = DummyClassifier(strategy="most_frequent")
dummy.fit(X_train, y_train)          # 학습용에서 '가장 흔한 답'을 외움
dummy.score(X_test, y_test)          # 평가용으로 채점 (정확도)
```
scikit-learn의 모든 모델은 같은 순서로 씁니다: **만들기 → `fit`(학습용) → `score`·`predict`(평가용).**""",
        "title": "기준선 모델",
        "level": "하",
        "prompt": "- 늘 가장 흔한 답을 말하는 `DummyClassifier`를 만들어 학습용으로 학습하시오. (빈칸 2개)\n- **평가용**으로 채점한 정확도를 소수 셋째 자리까지 반올림해 `base_acc`에 저장하시오. (빈칸 1개)",
        **mk('from sklearn.dummy import DummyClassifier\n\ndummy = DummyClassifier(strategy="«most_frequent»")\ndummy.«fit»(X_train, y_train)\nbase_acc = round(dummy.score(«X_test, y_test»), 3)\n'),
        "check": """\
check("기준선 정확도", base_acc, 0.62)""",
        "hints": ["전략 이름은 '가장 흔한'이라는 뜻의 영어이고, 채점은 평가용 X와 y를 넣습니다.", "빈칸은 `most_frequent`, `fit`, `X_test, y_test`입니다."],
        "explain": "평가용 150명 중 0이 약 62%라서, 늘 0이라고 말하는 모델도 0.62를 받습니다. 앞으로 만드는 모델은 **최소한 이 점수를 넘어야** 의미가 있습니다. 학습용으로 채점하면 숫자가 조금 다르게 나오는데, 우리가 알고 싶은 건 처음 보는 회원에 대한 성적이라 평가용으로 잽니다.",
        "wrong": [
            'from sklearn.dummy import DummyClassifier\n\ndummy = DummyClassifier(strategy="most_frequent")\ndummy.fit(X_train, y_train)\nbase_acc = round(dummy.score(X_train, y_train), 3)\n',
        ],
    },
    {
        "concept": """\
---
## 🔹 K-최근접 이웃(KNN): 비슷한 사람 다섯 명에게 묻기
새 회원이 왔을 때, 표에서 **그 사람과 가장 비슷한(거리가 가까운) 회원 k명**을 찾아 그들 중 다수가 쿠폰을 썼으면 '쓴다'고 예측합니다.

```
   평균결제 ↑        ● 쓴 회원   ○ 안 쓴 회원
           ●  ●         새 회원 ★ 주변 5명: ● ● ● ○ ○
        ●  ★  ○        → 다수결로 '쓴다(1)'
           ○  ●
                    → 방문횟수
```
'학습'은 사실상 표를 외워 두는 것뿐이고, 계산은 예측할 때 합니다. 거리를 쓰므로 단위가 큰 칸이 거리를 좌우하는 문제가 있는데, 이것은 3수업(스케일링)에서 고칩니다.

```python
from sklearn.neighbors import KNeighborsClassifier
knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(X_train, y_train)
knn.score(X_test, y_test)
```""",
        "title": "KNN 학습과 평가",
        "level": "중",
        "prompt": "- 이웃 5명으로 다수결하는 `KNeighborsClassifier`를 만들어 학습용으로 학습하시오. (빈칸 2개)\n- 평가용 정확도를 소수 셋째 자리까지 반올림해 `knn_acc`에 저장하시오.\n- `knn_acc`가 기준선 `base_acc`보다 높은지 `beats_base`(True/False)에 저장하시오. (빈칸 1개)",
        **mk('from sklearn.neighbors import KNeighborsClassifier\n\nknn = KNeighborsClassifier(«n_neighbors=5»)\nknn.«fit»(X_train, y_train)\nknn_acc = round(knn.score(X_test, y_test), 3)\nbeats_base = knn_acc «>» base_acc\n'),
        "check": """\
check("KNN 평가용 정확도", knn_acc, 0.667)
check("기준선보다 나은가", beats_base, True)""",
        "hints": ["이웃 수 인자는 `n_neighbors`이고, 학습은 늘 `fit`입니다.", "빈칸은 `n_neighbors=5`, `fit`, `>`입니다."],
        "explain": "KNN은 평가용에서 기준선보다 높은 정확도를 냈습니다. 같은 모델을 학습용으로 채점하면 더 높게 나오는데(자기 자신이 이웃 중 하나라서), 그 숫자는 실력이 아니라 '외운 정도'입니다.",
        "wrong": [
            'from sklearn.neighbors import KNeighborsClassifier\n\nknn = KNeighborsClassifier(n_neighbors=5)\nknn.fit(X_train, y_train)\nknn_acc = round(knn.score(X_train, y_train), 3)\nbeats_base = knn_acc > base_acc\n',
        ],
    },
    {
        "concept": """\
---
## 🔹 새 회원 예측: `predict`
학습한 모델에 **학습 때와 같은 칸, 같은 순서**의 표를 넣으면 답을 돌려줍니다.

```python
new = pd.DataFrame({"방문횟수": [9], "최근방문": [2], "평균결제": [55], "앱알림": [1]})
knn.predict(new)          # array([1])
```
칸 순서가 다르거나 칸이 빠지면 scikit-learn이 오류를 냅니다. 표를 만들 때 `columns=X.columns`처럼 학습 때의 칸 목록을 그대로 쓰면 안전합니다.""",
        "title": "새 회원 예측",
        "level": "중",
        "prompt": "아래 두 회원이 쿠폰을 쓸지 `knn`으로 예측해 `[0 또는 1, 0 또는 1]` 목록으로 `pred_new`에 저장하시오. (빈칸 2개)\n\n| | 방문횟수 | 최근방문 | 평균결제 | 앱알림 |\n|---|---|---|---|---|\n| 가 | 10 | 2 | 60 | 1 |\n| 나 | 1 | 50 | 20 | 0 |",
        **mk('new = pd.DataFrame([[10, 2, 60, 1], [1, 50, 20, 0]], columns=«X.columns»)\npred_new = knn.«predict»(new).tolist()\n'),
        "check": """\
check("두 회원 예측", pred_new, [1, 0])""",
        "hints": ["칸 이름은 학습에 쓴 `X`의 칸 목록을 그대로 쓰고, 답을 받는 메서드는 '예측하다'입니다.", "빈칸은 `X.columns`와 `predict`입니다."],
        "explain": "자주 오고 최근에 왔고 알림을 받는 '가'는 1, 거의 안 오는 '나'는 0으로 예측됩니다. 표의 칸 순서를 학습 때와 다르게 넣으면 scikit-learn이 칸 이름이 맞지 않는다는 오류를 냅니다.",
        "wrong": [
            # 칸 순서를 바꿔 넣음
            'new = pd.DataFrame([[10, 2, 60, 1], [1, 50, 20, 0]], columns=["최근방문", "방문횟수", "평균결제", "앱알림"])\npred_new = knn.predict(new).tolist()\n',
        ],
    },
]
