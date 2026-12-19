"""분류 3: 스케일링과 파이프라인 (창작 문제, 가상 자료)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _aidata import ML_NOTE, coupon, mk  # noqa: E402

SLUG = "c03_scaling_pipeline"
TITLE = "3. 스케일링과 파이프라인: 단위 맞추기"
INTRO = f"""\
**목표:** 거리 기반 모델이 단위에 휘둘리는 이유를 보고, `StandardScaler`를 **학습용으로만** 맞추는 법, `Pipeline`으로 전처리와 모델을 한 덩어리로 묶어 교차검증하는 법을 익힙니다.
{ML_NOTE}

**예상 시간:** 35분 · 처음 한 번 scikit-learn·scipy·pandas 약 22MB를 받아요"""


def generate(outdir):
    coupon(outdir)


DESC = "제공된 데이터(coupon.csv)는 가상의 카페 앱 회원 600명의 `방문횟수`·`최근방문`(일)·`평균결제`(천 원)·`앱알림`(1/0)과 쿠폰 사용 여부 `쿠폰사용`(1/0)이다."
SPLIT = (
    'import numpy as np\nimport pandas as pd\nfrom sklearn.model_selection import train_test_split\n\n'
    'df = pd.read_csv("data/coupon.csv")\nX = df.drop(columns=["회원ID", "쿠폰사용"])\ny = df["쿠폰사용"]\n'
    'X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, stratify=y, random_state=42)\n'
)

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 단위가 큰 칸이 거리를 독차지한다
두 회원의 거리를 잴 때 `평균결제`(10~143천 원)와 `최근방문`(0~60일)은 넓게 퍼져 있고(표준편차 약 18), `방문횟수`(표준편차 약 2.3)와 `앱알림`(0 아니면 1, 표준편차 0.5)은 좁습니다. 그러면 거리는 거의 `평균결제`와 `최근방문` 두 칸의 차이로 정해지고, 알림 여부와 방문횟수는 무시됩니다.

**표준화(standardization)**는 칸마다 '평균을 빼고 표준편차로 나눠' 모든 칸을 같은 눈금(평균 0, 표준편차 1)으로 맞춥니다.

```python
from sklearn.preprocessing import StandardScaler
scaler = StandardScaler()
scaler.fit(X_train)                 # 학습용의 평균·표준편차만 기억
X_train_s = scaler.transform(X_train)
scaler.mean_                        # 칸별로 기억한 평균
```
⚠️ **평가용은 절대 `fit`에 넣지 않습니다.** 평가용의 평균을 미리 보면, 숨겨 둔 시험지를 살짝 훔쳐본 셈(정보 누수)이 됩니다.""",
        "title": "학습용으로만 맞추기",
        "level": "하",
        "prompt": DESC
        + "\n- 데이터 읽기와 나누기는 되어 있다.\n- `StandardScaler`를 **학습용 `X_train`으로만** 맞추고(빈칸 1개), 학습용을 변환해 `X_train_s`에 저장하시오. (빈칸 1개)",
        **mk(SPLIT + 'from sklearn.preprocessing import StandardScaler\n\nscaler = StandardScaler()\nscaler.fit(«X_train»)\nX_train_s = scaler.«transform»(X_train)\n'),
        "check": """\
check("기억한 평균결제 평균", round(float(scaler.mean_[2]), 2), 40.94)
check("변환 뒤 학습용 평균(반올림)", [round(float(v), 6) + 0.0 for v in X_train_s.mean(axis=0)], [0.0, 0.0, 0.0, 0.0])""",
        "hints": ["`fit`에는 학습용만 넣습니다. 변환은 '바꾸다'라는 뜻의 메서드입니다.", "빈칸은 `X_train`과 `transform`입니다."],
        "explain": "스케일러는 학습용 450명의 평균·표준편차만 기억했고, 변환된 학습용은 칸마다 평균이 0이 됩니다. 전체 `X`로 `fit`하면 결과가 비슷해 보여도 평가용 정보가 섞여 들어갑니다. 채점은 `scaler.mean_`이 학습용 평균과 같은지로 이것을 확인합니다.",
        "wrong": [SPLIT + 'from sklearn.preprocessing import StandardScaler\n\nscaler = StandardScaler()\nscaler.fit(X)\nX_train_s = scaler.transform(X_train)\n'],
    },
    {
        "concept": """\
---
## 🔹 평가용은 `transform`만
평가용은 학습용에서 기억한 평균·표준편차로 **변환만** 합니다. 그래서 변환된 평가용의 평균은 정확히 0이 아닙니다. 그게 정상입니다.

| | 하는 일 | 학습용 | 평가용 |
|---|---|---|---|
| `fit` | 평균·표준편차 기억 | ✅ | ❌ |
| `transform` | 기억한 값으로 바꾸기 | ✅ | ✅ |
| `fit_transform` | 둘을 한 번에 | ✅ | ❌ |

평가용에 `fit_transform`을 쓰면 평가용 자신의 평균으로 다시 맞춰 버려, 학습용과 **다른 눈금**이 됩니다.""",
        "title": "평가용 변환",
        "level": "하",
        "prompt": "- 평가용 `X_test`를 **학습용에서 맞춘** `scaler`로 변환해 `X_test_s`에 저장하시오. (빈칸 1개)\n- 변환된 평가용 `평균결제` 칸(세 번째 칸)의 평균을 소수 셋째 자리까지 반올림해 `test_mean`에 저장하시오.",
        **mk('X_test_s = scaler.«transform»(X_test)\ntest_mean = round(float(X_test_s[:, 2].mean()), 3)\n'),
        "check": """\
check("평가용 평균결제의 평균", test_mean, -0.076)""",
        "hints": ["평가용에는 새로 맞추지 않고 바꾸기만 합니다.", "빈칸은 `transform`입니다."],
        "explain": "평가용의 평균이 0이 아닌 작은 값으로 나왔습니다. 학습용 눈금으로 재었기 때문입니다. `fit_transform`을 쓰면 정확히 0이 나오는데, 그것이 바로 평가용을 따로 맞췄다는 신호입니다.",
        "wrong": ['X_test_s = scaler.fit_transform(X_test)\ntest_mean = round(float(X_test_s[:, 2].mean()), 3)\n'],
    },
    {
        "concept": """\
---
## 🔹 스케일링 전과 후의 KNN
같은 KNN(이웃 5명)을 원래 단위와 표준화한 단위에서 각각 학습해 평가용 정확도를 비교해 봅니다. 표준화한 모델은 **학습용·평가용 모두 표준화된 것**을 넣어야 합니다. 한쪽만 바꾸면 눈금이 어긋납니다.

```python
knn_s = KNeighborsClassifier(n_neighbors=5).fit(X_train_s, y_train)
knn_s.score(X_test_s, y_test)
```
`fit`은 모델 자신을 돌려주므로 만들기와 학습을 한 줄로 이어 쓸 수 있습니다.""",
        "title": "스케일링이 바꾼 성적",
        "level": "중",
        "prompt": "- 원래 단위로 학습한 KNN의 평가용 정확도를 `acc_raw`에, 표준화한 데이터로 학습한 KNN의 평가용 정확도를 `acc_scaled`에 소수 셋째 자리까지 반올림해 저장하시오. 이웃은 둘 다 5명. (빈칸 2개)",
        **mk('from sklearn.neighbors import KNeighborsClassifier\n\nknn_raw = KNeighborsClassifier(n_neighbors=5).fit(X_train, y_train)\nacc_raw = round(knn_raw.score(X_test, y_test), 3)\nknn_s = KNeighborsClassifier(n_neighbors=5).fit(«X_train_s», y_train)\nacc_scaled = round(knn_s.score(«X_test_s», y_test), 3)\n'),
        "check": """\
check("원래 단위 정확도", acc_raw, 0.667)
check("표준화 뒤 정확도", acc_scaled, 0.713)""",
        "hints": ["표준화한 모델은 학습과 채점 모두 `_s`가 붙은 배열을 씁니다.", "빈칸은 `X_train_s`와 `X_test_s`입니다."],
        "explain": "표준화만 했는데 정확도가 눈에 띄게 올랐습니다. 이제 `앱알림`이나 `방문횟수`도 거리 계산에 제 몫을 합니다. 표준화한 데이터로 학습하고 원래 단위의 평가용으로 채점하면 눈금이 맞지 않아 엉뚱한 점수가 나옵니다.",
        "wrong": ['from sklearn.neighbors import KNeighborsClassifier\n\nknn_raw = KNeighborsClassifier(n_neighbors=5).fit(X_train, y_train)\nacc_raw = round(knn_raw.score(X_test, y_test), 3)\nknn_s = KNeighborsClassifier(n_neighbors=5).fit(X_train_s, y_train)\nacc_scaled = round(knn_s.score(X_test, y_test), 3)\n'],
    },
    {
        "concept": """\
---
## 🔹 파이프라인: 전처리와 모델을 한 상자에
`fit`·`transform`을 따로 부르다 보면 언젠가 평가용에 `fit`을 하는 실수를 합니다. **파이프라인**은 단계들을 한 상자에 넣고, 상자 전체에 `fit`·`score`를 부르게 해 줍니다.

```python
from sklearn.pipeline import make_pipeline
pipe = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=5))
pipe.fit(X_train, y_train)     # 안에서: scaler.fit_transform → knn.fit
pipe.score(X_test, y_test)     # 안에서: scaler.transform → knn.score
list(pipe.named_steps)         # ['standardscaler', 'kneighborsclassifier']
```
원래 단위의 데이터를 그대로 넣어도 되고, 평가용에는 자동으로 `transform`만 합니다. 마지막 단계는 모델, 그 앞은 모두 변환기여야 합니다.""",
        "title": "파이프라인으로 묶기",
        "level": "중",
        "prompt": "- 표준화 → KNN(이웃 5명) 순서의 파이프라인 `pipe`를 만들어 **원래 단위의** 학습용으로 학습하시오. (빈칸 2개)\n- 평가용 정확도를 소수 셋째 자리까지 반올림해 `pipe_acc`에 저장하시오.",
        **mk('from sklearn.pipeline import make_pipeline\n\npipe = make_pipeline(«StandardScaler()», «KNeighborsClassifier(n_neighbors=5)»)\npipe.fit(X_train, y_train)\npipe_acc = round(pipe.score(X_test, y_test), 3)\n'),
        "check": """\
check("단계 이름", list(pipe.named_steps), ['standardscaler', 'kneighborsclassifier'])
check("파이프라인 정확도", pipe_acc, 0.713)""",
        "hints": ["변환기(표준화)가 먼저, 모델이 마지막입니다. 둘 다 괄호를 붙여 '만든' 객체를 넣습니다.", "빈칸은 `StandardScaler()`와 `KNeighborsClassifier(n_neighbors=5)`입니다."],
        "explain": "파이프라인의 정확도는 3번 문제에서 손으로 표준화한 결과와 같습니다. 같은 일을 하되 평가용에 `fit`할 틈이 없어졌습니다. 순서를 바꿔 모델을 앞에 두면 '변환할 수 없는 단계'라는 오류가 납니다. 스케일러를 빠뜨리고 KNN만 넣으면 오류는 없지만 정확도가 표준화 전과 같은 0.667로 돌아갑니다.",
        "wrong": ['from sklearn.pipeline import make_pipeline\n\npipe = make_pipeline(KNeighborsClassifier(n_neighbors=5))\npipe.fit(X_train, y_train)\npipe_acc = round(pipe.score(X_test, y_test), 3)\n'],
    },
    {
        "concept": """\
---
## 🔹 교차검증에도 파이프라인을
평가용 150명 한 번의 점수는 운이 섞입니다. **교차검증(cross-validation)**은 학습용을 5조각으로 나눠, 한 조각씩 돌아가며 시험 조각으로 쓰고 나머지로 학습해 점수 5개를 얻습니다.

```
조각:  [1][2][3][4][5]
1회:   시험 학습 학습 학습 학습
2회:   학습 시험 학습 학습 학습   … 5회까지 → 점수 5개의 평균
```
파이프라인을 넣으면 **매 회마다 그 회의 학습 조각으로만** 표준화를 맞춥니다. 표준화를 먼저 전체에 해 두고 교차검증하면, 시험 조각의 정보가 표준화에 섞여 들어갑니다.

```python
from sklearn.model_selection import cross_val_score
scores = cross_val_score(pipe, X_train, y_train, cv=5)
scores.mean()
```""",
        "title": "파이프라인 교차검증",
        "level": "상",
        "prompt": "- `pipe`를 학습용 `X_train`, `y_train`으로 5겹 교차검증해 점수 배열을 `scores`에 저장하시오. (빈칸 2개)\n- 평균을 소수 셋째 자리까지 반올림해 `cv_mean`에 저장하시오.",
        **mk('from sklearn.model_selection import cross_val_score\n\nscores = «cross_val_score»(pipe, X_train, y_train, «cv=5»)\ncv_mean = round(float(scores.mean()), 3)\n'),
        "check": """\
check("점수 개수", len(scores), 5)
check("교차검증 평균", cv_mean, 0.72)""",
        "hints": ["함수 이름은 '교차검증 점수'이고, 조각 수는 `cv=` 인자입니다.", "빈칸은 `cross_val_score`와 `cv=5`입니다."],
        "explain": "점수 5개의 평균은 평가용 한 번의 점수보다 덜 흔들리는 추정치입니다. 파이프라인 덕분에 각 회의 시험 조각은 표준화에도 쓰이지 않았습니다. 표준화를 먼저 학습용 전체에 하고 KNN만 교차검증하면 평균이 미묘하게 달라집니다. 이 데이터에서는 그 차이가 0.002(0.722 대 0.720)로 작지만, 원리상 시험 조각의 정보가 새어 든 누수입니다.",
        "wrong": ['from sklearn.model_selection import cross_val_score\n\n_s = StandardScaler().fit_transform(X)\nscores = cross_val_score(KNeighborsClassifier(n_neighbors=5), _s, y, cv=5)\ncv_mean = round(float(scores.mean()), 3)\n'],
    },
]
