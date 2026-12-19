"""군집 2: k는 몇 개? 엘보와 실루엣 (창작 문제, 가상 자료)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _aidata import ML_NOTE, mk, shoppers  # noqa: E402

SLUG = "u02_choose_k"
TITLE = "2. k는 몇 개? 엘보와 실루엣"
INTRO = f"""\
**목표:** K-평균은 무리 수 k를 사람이 정해 줘야 합니다. 무리 안 흩어짐(inertia)이 줄어드는 모양(엘보)과 실루엣 점수로 k를 고르고, 처음 중심을 잘못 잡으면 결과가 나빠지는 것도 확인합니다.
{ML_NOTE}

**예상 시간:** 30분 · 처음 한 번 scikit-learn·scipy·pandas·matplotlib 약 27MB를 받아요(그다음부터는 브라우저에 저장돼 빨라요)"""


def generate(outdir):
    shoppers(outdir)


HEAD = 'import numpy as np\nimport pandas as pd\nfrom sklearn.cluster import KMeans\nfrom sklearn.preprocessing import StandardScaler\n\nshop = pd.read_csv("data/shoppers.csv")\nX = shop.drop(columns=["회원ID"])\nZ = StandardScaler().fit_transform(X)\n'

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 inertia: 무리 안이 얼마나 촘촘한가
K-평균이 줄이려는 값은 **점마다 자기 중심까지 거리의 제곱을 모두 더한 것**입니다. scikit-learn은 이것을 `inertia_`라고 부릅니다.

```
k=1:  ·· ·  ★  · ··      모든 점이 한 중심까지 → 큼
k=4:  ·★·   ·★·  ·★· ·★·   점마다 가까운 중심 → 작음
```
k를 늘리면 inertia는 **늘 줄어듭니다**(극단적으로 k=점 개수면 0). 그래서 inertia가 가장 작은 k를 고르면 안 되고, **줄어드는 속도가 갑자기 느려지는 곳**을 봅니다.

```python
KMeans(n_clusters=k, n_init=10, random_state=0).fit(Z).inertia_
```""",
        "title": "k마다 inertia",
        "level": "하",
        "prompt": "제공된 데이터(shoppers.csv)는 1수업의 서점 회원 300명이다. 표준화한 `Z`가 준비되어 있다.\n- k = 1~8마다 `KMeans`(`n_init=10`, `random_state=0`)를 `Z`로 학습해 inertia를 소수 첫째 자리까지 반올림해 `inertias`에 담으시오. (빈칸 2개)",
        **mk(HEAD + 'ks = list(range(1, 9))\ninertias = []\nfor k in ks:\n    km = KMeans(n_clusters=«k», n_init=10, random_state=0).fit(Z)\n    inertias.append(round(float(km.«inertia_»), 1))\n'),
        "check": """\
check("k=1~8 inertia", inertias, [1200.0, 742.3, 361.0, 147.5, 131.2, 117.5, 105.6, 100.1])""",
        "hints": ["무리 수에는 반복 변수를, 흩어짐 값은 학습한 모델의 `inertia_` 속성입니다.", "빈칸은 `k`와 `inertia_`입니다."],
        "explain": "k=1일 때 1200은 '표준화한 네 칸 × 300명'의 분산 합(4 × 300)과 같습니다. k=2→3→4에서 742 → 361 → 148로 크게 줄다가, 4 다음부터는 131, 118, 106으로 조금씩만 줄어듭니다. 표준화하지 않은 `X`로 재면 평균금액처럼 단위가 큰 칸 때문에 k=1의 160,839부터 k=8의 4,800까지, 수천~십수만 단위의 전혀 다른 숫자가 나옵니다.",
        "wrong": [HEAD + 'ks = list(range(1, 9))\ninertias = []\nfor k in ks:\n    km = KMeans(n_clusters=k, n_init=10, random_state=0).fit(X)\n    inertias.append(round(float(km.inertia_), 1))\n'],
    },
    {
        "concept": """\
---
## 🔹 엘보(팔꿈치) 그림
k를 x축, inertia를 y축에 점과 선으로 그리면, 가파르게 내려오다 갑자기 완만해지는 꺾인 자리가 보입니다. 팔을 굽힌 모양이라 **엘보(elbow)**라고 부르고, 그 자리를 k의 후보로 봅니다.

```
inertia
 │●
 │ ╲
 │  ●
 │   ╲
 │    ●
 │     ╲●──●──●──●──●   ← 여기부터 완만
 └────────────────────→ k      (점 8개 = k 1~8)
```""",
        "title": "엘보 그림",
        "level": "하",
        "prompt": "- `ax2`에 `ks`를 x, `inertias`를 y로 점(`marker=\"o\"`)과 선을 그리시오. (빈칸 1개)\n- x축 이름은 `k`, y축 이름은 `inertia`로 다시오. (빈칸 1개)",
        **mk('import matplotlib.pyplot as plt\n\nfig2, ax2 = plt.subplots()\nax2.«plot»(ks, inertias, marker="o")\nax2.set_xlabel(«"k"»)\nax2.set_ylabel("inertia")\n'),
        "check": """\
check("선 개수", len(ax2.lines), 1)
check("x 값", [int(v) for v in ax2.lines[0].get_xdata()], [1, 2, 3, 4, 5, 6, 7, 8])
check("표시 모양", ax2.lines[0].get_marker(), 'o')
check("축 이름", [ax2.get_xlabel(), ax2.get_ylabel()], ['k', 'inertia'])""",
        "hints": ["점과 선을 함께 그리는 함수는 `plot`이고, 축 이름은 문자열로 줍니다.", "빈칸은 `plot`과 `\"k\"`입니다."],
        "explain": "k=4에서 꺾이는 팔꿈치가 또렷합니다. 다만 실제 데이터의 엘보는 이처럼 뚜렷하지 않은 경우가 많아, 다음 문제의 실루엣처럼 다른 잣대를 함께 봅니다. `marker=\"o\"`를 빼면 선만 남아, k마다 값이 어디 찍혔는지 읽기 어렵습니다.",
        "wrong": ['import matplotlib.pyplot as plt\n\nfig2, ax2 = plt.subplots()\nax2.plot(ks, inertias)\nax2.set_xlabel("k")\nax2.set_ylabel("inertia")\n'],
    },
    {
        "concept": """\
---
## 🔹 실루엣 점수: 내 무리에 잘 붙어 있나
점 하나마다 두 거리를 잽니다.

- a = 같은 무리 점들까지의 평균 거리 (작을수록 좋음)
- b = 가장 가까운 **다른** 무리 점들까지의 평균 거리 (클수록 좋음)

> 실루엣 = (b − a) ÷ (a와 b 중 큰 값)

1에 가까우면 제자리에 잘 붙은 점, 0 근처면 두 무리 경계, 음수면 엉뚱한 무리에 들어간 점입니다. 전체 평균을 `silhouette_score`가 계산합니다. inertia와 달리 k가 크다고 좋아지지 않아서, **점수가 가장 높은 k**를 고르면 됩니다(k ≥ 2에서만 정의).

```python
from sklearn.metrics import silhouette_score
silhouette_score(Z, km.labels_)
```""",
        "title": "실루엣으로 k 고르기",
        "level": "중",
        "prompt": "- k = 2~8마다 `KMeans`(`n_init=10`, `random_state=0`)로 묶어 실루엣 점수를 소수 셋째 자리까지 `sil`(사전, 키는 k)에 담으시오. (빈칸 1개)\n- 실루엣 점수가 가장 높은 k를 `best_k`에 저장하시오. (빈칸 1개)",
        **mk('from sklearn.metrics import silhouette_score\n\nsil = {}\nfor k in range(2, 9):\n    labels = KMeans(n_clusters=k, n_init=10, random_state=0).fit_predict(Z)\n    sil[k] = round(float(«silhouette_score»(Z, labels)), 3)\nbest_k = «max»(sil, key=sil.get)\n'),
        "check": """\
check("실루엣 점수", sil, {2: 0.42, 3: 0.564, 4: 0.657, 5: 0.58, 6: 0.453, 7: 0.358, 8: 0.263})
check("best_k", best_k, 4)""",
        "hints": ["점수 함수는 `silhouette_score`, 사전에서 값이 가장 큰 키를 고르려면 `max(사전, key=사전.get)`입니다.", "빈칸은 `silhouette_score`와 `max`입니다."],
        "explain": "실루엣은 k=4에서 0.657로 가장 높고, k가 더 커지면 0.58, 0.45, …로 떨어집니다. 엘보와 같은 답입니다. inertia처럼 '가장 작은 값'을 고르는 습관으로 `min`을 쓰면 실루엣이 가장 나쁜 k=8이 뽑힙니다.",
        "wrong": ['from sklearn.metrics import silhouette_score\n\nsil = {}\nfor k in range(2, 9):\n    labels = KMeans(n_clusters=k, n_init=10, random_state=0).fit_predict(Z)\n    sil[k] = round(float(silhouette_score(Z, labels)), 3)\nbest_k = min(sil, key=sil.get)\n'],
    },
    {
        "concept": """\
---
## 🔹 점 하나하나의 실루엣
평균 점수 하나로는 어느 무리가 약한지 모릅니다. `silhouette_samples`는 점마다 실루엣을 돌려줍니다. 이것으로

- 음수인 점(다른 무리에 더 가까운 점)이 몇 개인지
- 무리별 평균 실루엣이 가장 낮은 무리는 어디인지

를 보면, k를 너무 크게 잡아 **한 무리를 억지로 쪼갠** 흔적이 드러납니다.

```python
from sklearn.metrics import silhouette_samples
s = silhouette_samples(Z, labels)
(s < 0).sum()
```""",
        "title": "억지로 쪼갠 무리 찾기",
        "level": "중",
        "prompt": "- k=4와 k=6으로 각각 묶어(`n_init=10`, `random_state=0`) 점별 실루엣을 구하시오. (빈칸 1개)\n- 실루엣이 음수인 점의 수를 `neg`(사전, 키 4와 6)에, 무리별 평균 실루엣 가운데 가장 낮은 값을 소수 셋째 자리까지 `worst`(사전)에 담으시오. (빈칸 1개)",
        **mk('from sklearn.metrics import silhouette_samples\n\nneg, worst = {}, {}\nfor k in [4, 6]:\n    labels = KMeans(n_clusters=k, n_init=10, random_state=0).fit_predict(Z)\n    s = «silhouette_samples»(Z, labels)\n    neg[k] = int((s < 0).sum())\n    worst[k] = round(float(min(s[labels == c].mean() for c in range(«k»))), 3)\n'),
        "check": """\
check("음수 실루엣 점 수", neg, {4: 0, 6: 3})
check("가장 약한 무리의 평균 실루엣", worst, {4: 0.591, 6: 0.226})""",
        "hints": ["점마다 실루엣을 주는 함수는 `silhouette_samples`이고, 무리 번호는 0부터 k−1까지입니다.", "빈칸은 `silhouette_samples`와 `k`입니다."],
        "explain": "k=4에서는 음수인 점이 없고 가장 약한 무리도 0.59입니다. k=6에서는 음수인 점이 생기고, 0.2 남짓한 약한 무리들이 나타납니다. 원래 한 덩어리인 무리를 둘로 쪼개면 쪼갠 두 조각이 서로 가까워 실루엣이 떨어집니다. `range(4)`로 고정하면 k=6의 나머지 두 무리를 보지 못합니다.",
        "wrong": ['from sklearn.metrics import silhouette_samples\n\nneg, worst = {}, {}\nfor k in [4, 6]:\n    labels = KMeans(n_clusters=k, n_init=10, random_state=0).fit_predict(Z)\n    s = silhouette_samples(Z, labels)\n    neg[k] = int((s < 0).sum())\n    worst[k] = round(float(min(s[labels == c].mean() for c in range(4))), 3)\n'],
    },
    {
        "concept": """\
---
## 🔹 처음 중심이 나쁘면
K-평균은 '더 나아지지 않으면 멈추는' 방법이라, 시작을 잘못하면 엉뚱한 답에서 멈출 수 있습니다(국소 최솟값). 예를 들어 처음 중심 두 개가 한 무리 안에 떨어지면, 그 무리는 둘로 쪼개지고 다른 두 무리는 하나로 합쳐진 채 끝납니다.

- `init="random"`: 점 k개를 무작위로 골라 시작 (나쁜 시작이 잦음)
- `init="k-means++"`(기본값): 서로 멀리 떨어진 점을 골라 시작
- `n_init=10`: 열 번 시작해 inertia가 가장 작은 결과를 씀

```python
KMeans(n_clusters=4, init="random", n_init=1, random_state=r)
```""",
        "title": "나쁜 시작 세어 보기",
        "level": "상",
        "prompt": "- `random_state` 0~9마다 `KMeans(n_clusters=4, init=\"random\", n_init=1)`로 학습해 inertia를 소수 첫째 자리까지 `runs`에 담으시오. (빈칸 2개)\n- inertia가 200보다 큰 (나쁜) 시작의 수를 `n_bad`에 저장하시오.",
        **mk('runs = []\nfor r in range(10):\n    km = KMeans(n_clusters=4, init=«"random"», n_init=«1», random_state=r).fit(Z)\n    runs.append(round(float(km.inertia_), 1))\nn_bad = sum(v > 200 for v in runs)\n'),
        "check": """\
check("열 번의 inertia", runs, [147.5, 466.2, 147.5, 467.9, 147.5, 147.5, 465.5, 147.5, 147.5, 147.5])
check("나쁜 시작 수", n_bad, 3)""",
        "hints": ["시작 방법은 문자열 `\"random\"`, 시작 횟수는 1번입니다.", "빈칸은 `\"random\"`과 `1`입니다."],
        "explain": "열 번 중 세 번은 inertia가 470 근처에서 멈췄습니다. 좋은 답(147.5)의 세 배입니다. 무리 둘이 합쳐지고 하나가 쪼개진 상태입니다. `n_init=10`으로 바꾸면 매번 열 번 중 가장 좋은 것을 고르니 나쁜 결과가 사라집니다. 그래서 실제로는 `n_init`을 여러 번으로 둡니다.",
        "wrong": ['runs = []\nfor r in range(10):\n    km = KMeans(n_clusters=4, init="random", n_init=10, random_state=r).fit(Z)\n    runs.append(round(float(km.inertia_), 1))\nn_bad = sum(v > 200 for v in runs)\n'],
    },
]
