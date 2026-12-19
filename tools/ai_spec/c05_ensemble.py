"""분류 5: 앙상블 (창작 문제, scikit-learn 내장 데이터)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _aidata import ML_NOTE, mk  # noqa: E402

SLUG = "c05_ensemble"
TITLE = "5. 앙상블: 나무 여럿이 숲을 이루면"
INTRO = f"""\
**목표:** 찾으려는 쪽(1, positive 클래스)을 직접 정하고, 결정 트리 하나와 랜덤 포레스트·그레이디언트 부스팅을 비교하며, 부트스트랩 표본이 무엇인지 손으로 확인합니다.
{ML_NOTE}

**예상 시간:** 40분 · 처음 한 번 scikit-learn·scipy·pandas 약 22MB를 받아요"""

DESC = "scikit-learn에 들어 있는 위스콘신 유방 종양 자료(`load_breast_cancer`)를 쓴다. 종양 569개의 세포 핵 측정값 30칸과 진단(악성/양성)이 있다. 원래 `target`은 **0이 악성, 1이 양성**이다."

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 어느 쪽을 1로 둘까
분류에서 1(positive 클래스)은 **우리가 찾아내려는 쪽**으로 정하는 것이 관례입니다. 이 자료에는 '양성 종양(benign)'이라는 말이 따로 나오므로 헷갈리지 않게 positive 클래스를 '양성'이라 부르지 않겠습니다. positive는 '양성 종양'이 아니라 '찾으려는 쪽'이라는 뜻입니다. 이 자료는 원래 악성이 0이라, 그대로 쓰면 '재현율'(6수업) 같은 지표가 양성 종양을 얼마나 찾았는지를 재게 됩니다. 찾고 싶은 것은 악성이니 뒤집어 둡니다.

```python
from sklearn.datasets import load_breast_cancer
data = load_breast_cancer(as_frame=True)
X = data.data
y = (data.target == 0).astype(int)    # 악성이면 1
```
⚠️ 의료 진단 예제이지만 실습용일 뿐, 실제 진단 도구가 아닙니다.""",
        "title": "악성을 1로",
        "level": "하",
        "prompt": DESC
        + "\n- **악성(원래 0)**이면 1, 아니면 0인 `y`를 만드시오. (빈칸 1개)\n- 악성 종양 수를 `n_malignant`에 정수로 저장하시오.\n- 평가용 25%, `stratify=y`, `random_state=42`로 나누는 코드는 되어 있다.",
        **mk('import numpy as np\nimport pandas as pd\nfrom sklearn.datasets import load_breast_cancer\nfrom sklearn.model_selection import train_test_split\n\ndata = load_breast_cancer(as_frame=True)\nX = data.data\ny = (data.target == «0»).astype(int)\nn_malignant = int(y.sum())\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, stratify=y, random_state=42)\n'),
        "check": """\
check("X의 모양", X.shape, (569, 30))
check("악성 수", n_malignant, 212)""",
        "hints": ["원래 자료에서 악성은 어떤 숫자로 적혀 있나요?", "빈칸은 `0`입니다."],
        "explain": "569개 중 악성이 212개입니다. `data.target`을 그대로 쓰면 1이 양성 종양(357개)이 되어, 뒤에서 '1을 얼마나 찾았나'를 물을 때 엉뚱한 쪽을 재게 됩니다.",
        "wrong": ['import numpy as np\nimport pandas as pd\nfrom sklearn.datasets import load_breast_cancer\nfrom sklearn.model_selection import train_test_split\n\ndata = load_breast_cancer(as_frame=True)\nX = data.data\ny = data.target\nn_malignant = int(y.sum())\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, stratify=y, random_state=42)\n'],
    },
    {
        "concept": """\
---
## 🔹 부트스트랩: 같은 주머니에서 다시 뽑기
랜덤 포레스트의 나무들은 서로 조금씩 **다른 데이터**로 학습합니다. 그 데이터는 원래 n개에서 **n번, 뽑은 것을 다시 넣으며(복원추출)** 뽑아 만듭니다. 이것이 부트스트랩 표본입니다.

```
원래:   A B C D E
표본1:  B B D E A     ← C는 안 뽑히고 B는 두 번
표본2:  C A A E E
```
복원추출이라 어떤 것은 여러 번, 어떤 것은 한 번도 안 뽑힙니다. n이 크면 서로 다른 것이 뽑히는 비율이 약 **63%**(1 − 1/e)로 모입니다.

```python
rng = np.random.default_rng(0)
idx = rng.integers(0, n, size=n)     # 0~n-1에서 n번, 중복 허용
len(np.unique(idx)) / n
```""",
        "title": "부트스트랩 표본",
        "level": "중",
        "prompt": "- 학습용 행 수 `n`에서 **중복을 허용해** n번 뽑은 번호 `idx`를 만드시오. 난수 생성기는 `np.random.default_rng(0)`. (빈칸 1개)\n- 서로 다른 번호의 비율을 소수 셋째 자리까지 반올림해 `unique_rate`에 저장하시오. (빈칸 1개)",
        **mk('n = len(X_train)\nrng = np.random.default_rng(0)\nidx = rng.«integers»(0, n, size=n)\nunique_rate = round(len(np.«unique»(idx)) / n, 3)\n'),
        "check": """\
check("뽑은 개수", len(idx), 426)
check("서로 다른 비율", unique_rate, 0.65)""",
        "hints": ["정수 난수를 만드는 메서드와 중복을 없애는 함수입니다.", "빈칸은 `integers`와 `unique`입니다."],
        "explain": "426개를 복원추출했더니 서로 다른 것은 65%뿐입니다(n이 클수록 63%에 가까워집니다). 나머지 35%쯤은 그 나무가 한 번도 보지 못한 데이터라, 나무마다 조금씩 다른 규칙을 배우게 됩니다. `rng.choice(n, n, replace=False)`처럼 중복 없이 뽑으면 그냥 순서만 섞은 것이라 비율이 1.0이 됩니다.",
        "wrong": ['n = len(X_train)\nrng = np.random.default_rng(0)\nidx = rng.choice(n, n, replace=False)\nunique_rate = round(len(np.unique(idx)) / n, 3)\n'],
    },
    {
        "concept": """\
---
## 🔹 랜덤 포레스트: 다수결하는 나무들
나무 한 그루는 데이터가 조금만 바뀌어도 모양이 크게 바뀝니다(분산이 큼). **랜덤 포레스트**는
1. 부트스트랩 표본마다 나무를 하나씩 키우고,
2. 질문을 고를 때마다 칸 일부만 후보로 주어 나무끼리 더 달라지게 한 뒤,
3. 모든 나무의 **다수결(확률 평균)**로 답합니다.

서로 다른 실수는 투표에서 상쇄되므로 한 그루보다 안정적입니다.

```python
from sklearn.ensemble import RandomForestClassifier
rf = RandomForestClassifier(n_estimators=100, random_state=0)
rf.fit(X_train, y_train)
```""",
        "title": "나무 한 그루 vs 숲",
        "level": "중",
        "prompt": "- `random_state=0`인 결정 트리 하나의 평가용 정확도를 `acc_tree`에,\n- 나무 100그루(`n_estimators=100`), `random_state=0`인 랜덤 포레스트의 평가용 정확도를 `acc_rf`에 소수 셋째 자리까지 반올림해 저장하시오. (빈칸 2개)",
        **mk('from sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import «RandomForestClassifier»\n\ntree = DecisionTreeClassifier(random_state=0).fit(X_train, y_train)\nacc_tree = round(tree.score(X_test, y_test), 3)\nrf = RandomForestClassifier(«n_estimators=100», random_state=0).fit(X_train, y_train)\nacc_rf = round(rf.score(X_test, y_test), 3)\n'),
        "check": """\
check("트리 하나", acc_tree, 0.937)
check("랜덤 포레스트", acc_rf, 0.972)
check("나무 수", len(rf.estimators_), 100)""",
        "hints": ["숲(forest)을 이루는 분류기 이름이고, 나무 수 인자는 '추정기 수'입니다.", "빈칸은 `RandomForestClassifier`와 `n_estimators=100`입니다."],
        "explain": "나무 한 그루보다 숲의 정확도가 높습니다. `rf.estimators_`에 실제로 나무 100그루가 들어 있습니다. 숲을 학습용으로 채점하면 1.0이 나오는데, 이건 외운 정도일 뿐이라 비교는 늘 평가용으로 합니다.",
        "wrong": ['from sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import RandomForestClassifier\n\ntree = DecisionTreeClassifier(random_state=0).fit(X_train, y_train)\nacc_tree = round(tree.score(X_test, y_test), 3)\nrf = RandomForestClassifier(n_estimators=100, random_state=0).fit(X_train, y_train)\nacc_rf = round(rf.score(X_train, y_train), 3)\n'],
    },
    {
        "concept": """\
---
## 🔹 그레이디언트 부스팅: 앞 나무의 실수를 고치는 나무
랜덤 포레스트가 나무들을 **나란히** 키워 투표한다면, **부스팅**은 나무를 **차례로** 키웁니다. 얕은 나무 하나로 대충 맞힌 뒤, 다음 나무는 '앞에서 틀린 만큼'을 맞히도록 학습하고, 이것을 계속 더해 갑니다.

```
1번 나무: 대충 맞힘 → 남은 실수
2번 나무: 그 실수를 맞힘 → 더 작은 실수
…  (learning_rate만큼씩 조심스럽게 더함)
```
```python
from sklearn.ensemble import GradientBoostingClassifier
gb = GradientBoostingClassifier(n_estimators=100, random_state=0)
gb.fit(X_train, y_train)
```""",
        "title": "부스팅",
        "level": "중",
        "prompt": "- 나무 100그루(`n_estimators=100`), `random_state=0`인 `GradientBoostingClassifier`를 학습하고 (빈칸 1개)\n- 평가용 정확도를 소수 셋째 자리까지 반올림해 `acc_gb`에 저장하시오.\n- 세 모델(트리, 숲, 부스팅)의 정확도 사전 `accs`에서 가장 높은 모델 이름을 `best`에 저장하시오. 같으면 앞에 있는 것. (빈칸 1개)",
        **mk('from sklearn.ensemble import GradientBoostingClassifier\n\ngb = «GradientBoostingClassifier»(n_estimators=100, random_state=0).fit(X_train, y_train)\nacc_gb = round(gb.score(X_test, y_test), 3)\naccs = {"tree": acc_tree, "rf": acc_rf, "gb": acc_gb}\nbest = «max»(accs, key=accs.get)\n'),
        "check": """\
check("부스팅 정확도", acc_gb, 0.965)
check("가장 좋은 모델", best, 'rf')""",
        "hints": ["'그레이디언트 부스팅 분류기'를 영어로 붙여 쓴 이름이고, 사전에서 값이 가장 큰 키는 `max(사전, key=사전.get)`로 찾습니다.", "빈칸은 `GradientBoostingClassifier`와 `max`입니다."],
        "explain": "부스팅도 나무 한 그루보다 확실히 낫습니다. 숲과 부스팅 중 무엇이 나은지는 데이터마다 다르고, 평가용 143개에서의 한두 개 차이는 우연일 수 있습니다. 그런 판단은 3수업에서 본 교차검증(회귀 예측 트랙 6수업에서 더 자세히 다룹니다)으로 더 단단하게 합니다.",
        "wrong": ['from sklearn.ensemble import GradientBoostingClassifier\n\ngb = GradientBoostingClassifier(n_estimators=100, random_state=0).fit(X_train, y_train)\nacc_gb = round(gb.score(X_test, y_test), 3)\naccs = {"tree": acc_tree, "rf": acc_rf, "gb": acc_gb}\nbest = min(accs, key=accs.get)\n'],
    },
    {
        "concept": """\
---
## 🔹 숲의 특성 중요도
랜덤 포레스트의 `feature_importances_`는 나무 100그루의 중요도를 평균한 것이라 나무 한 그루보다 안정적입니다.

```python
imp = pd.Series(rf.feature_importances_, index=X.columns)
imp.sort_values(ascending=False).head(3)   # 큰 순서로 3개
```
`sort_values()`의 기본은 **작은 순서**입니다. 큰 순서가 필요하면 `ascending=False`를 꼭 붙이세요.""",
        "title": "중요한 칸 세 개",
        "level": "하",
        "prompt": "- 랜덤 포레스트 `rf`의 특성 중요도를 칸 이름이 붙은 Series `imp`로 만들고\n- 중요도가 **큰** 순서로 칸 이름 3개를 목록 `top3`에 담으시오. (빈칸 2개)",
        **mk('imp = pd.Series(rf.feature_importances_, index=X.columns)\ntop3 = imp.sort_values(«ascending=False»).«head»(3).index.tolist()\n'),
        "check": """\
check("중요도 상위 3", top3, ['worst perimeter', 'worst concave points', 'worst radius'])""",
        "hints": ["내림차순 정렬 인자와 앞에서 몇 개를 자르는 메서드입니다.", "빈칸은 `ascending=False`와 `head`입니다."],
        "explain": "상위 칸은 'worst'(세포 핵마다 잰 값 중 가장 큰 값 세 개의 평균) 계열이고, 둘레(perimeter)·반지름(radius)·오목한 점(concave points)입니다. 다만 중요도는 '얼마나 많이 쓰였나'일 뿐 방향을 말하지 않습니다(4수업). 값이 클수록 악성인지 작을수록 악성인지는 무리별 평균을 봐야 알 수 있습니다. 이 자료에서는 세 칸 모두 악성 쪽이 큽니다(예: worst perimeter 평균이 악성 141, 양성 종양 87). `ascending=False`를 빼면 가장 덜 중요한 칸 3개가 나옵니다.",
        "wrong": ['imp = pd.Series(rf.feature_importances_, index=X.columns)\ntop3 = imp.sort_values().head(3).index.tolist()\n'],
    },
]
