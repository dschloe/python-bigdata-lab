"""분류 4: 결정 트리 (창작 문제, 가상 자료)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _aidata import ML_NOTE, coupon, mk  # noqa: E402

SLUG = "c04_tree"
TITLE = "4. 결정 트리: 스무고개로 분류하기"
INTRO = f"""\
**목표:** 지니 불순도를 손으로 계산해 트리가 질문을 고르는 기준을 이해하고, `DecisionTreeClassifier`를 그림으로 보고, 깊이에 따른 과적합과 특성 중요도를 확인합니다.
{ML_NOTE}

**예상 시간:** 40분 · 처음 한 번 scikit-learn·scipy·pandas·matplotlib 약 27MB를 받아요"""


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
## 🔹 지니 불순도: 이 무리는 얼마나 섞여 있나
결정 트리는 "최근방문 ≤ 10일인가?" 같은 예/아니오 질문으로 데이터를 둘로 가릅니다. 좋은 질문은 갈라진 두 무리가 각각 **한 가지 답으로 깔끔하게 모이는** 질문입니다.

섞인 정도를 재는 눈금이 **지니 불순도**입니다. 무리에서 두 명을 뽑았을 때 **답이 서로 다를 확률**이라고 생각하면 됩니다.
- 모두 같은 답이면 0 (완전히 깔끔)
- 반반이면 0.5 (가장 섞임, 답이 두 가지일 때)

계산은 "1 − (각 답 비율의 제곱을 모두 더한 것)"입니다. 1이 40명, 0이 60명이면 1 − (0.4² + 0.6²) = 0.48.

질문 하나의 점수는 갈라진 두 무리의 불순도를 **사람 수로 가중평균**한 값이고, 트리는 이 값이 가장 작아지는 질문을 고릅니다.""",
        "title": "지니 불순도 손계산",
        "level": "하",
        "prompt": "- 답별 인원 목록 `counts`를 받아 지니 불순도를 돌려주는 `gini(counts)`를 완성하시오. (빈칸 1개)\n- 100명(1이 40, 0이 60)을 어떤 질문으로 나눴더니 왼쪽은 [1이 30, 0이 10], 오른쪽은 [1이 10, 0이 50]이 되었다. 두 무리의 불순도를 인원으로 가중평균한 값을 `split`에 저장하시오. (빈칸 1개)\n- 두 값은 소수 넷째 자리까지 반올림한다.",
        **mk('import numpy as np\n\n\ndef gini(counts):\n    p = np.array(counts) / sum(counts)\n    return 1 - «(p ** 2).sum()»\n\n\nbefore = round(float(gini([40, 60])), 4)\nleft, right = [30, 10], [10, 50]\nsplit = round(float((sum(left) * gini(left) + sum(right) * gini(right)) / «100»), 4)\n'),
        "check": """\
check("나누기 전", before, 0.48)
check("나눈 뒤 가중평균", split, 0.3167)""",
        "hints": ["비율 배열 `p`를 제곱해 모두 더한 것을 1에서 뺍니다. 가중평균은 전체 인원으로 나눕니다.", "빈칸은 `(p ** 2).sum()`과 `100`입니다."],
        "explain": "나누기 전 0.48이던 불순도가 질문 하나로 약 0.317로 줄었습니다. 트리는 가능한 모든 질문(칸 × 기준값)에 대해 이 계산을 하고, 가장 많이 줄이는 질문을 맨 위에 둡니다. 제곱 대신 비율을 그냥 더하면 늘 1이 되어 불순도가 0이 나옵니다.",
        "wrong": ['import numpy as np\n\n\ndef gini(counts):\n    p = np.array(counts) / sum(counts)\n    return 1 - p.sum()\n\n\nbefore = round(float(gini([40, 60])), 4)\nleft, right = [30, 10], [10, 50]\nsplit = round(float((sum(left) * gini(left) + sum(right) * gini(right)) / 100), 4)\n'],
    },
    {
        "concept": """\
---
## 🔹 `DecisionTreeClassifier`와 깊이 제한
질문을 몇 단계까지 이어 갈지 정하는 것이 `max_depth`입니다. 깊이 2면 한 회원이 받는 질문이 최대 2번이고, 끝 마디(잎, leaf)는 최대 4개입니다.

```python
from sklearn.tree import DecisionTreeClassifier
tree = DecisionTreeClassifier(max_depth=2, random_state=0)
tree.fit(X_train, y_train)
tree.get_depth(), tree.get_n_leaves()
X.columns[tree.tree_.feature[0]]     # 맨 위 질문에 쓴 칸
```
트리는 표준화가 필요 없습니다. 질문이 "이 칸이 어떤 값보다 작은가"라서 눈금을 늘이거나 줄여도 답이 같기 때문입니다.""",
        "title": "깊이 2짜리 트리",
        "level": "하",
        "prompt": DESC
        + "\n- 데이터 읽기와 나누기는 되어 있다.\n- 깊이를 2로 제한하고 `random_state=0`인 결정 트리 `tree`를 학습하시오. (빈칸 2개)\n- 맨 위 질문에 쓰인 칸 이름을 `root`에 저장하시오.",
        **mk(SPLIT + 'from sklearn.tree import DecisionTreeClassifier\n\ntree = DecisionTreeClassifier(«max_depth=2», random_state=0)\ntree.«fit»(X_train, y_train)\nroot = X.columns[tree.tree_.feature[0]]\n'),
        "check": """\
check("깊이", tree.get_depth(), 2)
check("잎 개수", int(tree.get_n_leaves()), 4)
check("맨 위 질문의 칸", root, '최근방문')
check("평가용 정확도", round(tree.score(X_test, y_test), 3), 0.74)""",
        "hints": ["깊이 제한 인자는 '최대 깊이'를 영어로 줄인 것입니다.", "빈칸은 `max_depth=2`와 `fit`입니다."],
        "explain": "맨 위 질문은 `최근방문`으로 골라졌습니다. 쿠폰 사용을 가장 깔끔하게 가르는 칸이라는 뜻입니다. 깊이를 제한하지 않으면 트리는 학습용을 거의 다 외울 때까지 질문을 늘려 깊이가 훨씬 깊어집니다.",
        "wrong": [SPLIT + 'from sklearn.tree import DecisionTreeClassifier\n\ntree = DecisionTreeClassifier(random_state=0)\ntree.fit(X_train, y_train)\nroot = X.columns[tree.tree_.feature[0]]\n'],
    },
    {
        "concept": """\
---
## 🔹 트리를 그림으로 보기: `plot_tree`
트리의 장점은 사람이 읽을 수 있다는 것입니다. `plot_tree`는 상자(마디)마다 질문, 지니 값, 인원, 답별 인원을 적어 그려 줍니다.

```python
import matplotlib.pyplot as plt
from sklearn.tree import plot_tree

fig, ax = plt.subplots(figsize=(10, 5))
plot_tree(tree, feature_names=["visits", "recency", "spend", "push"],
          class_names=["no", "yes"], filled=True, ax=ax)
```
상자 하나가 `ax.texts`의 글상자(텍스트) 하나로 들어갑니다(화살표 옆 True/False 글자도 섞여 있어요). 상자마다 `gini = …` 줄이 있으니 그 글자를 세면 상자 수가 됩니다. (한글 글꼴이 없을 수 있어 이름은 영어로 씁니다.)""",
        "title": "트리 그림",
        "level": "중",
        "prompt": "- `tree`를 `ax2`에 그리시오. 특성 이름은 `[\"visits\", \"recency\", \"spend\", \"push\"]`, 답 이름은 `[\"no\", \"yes\"]`, 색 채우기를 켠다. (빈칸 2개)\n- `ax2.texts` 중 `gini`라는 글자가 들어 있는 글자의 개수(상자 수)를 `n_boxes`에 저장하시오.",
        **mk('import matplotlib.pyplot as plt\nfrom sklearn.tree import plot_tree\n\nfig2, ax2 = plt.subplots(figsize=(10, 5))\n«plot_tree»(tree, feature_names=["visits", "recency", "spend", "push"],\n          class_names=["no", "yes"], filled=True, «ax=ax2»)\nn_boxes = sum("gini" in t.get_text() for t in ax2.texts)\n'),
        "check": """\
check("상자 수", n_boxes, 7)
check("맨 위 상자의 첫 줄", ax2.texts[0].get_text().splitlines()[0], 'recency <= 26.5')""",
        "hints": ["그리는 함수는 `plot_tree`이고, 어느 축에 그릴지는 `ax=` 인자로 정합니다.", "빈칸은 `plot_tree`와 `ax=ax2`입니다."],
        "explain": "깊이 2 트리는 맨 위 1개, 둘째 줄 2개, 잎 4개로 상자가 7개입니다. 맨 위 상자에 질문(`recency <= …`)이 적혀 있습니다. 각 잎의 색이 진할수록 그 잎의 답이 한쪽으로 몰려 있다는 뜻입니다.",
        "wrong": ['import matplotlib.pyplot as plt\nfrom sklearn.tree import plot_tree\n\nfig2, ax2 = plt.subplots(figsize=(10, 5))\nplot_tree(tree, feature_names=["visits", "recency", "spend", "push"],\n          class_names=["no", "yes"], filled=True, max_depth=1, ax=ax2)\nn_boxes = sum("gini" in t.get_text() for t in ax2.texts)\n'],
    },
    {
        "concept": """\
---
## 🔹 과적합: 학습용만 잘 맞히는 트리
깊이를 늘릴수록 트리는 학습용을 점점 완벽하게 맞힙니다. 그러다 어느 순간부터는 **우연한 잡음까지 외워서** 평가용 점수가 오히려 떨어집니다. 이것이 **과적합(overfitting)**입니다.

```
정확도 ↑  학습용 ────────────────── 1.0 가까이(0.998)
          평가용    ╱‾‾‾╲___
                 ╱         ‾‾‾
          └──────────────────→ 깊이
```
그래서 깊이는 **평가용(또는 교차검증) 점수가 가장 높은 곳**에서 고릅니다. 학습용 점수로 고르면 늘 '가장 깊은 트리'가 뽑힙니다.""",
        "title": "깊이에 따른 과적합",
        "level": "중",
        "prompt": "- 깊이 `[1, 2, 3, 4, 6, 8, None]`(None은 제한 없음)마다 `random_state=0` 트리를 학습해 학습용·평가용 정확도를 `train_acc`, `test_acc` 목록에 소수 셋째 자리까지 반올림해 담으시오. (빈칸 1개)\n- **평가용** 정확도가 가장 높은 깊이를 `best_depth`에 저장하시오(같으면 얕은 쪽). (빈칸 1개)",
        **mk('depths = [1, 2, 3, 4, 6, 8, None]\ntrain_acc, test_acc = [], []\nfor d in depths:\n    m = DecisionTreeClassifier(max_depth=d, random_state=0).fit(X_train, y_train)\n    train_acc.append(round(m.score(X_train, y_train), 3))\n    test_acc.append(round(m.score(«X_test, y_test»), 3))\nbest_depth = depths[int(np.argmax(«test_acc»))]\n'),
        "check": """\
check("학습용 정확도", train_acc, [0.738, 0.738, 0.784, 0.8, 0.858, 0.92, 0.998])
check("평가용 정확도", test_acc, [0.74, 0.74, 0.7, 0.693, 0.687, 0.633, 0.68])
check("가장 좋은 깊이", best_depth, 1)""",
        "hints": ["평가용 정확도는 평가용 X와 y로 채점하고, 고를 때도 평가용 목록을 봅니다.", "빈칸은 `X_test, y_test`와 `test_acc`입니다."],
        "explain": "학습용 정확도는 깊이가 늘수록 1.0 가까이(0.998)까지 올라가지만, 평가용은 얕은 깊이에서 가장 높고(깊이 1과 2가 0.74로 같아 얕은 1을 고릅니다. `np.argmax`는 같은 값이면 앞의 것을 돌려줍니다) 깊어질수록 떨어집니다. 학습용 점수로 고르면 제한 없는 트리(None)가 뽑히는데, 그 트리는 평가용에서 가장 나쁜 축에 듭니다.",
        "wrong": ['depths = [1, 2, 3, 4, 6, 8, None]\ntrain_acc, test_acc = [], []\nfor d in depths:\n    m = DecisionTreeClassifier(max_depth=d, random_state=0).fit(X_train, y_train)\n    train_acc.append(round(m.score(X_train, y_train), 3))\n    test_acc.append(round(m.score(X_test, y_test), 3))\nbest_depth = depths[int(np.argmax(train_acc))]\n'],
    },
    {
        "concept": """\
---
## 🔹 특성 중요도
`feature_importances_`는 각 칸이 트리 전체에서 **불순도를 얼마나 줄였는지**의 몫입니다. 모두 더하면 1입니다.

```python
imp = pd.Series(model.feature_importances_, index=X.columns)
imp.sort_values(ascending=False)
imp.idxmax()          # 가장 중요한 칸 이름
```
중요도는 '얼마나 자주, 얼마나 크게 쓰였나'일 뿐 방향(+/−)은 알려 주지 않습니다. 방향은 로지스틱 회귀의 계수나 트리 그림으로 확인합니다.""",
        "title": "특성 중요도",
        "level": "중",
        "prompt": "- 중요도를 여러 칸에서 보려고 조금 더 깊은 트리(깊이 4, `random_state=0`) `tree4`를 학습하시오.\n- 특성 중요도를 칸 이름이 붙은 Series `imp`로 만들고 (빈칸 1개)\n- 가장 중요한 칸 이름을 `top`에 저장하시오. (빈칸 1개)",
        **mk('tree4 = DecisionTreeClassifier(max_depth=4, random_state=0).fit(X_train, y_train)\nimp = pd.Series(tree4.«feature_importances_», index=X.columns)\ntop = imp.«idxmax»()\n'),
        "check": """\
check("중요도 합", round(float(imp.sum()), 6), 1.0)
check("중요도(소수 셋째 자리)", imp.round(3).to_dict(), {'방문횟수': 0.15, '최근방문': 0.7, '평균결제': 0.15, '앱알림': 0.0})
check("가장 중요한 칸", top, '최근방문')""",
        "hints": ["속성 이름은 '특성 중요도'를 영어로 쓰고 끝에 `_`를 붙입니다. 가장 큰 값의 이름표는 `idx` + `max`입니다.", "빈칸은 `feature_importances_`와 `idxmax`입니다."],
        "explain": "`최근방문`이 가장 중요한 칸입니다. 맨 위 질문에 쓰였고 불순도를 가장 많이 줄였기 때문입니다. `idxmin`을 쓰면 가장 덜 쓰인 칸이 나옵니다. 중요도는 방향을 말하지 않으니 '최근방문이 클수록 쓴다'처럼 읽으면 안 됩니다.",
        "wrong": ['tree4 = DecisionTreeClassifier(max_depth=4, random_state=0).fit(X_train, y_train)\nimp = pd.Series(tree4.feature_importances_, index=X.columns)\ntop = imp.idxmin()\n'],
    },
]
