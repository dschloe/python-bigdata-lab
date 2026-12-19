"""군집 3: 계층 군집과 덴드로그램 (창작 문제, 가상 자료 + make_moons)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _aidata import ML_NOTE, mk, shoppers  # noqa: E402

SLUG = "u03_hierarchical"
TITLE = "3. 계층 군집과 덴드로그램"
INTRO = f"""\
**목표:** 가장 가까운 둘을 하나씩 합쳐 나가는 계층 군집을 해 보고, 합친 기록을 나무 그림(덴드로그램)으로 읽어 무리 수를 정합니다. '가깝다'를 무리 사이에서 어떻게 재느냐(연결 방법)에 따라 결과가 달라지는 것도 봅니다.
{ML_NOTE}

**예상 시간:** 30분 · 처음 한 번 scikit-learn·scipy·pandas·matplotlib 약 27MB를 받아요(그다음부터는 브라우저에 저장돼 빨라요)"""


def generate(outdir):
    shoppers(outdir)


HEAD = 'import numpy as np\nimport pandas as pd\nfrom sklearn.preprocessing import StandardScaler\n\nshop = pd.read_csv("data/shoppers.csv")\nX = shop.drop(columns=["회원ID"])\nZ = StandardScaler().fit_transform(X)\n'

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 아래에서 위로 합치기
계층 군집(병합형)은 k를 미리 정하지 않습니다.

```
처음: 점 하나하나가 무리 (300개)
반복: 가장 가까운 두 무리를 하나로 합친다
끝:   모두 한 무리 (합치기 299번)
```
scipy의 `linkage`가 이 합치기 기록을 표로 돌려줍니다. 한 줄이 한 번의 합치기이고, 세 번째 칸이 **합칠 때의 거리(높이)**입니다. 마지막 줄일수록 멀리 떨어진 큰 무리끼리 합친 것이라 높이가 큽니다.

**ward** 방법은 '합쳤을 때 무리 안 흩어짐이 가장 적게 늘어나는' 두 무리를 고릅니다. K-평균과 같은 잣대라 결과가 비슷하게 나옵니다.

```python
from scipy.cluster.hierarchy import linkage
L = linkage(Z, method="ward")
```""",
        "title": "합치기 기록",
        "level": "하",
        "prompt": "제공된 데이터(shoppers.csv)는 1수업의 서점 회원 300명이다. 표준화한 `Z`가 준비되어 있다.\n- `linkage`로 `Z`를 ward 방법으로 합친 기록 `L`을 만드시오. (빈칸 2개)\n- 마지막 네 번의 합치기 높이를 소수 둘째 자리까지 `last4`에 담으시오.",
        **mk(HEAD + 'from scipy.cluster.hierarchy import linkage\n\nL = «linkage»(Z, method=«"ward"»)\nlast4 = [round(float(h), 2) for h in L[-4:, 2]]\n'),
        "check": """\
check("L의 모양", L.shape, (299, 4))
check("마지막 네 번의 높이", last4, [5.67, 20.66, 27.61, 30.26])""",
        "hints": ["함수 이름은 `linkage`, 방법은 문자열로 줍니다.", "빈칸은 `linkage`와 `\"ward\"`입니다."],
        "explain": "300개를 하나로 합치려면 299번 합쳐야 해서 표는 299줄입니다. 마지막 네 번의 높이는 5.67 다음에 20.66으로 훌쩍 뜁니다. 네 무리가 된 뒤부터는 정말 멀리 떨어진 무리끼리 억지로 합친다는 신호입니다. 방법을 `\"single\"`로 두면 다른 높이가 나옵니다.",
        "wrong": [HEAD + 'from scipy.cluster.hierarchy import linkage\n\nL = linkage(Z, method="single")\nlast4 = [round(float(h), 2) for h in L[-4:, 2]]\n'],
    },
    {
        "concept": """\
---
## 🔹 원하는 무리 수에서 자르기
합치기 기록이 있으면, 원하는 무리 수가 남은 시점에서 멈춘 결과를 언제든 꺼낼 수 있습니다. K-평균처럼 k마다 다시 학습할 필요가 없습니다.

```python
from scipy.cluster.hierarchy import fcluster
labels = fcluster(L, t=4, criterion="maxclust")   # 무리 번호 1~4
```
두 군집 결과가 얼마나 같은지는 **ARI**(조정 랜드 지수)로 잽니다. 무리 번호가 달라도(0번↔2번) 같은 회원끼리 묶였으면 1, 무작위 수준이면 0 근처입니다.

```python
from sklearn.metrics import adjusted_rand_score
adjusted_rand_score(labels_a, labels_b)
```""",
        "title": "네 무리로 자르고 K-평균과 비교",
        "level": "중",
        "prompt": "- `L`을 무리 4개가 되도록 잘라 `labels_h`를 만드시오. (빈칸 1개)\n- 무리별 인원을 정렬해 `sizes_h`에 저장하시오(번호가 1부터라는 점에 주의).\n- `KMeans(n_clusters=4, n_init=10, random_state=0)` 결과와의 ARI를 소수 셋째 자리까지 `agree`에 저장하시오. (빈칸 1개)",
        **mk('from scipy.cluster.hierarchy import fcluster\nfrom sklearn.cluster import KMeans\nfrom sklearn.metrics import adjusted_rand_score\n\nlabels_h = fcluster(L, t=4, criterion=«"maxclust"»)\nsizes_h = sorted(np.bincount(labels_h)[1:].tolist())\nlabels_k = KMeans(n_clusters=4, n_init=10, random_state=0).fit_predict(Z)\nagree = round(float(«adjusted_rand_score»(labels_h, labels_k)), 3)\n'),
        "check": """\
check("무리별 인원(정렬)", sizes_h, [50, 80, 80, 90])
check("K-평균과의 ARI", agree, 1.0)""",
        "hints": ["무리 '개수'로 자르는 기준은 `\"maxclust\"`, 두 결과를 비교하는 점수는 `adjusted_rand_score`입니다.", "빈칸은 `\"maxclust\"`와 `adjusted_rand_score`입니다."],
        "explain": "계층 군집도 50·80·80·90명으로 나누고, K-평균과의 ARI가 1.0입니다. 방법은 달라도 무리가 뚜렷한 데이터에서는 같은 답에 이릅니다. 기준을 `\"distance\"`로 두면 t=4를 '높이 4'로 읽어 무리가 더 잘게 나옵니다.",
        "wrong": ['from scipy.cluster.hierarchy import fcluster\nfrom sklearn.cluster import KMeans\nfrom sklearn.metrics import adjusted_rand_score\n\nlabels_h = fcluster(L, t=4, criterion="distance")\nsizes_h = sorted(np.bincount(labels_h)[1:].tolist())\nlabels_k = KMeans(n_clusters=4, n_init=10, random_state=0).fit_predict(Z)\nagree = round(float(adjusted_rand_score(labels_h, labels_k)), 3)\n'],
    },
    {
        "concept": """\
---
## 🔹 덴드로그램: 합치기를 나무로
합치기 기록을 그림으로 그리면 거꾸로 선 나무가 됩니다. 아래 끝(잎)이 점, 가로선이 합치기, 가로선의 **높이**가 합칠 때의 거리입니다.

```
높이
 30 ┤      ┌────────┴────────┐
 20 ┤  ┌───┴───┐         ┌───┴──┐
  5 ┤ ┌┴┐    ┌─┴┐       ┌┴┐   ┌┴┐
    └─잎 잎 ─ 잎 잎 ───── 잎 잎 ─ 잎 잎
```
점이 300개면 잎이 빽빽해 읽을 수 없으니, 마지막 p개 무리만 잎으로 보이게 자릅니다(`truncate_mode="lastp"`).

```python
from scipy.cluster.hierarchy import dendrogram
d = dendrogram(L, truncate_mode="lastp", p=8, ax=ax)
```""",
        "title": "덴드로그램 그리기",
        "level": "중",
        "prompt": "- `ax3`에 `L`의 덴드로그램을 **마지막 8개 무리만** 잎으로 보이게 그리고 결과를 `d`에 받으시오. (빈칸 2개)\n- y축 이름은 `height`로 다시오.",
        **mk('import matplotlib.pyplot as plt\nfrom scipy.cluster.hierarchy import dendrogram\n\nfig3, ax3 = plt.subplots()\nd = dendrogram(L, truncate_mode=«"lastp"», p=«8», ax=ax3)\nax3.set_ylabel("height")\n'),
        "check": """\
check("잎 개수", len(d["ivl"]), 8)
check("가로선(합치기) 개수", len(d["icoord"]), 7)
check("가장 높은 합치기(반올림)", round(float(max(max(c) for c in d["dcoord"])), 2), 30.26)
check("y축 이름", ax3.get_ylabel(), 'height')""",
        "hints": ["'마지막 p개'를 뜻하는 방식 이름은 `\"lastp\"`이고, p에는 잎 수를 줍니다.", "빈칸은 `\"lastp\"`와 `8`입니다."],
        "explain": "잎 8개 위로 합치기 7번이 그려지고, 맨 위 가로선의 높이는 30.26입니다. 아래쪽 네 무리 안의 합치기는 모두 6보다 낮게(3.7~5.7) 촘촘히 붙어 있고, 그 위로 긴 세로선이 뻗어 있습니다. 긴 세로선은 '이 무리들은 오래 따로 지냈다', 즉 서로 멀다는 뜻입니다.",
        "wrong": ['import matplotlib.pyplot as plt\nfrom scipy.cluster.hierarchy import dendrogram\n\nfig3, ax3 = plt.subplots()\nd = dendrogram(L, truncate_mode="level", p=8, ax=ax3)\nax3.set_ylabel("height")\n'],
    },
    {
        "concept": """\
---
## 🔹 높이로 자르기
덴드로그램에 가로로 칼금을 그으면, 칼금이 지나가는 세로선 수가 곧 무리 수입니다. `criterion="distance"`는 '이 높이 이하의 합치기만 인정'한다는 뜻입니다.

```python
fcluster(L, t=10, criterion="distance")   # 높이 10에서 자르기
```
칼금 위치를 바꿔도 무리 수가 **오래 그대로인 구간**이 있다면, 그 무리 수가 데이터에 잘 맞는 답입니다. 가장 긴 세로선 구간을 찾는 셈입니다.""",
        "title": "칼금 높이와 무리 수",
        "level": "중",
        "prompt": "- 높이 `[2, 5, 10, 20, 30]`에서 각각 잘랐을 때의 무리 수를 `n_at`(사전, 키는 높이)에 담으시오. (빈칸 2개)",
        **mk('n_at = {}\nfor t in [2, 5, 10, 20, 30]:\n    lab = fcluster(L, t=t, criterion=«"distance"»)\n    n_at[t] = int(len(«np.unique(lab)»))\n'),
        "check": """\
check("높이별 무리 수", n_at, {2: 19, 5: 5, 10: 4, 20: 4, 30: 2})""",
        "hints": ["높이로 자르는 기준은 `\"distance\"`이고, 서로 다른 번호의 개수는 `np.unique`로 셉니다.", "빈칸은 `\"distance\"`와 `np.unique(lab)`입니다."],
        "explain": "높이 10에서 20까지 넓은 구간에서 무리 수가 4로 그대로입니다. 5.67에서 20.66 사이의 긴 빈칸 덕분입니다. 높이 5에서는 5개인데, 네 무리 중 하나가 안에서 5.67 높이에 합쳐지므로 그 합치기가 인정되지 않아 둘로 남기 때문입니다. 높이 2에서는 무리 안까지 잘게 쪼개져 19개, 30에서는 두 개만 남습니다. 기준을 `\"maxclust\"`로 두면 t를 무리 수로 읽어 전혀 다른 결과가 됩니다.",
        "wrong": ['n_at = {}\nfor t in [2, 5, 10, 20, 30]:\n    lab = fcluster(L, t=t, criterion="maxclust")\n    n_at[t] = int(len(np.unique(lab)))\n'],
    },
    {
        "concept": """\
---
## 🔹 연결 방법: 무리 사이 거리를 어떻게 잴까
점 사이 거리는 정했지만, **무리와 무리** 사이 거리는 여러 가지로 정할 수 있습니다.

| 연결 | 무리 사이 거리 | 성격 |
|---|---|---|
| `single` | 가장 가까운 두 점 | 길게 이어진 모양도 따라감, 잡음에 약함 |
| `complete` | 가장 먼 두 점 | 둥글고 비슷한 크기 |
| `average` | 모든 쌍의 평균 | 중간 |
| `ward` | 합칠 때 늘어나는 흩어짐 | K-평균과 비슷, 둥근 무리 |

서로 맞물린 초승달 두 개(`make_moons`)처럼 둥글지 않은 무리에서 차이가 크게 납니다.

```python
from sklearn.cluster import AgglomerativeClustering
AgglomerativeClustering(n_clusters=2, linkage="single").fit_predict(Xm)
```""",
        "title": "초승달에서 연결 방법 비교",
        "level": "상",
        "prompt": "- `make_moons(n_samples=300, noise=0.07, random_state=0)`로 만든 `Xm`, `ym`(실제 초승달 번호)이 있다.\n- 연결 방법 `ward`, `average`, `single`마다 `AgglomerativeClustering`(무리 2개)으로 묶어 `ym`과의 ARI를 소수 셋째 자리까지 `ari_by`(사전)에 담으시오. (빈칸 2개)\n- ARI가 가장 높은 방법을 `best_link`에 저장하시오.",
        **mk('from sklearn.cluster import AgglomerativeClustering\nfrom sklearn.datasets import make_moons\n\nXm, ym = make_moons(n_samples=300, noise=0.07, random_state=0)\nari_by = {}\nfor link in ["ward", "average", "single"]:\n    lab = AgglomerativeClustering(n_clusters=2, «linkage=link»).fit_predict(«Xm»)\n    ari_by[link] = round(float(adjusted_rand_score(ym, lab)), 3)\nbest_link = max(ari_by, key=ari_by.get)\n'),
        "check": """\
check("연결 방법별 ARI", ari_by, {'ward': 0.399, 'average': 0.517, 'single': 1.0})
check("best_link", best_link, 'single')""",
        "hints": ["연결 방법은 `linkage=` 인자로, 학습에는 초승달 좌표를 씁니다.", "빈칸은 `linkage=link`와 `Xm`입니다."],
        "explain": "single만 두 초승달을 정확히 가릅니다(ARI 1.0). 초승달 안의 점들은 이웃끼리 촘촘히 이어져 있어 '가장 가까운 점' 기준이 사슬처럼 따라가기 때문입니다. ward와 average는 둥근 무리를 찾으려 해, 두 초승달을 따라 가르지 않고 비스듬한 선 하나로 왼쪽 위와 오른쪽 아래로 나눕니다. 다만 single은 잡음 점 하나에도 사슬이 끊기거나 엉뚱하게 이어집니다. 다음 수업의 DBSCAN이 그 약점을 다룹니다. `linkage=`를 빼면 세 번 모두 ward로 돌아 같은 점수가 나옵니다.",
        "wrong": ['from sklearn.cluster import AgglomerativeClustering\nfrom sklearn.datasets import make_moons\n\nXm, ym = make_moons(n_samples=300, noise=0.07, random_state=0)\nari_by = {}\nfor link in ["ward", "average", "single"]:\n    lab = AgglomerativeClustering(n_clusters=2).fit_predict(Xm)\n    ari_by[link] = round(float(adjusted_rand_score(ym, lab)), 3)\nbest_link = max(ari_by, key=ari_by.get)\n'],
    },
]
