"""군집 4: DBSCAN으로 모양 따라 묶고 잡음 골라내기 (make_moons + 가상 잡음)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _aidata import ML_NOTE, mk  # noqa: E402

SLUG = "u04_dbscan"
TITLE = "4. DBSCAN: 모양 따라 묶고 잡음 골라내기"
INTRO = f"""\
**목표:** 둥글지 않은 무리와 동떨어진 잡음 점이 섞인 데이터에서 K-평균이 실패하는 것을 보고, '이웃이 빽빽한 곳'을 이어 붙이는 DBSCAN으로 무리 수를 미리 정하지 않고 묶으며 잡음을 따로 골라냅니다. eps를 고르는 요령도 익힙니다.
{ML_NOTE}

**예상 시간:** 30분 · 처음 한 번 scikit-learn·scipy·matplotlib 약 25MB를 받아요(그다음부터는 브라우저에 저장돼 빨라요)"""

HEAD = (
    'import numpy as np\nfrom sklearn.datasets import make_moons\nfrom sklearn.metrics import adjusted_rand_score\n\n'
    'Xm, ym = make_moons(n_samples=300, noise=0.07, random_state=0)\n'
    'rng = np.random.default_rng(5)\nnoise_pts = rng.uniform([-1.5, -1], [2.5, 1.5], size=(15, 2))\n'
    'X = np.vstack([Xm, noise_pts])          # 앞 300개는 초승달, 뒤 15개는 흩뿌린 점\n'
)
DESC = "초승달 두 개(`make_moons`, 300점)에 평면 위로 흩뿌린 점 15개를 더한 `X`(315 × 2)가 있다. 앞 300점의 실제 초승달 번호는 `ym`이다."

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 K-평균이 못 하는 것
K-평균은 점을 **가장 가까운 중심**에 붙입니다. 그래서 무리의 경계는 늘 두 중심의 한가운데를 지나는 **직선**이 되고, 무리는 둥근 덩어리 모양이 됩니다.

```
   ╭───╮              ╭───╮   ← 두 초승달이 맞물려 있으면
  ╱     ╲   ╲     ╱  ╱         직선 하나로는 가를 수 없다
         ╲   ╰───╯
```
초승달처럼 휘어진 무리는 중심 두 개로 나눌 수 없어, K-평균은 비스듬한 직선 하나로 평면을 왼쪽과 오른쪽으로 잘라 버립니다. 초승달 하나하나가 그 직선에 걸려 두 쪽으로 나뉩니다.""",
        "title": "초승달과 K-평균",
        "level": "하",
        "prompt": DESC
        + "\n- `KMeans`(무리 2개, `n_init=10`, `random_state=0`)로 `X`를 묶어 `labels_km`을 만드시오. (빈칸 1개)\n- 앞 300점에 대해 `ym`과의 ARI를 소수 셋째 자리까지 `ari_km`에 저장하시오. (빈칸 1개)",
        **mk(HEAD + 'from sklearn.cluster import KMeans\n\nlabels_km = KMeans(n_clusters=«2», n_init=10, random_state=0).fit_predict(X)\nari_km = round(float(adjusted_rand_score(ym, labels_km«[:300]»)), 3)\n'),
        "check": """\
check("X의 모양", X.shape, (315, 2))
check("K-평균 ARI", ari_km, 0.234)""",
        "hints": ["초승달은 두 개이고, 실제 번호가 있는 점은 앞 300개뿐입니다.", "빈칸은 `2`와 `[:300]`입니다."],
        "explain": "ARI가 0.23에 그칩니다. 무리 수를 정확히 2로 알려 줘도 K-평균은 초승달을 따라가지 못하고, 평면을 비스듬한 직선으로 좌우로 갈라 버립니다. 무리 수를 3으로 늘려도 ARI는 0.28 정도로 여전히 낮습니다. 모양이 둥글지 않다는 것이 문제입니다.",
        "wrong": [HEAD + 'from sklearn.cluster import KMeans\n\nlabels_km = KMeans(n_clusters=3, n_init=10, random_state=0).fit_predict(X)\nari_km = round(float(adjusted_rand_score(ym, labels_km[:300])), 3)\n'],
    },
    {
        "concept": """\
---
## 🔹 DBSCAN: 빽빽한 곳을 이어 붙이기
DBSCAN은 두 숫자만 받습니다.

- `eps`: 이웃으로 칠 거리 (반지름)
- `min_samples`: 반지름 안에 이만큼(자기 포함) 있으면 **핵심점**

```
핵심점 ●: 반지름 안에 점이 충분 → 무리의 몸통
경계점 ○: 핵심점의 반지름 안에 있지만 자신은 이웃이 적음 → 무리의 가장자리
잡음  ×: 어느 핵심점의 반지름에도 안 들어감 → 번호 −1
```
핵심점끼리 반지름 안에 있으면 같은 무리로 이어 붙입니다. 그래서 휘어진 모양도 따라가고, **무리 수를 미리 정하지 않으며**, 외딴 점은 잡음(−1)으로 따로 남깁니다.

```python
from sklearn.cluster import DBSCAN
labels = DBSCAN(eps=0.2, min_samples=5).fit_predict(X)
```""",
        "title": "DBSCAN으로 묶기",
        "level": "중",
        "prompt": "- `DBSCAN(eps=0.2, min_samples=5)`로 `X`를 묶어 `labels_db`를 만드시오. (빈칸 1개)\n- 잡음(−1)을 **뺀** 무리 수를 `n_clusters`에, 잡음 점 수를 `n_noise`에 저장하시오. (빈칸 1개)\n- 앞 300점의 ARI를 소수 셋째 자리까지 `ari_db`에 저장하시오.",
        **mk('from sklearn.cluster import DBSCAN\n\nlabels_db = «DBSCAN»(eps=0.2, min_samples=5).fit_predict(X)\nn_clusters = len(set(labels_db) - «{-1}»)\nn_noise = int((labels_db == -1).sum())\nari_db = round(float(adjusted_rand_score(ym, labels_db[:300])), 3)\n'),
        "check": """\
check("무리 수(잡음 제외)", n_clusters, 2)
check("잡음 점 수", n_noise, 10)
check("DBSCAN ARI", ari_db, 1.0)
check("잡음은 모두 흩뿌린 점인가", bool((labels_db[:300] != -1).all()), True)""",
        "hints": ["모델 이름은 `DBSCAN`, 무리 번호 집합에서 잡음 번호 −1을 빼려면 `{-1}`을 뺍니다.", "빈칸은 `DBSCAN`과 `{-1}`입니다."],
        "explain": "무리 수를 알려 주지 않았는데도 두 초승달을 정확히 찾고(ARI 1.0), 흩뿌린 점 15개 중 10개를 잡음으로 골라냈습니다. 나머지 5개는 초승달 위나 바로 옆에 떨어져 무리에 들어갔습니다(4개는 핵심점, 1개는 경계점). 초승달 점은 하나도 잡음으로 잘못 버리지 않았습니다. −1을 빼지 않고 세면 잡음까지 한 무리로 쳐 3이 나옵니다.",
        "wrong": ['from sklearn.cluster import DBSCAN\n\nlabels_db = DBSCAN(eps=0.2, min_samples=5).fit_predict(X)\nn_clusters = len(set(labels_db))\nn_noise = int((labels_db == -1).sum())\nari_db = round(float(adjusted_rand_score(ym, labels_db[:300])), 3)\n'],
    },
    {
        "concept": """\
---
## 🔹 eps가 너무 작거나 크면
- eps가 **작으면**: 반지름 안에 이웃이 모자라 핵심점이 드물어지고, 무리가 잘게 끊기며 잡음이 많아집니다.
- eps가 **크면**: 반지름이 두 초승달 사이 틈을 넘어가 둘이 하나로 이어집니다.

```
eps 작음:  ·· ·  ·· ·   ← 조각조각, 잡음 많음
eps 적당:  (───)  (───)
eps 큼:    (──────────)  ← 다 붙음
```""",
        "title": "eps 바꿔 보기",
        "level": "중",
        "prompt": "- eps `[0.1, 0.15, 0.2, 0.25, 0.3]`마다 `DBSCAN(min_samples=5)`로 묶어 잡음 제외 무리 수를 `n_by`에, 잡음 점 수를 `noise_by`에(둘 다 사전, 키는 eps) 담으시오. (빈칸 2개)",
        **mk('n_by, noise_by = {}, {}\nfor e in [0.1, 0.15, 0.2, 0.25, 0.3]:\n    lab = DBSCAN(«eps=e», min_samples=5).fit_predict(X)\n    n_by[e] = len(set(lab) - {-1})\n    noise_by[e] = int((lab == «-1»).sum())\n'),
        "check": """\
check("eps별 무리 수", n_by, {0.1: 13, 0.15: 2, 0.2: 2, 0.25: 1, 0.3: 1})
check("eps별 잡음 수", noise_by, {0.1: 41, 0.15: 13, 0.2: 10, 0.25: 8, 0.3: 8})""",
        "hints": ["반지름은 `eps=` 인자로 반복 변수를 주고, 잡음 번호는 −1입니다.", "빈칸은 `eps=e`와 `-1`입니다."],
        "explain": "eps 0.1에서는 무리가 13조각으로 끊기고 잡음이 41개입니다. 0.15~0.2에서 두 무리가 되고, 0.25부터는 두 초승달이 이어져 무리가 하나뿐입니다. 쓸 만한 eps 구간이 넓지 않다는 것이 DBSCAN의 어려운 점입니다. `eps=`를 빼면 기본값 0.5로 다섯 번 모두 같은 결과가 나옵니다.",
        "wrong": ['n_by, noise_by = {}, {}\nfor e in [0.1, 0.15, 0.2, 0.25, 0.3]:\n    lab = DBSCAN(min_samples=5).fit_predict(X)\n    n_by[e] = len(set(lab) - {-1})\n    noise_by[e] = int((lab == -1).sum())\n'],
    },
    {
        "concept": """\
---
## 🔹 eps 고르는 요령: k-거리 그림
점마다 **k번째로 가까운 이웃까지의 거리**(k = `min_samples`)를 재서 작은 것부터 늘어놓습니다. 무리 안의 점은 이 거리가 작고 고르며, 잡음 점에서 갑자기 커집니다. 그 **꺾이는 자리의 높이**를 eps로 잡습니다.

```
k-거리
   │                  ╱   ← 잡음 점들
   │                 ╱
   │ _______________╱      ← 꺾이는 곳 ≈ eps
   └──────────────────→ 점(정렬)
```
```python
from sklearn.neighbors import NearestNeighbors
dist, _ = NearestNeighbors(n_neighbors=5).fit(X).kneighbors(X)
kdist = np.sort(dist[:, -1])     # 자기 자신이 첫 이웃이므로 5번째 = 자신 포함 5개
```""",
        "title": "k-거리 그림",
        "level": "상",
        "prompt": "- `NearestNeighbors(n_neighbors=5)`로 점마다 5번째 이웃까지의 거리를 정렬해 `kdist`에 담으시오. (빈칸 2개)\n- `ax4`에 `kdist`를 선으로 그리고, 95% 지점의 값(`np.quantile(kdist, 0.95)`)을 소수 셋째 자리까지 `q95`에 저장하시오.",
        **mk('import matplotlib.pyplot as plt\nfrom sklearn.neighbors import NearestNeighbors\n\ndist, _ = NearestNeighbors(n_neighbors=«5»).fit(X).kneighbors(X)\nkdist = np.sort(dist[:, «-1»])\nfig4, ax4 = plt.subplots()\nax4.plot(kdist)\nax4.set_ylabel("5-NN distance")\nq95 = round(float(np.quantile(kdist, 0.95)), 3)\n'),
        "check": """\
check("kdist 길이", len(kdist), 315)
check("정렬되었나", bool((np.diff(kdist) >= 0).all()), True)
check("95% 지점", q95, 0.173)
check("선 개수", len(ax4.lines), 1)""",
        "hints": ["이웃 수는 `min_samples`와 같게, 가장 먼(마지막) 이웃 열을 고릅니다.", "빈칸은 `5`와 `-1`입니다."],
        "explain": "그림은 오른쪽 끝에서 가파르게 올라갑니다. 95% 지점이 0.17 남짓이라, 그보다 조금 큰 0.2가 앞 문제에서 잘 맞은 이유가 보입니다. 첫 번째 열(`dist[:, 0]`)은 자기 자신까지의 거리라 전부 0입니다.",
        "wrong": ['import matplotlib.pyplot as plt\nfrom sklearn.neighbors import NearestNeighbors\n\ndist, _ = NearestNeighbors(n_neighbors=5).fit(X).kneighbors(X)\nkdist = np.sort(dist[:, 0])\nfig4, ax4 = plt.subplots()\nax4.plot(kdist)\nax4.set_ylabel("5-NN distance")\nq95 = round(float(np.quantile(kdist, 0.95)), 3)\n'],
    },
    {
        "concept": """\
---
## 🔹 잡음이 섞이면: single 연결 vs DBSCAN
3수업에서 single 연결은 깨끗한 초승달을 완벽히 갈랐습니다. 그런데 single은 '가장 가까운 한 쌍'만 보므로, 외딴 점 하나가 남아 있으면 **그 점 하나를 따로 떼어 내는 것**으로 무리 2개를 채워 버립니다. DBSCAN은 외딴 점을 잡음으로 빼 두고 무리를 찾으니 이런 일이 없습니다.

| | 무리 수 | 잡음 | 모양 |
|---|---|---|---|
| K-평균 | 미리 정함 | 없음(모두 배정) | 둥근 덩어리 |
| 계층(single) | 미리 정하거나 높이로 | 없음 | 사슬 모양도 가능, 잡음에 약함 |
| DBSCAN | 자동 | −1로 표시 | 아무 모양, eps에 민감 |""",
        "title": "잡음 앞에서 무너지는 single",
        "level": "중",
        "prompt": "- `AgglomerativeClustering(n_clusters=2, linkage=\"single\")`로 `X`(잡음 포함)를 묶어 무리별 인원을 정렬해 `sizes_single`에 저장하시오. (빈칸 1개)\n- 앞 300점의 ARI를 소수 셋째 자리까지 `ari_single`에 저장하시오.\n- 2번 문제의 DBSCAN에서 핵심점 수를 `n_core`에 저장하시오. (빈칸 1개)",
        **mk('from sklearn.cluster import AgglomerativeClustering\n\nlab_s = AgglomerativeClustering(n_clusters=2, linkage=«"single"»).fit_predict(X)\nsizes_single = sorted(np.bincount(lab_s).tolist())\nari_single = round(float(adjusted_rand_score(ym, lab_s[:300])), 3)\ndb = DBSCAN(eps=0.2, min_samples=5).fit(X)\nn_core = len(db.«core_sample_indices_»)\n'),
        "check": """\
check("single 무리별 인원", sizes_single, [1, 314])
check("single ARI", ari_single, 0.0)
check("핵심점 수", n_core, 303)""",
        "hints": ["연결 방법은 `\"single\"`, 핵심점 번호는 `core_sample_indices_` 속성에 있습니다.", "빈칸은 `\"single\"`과 `core_sample_indices_`입니다."],
        "explain": "single 연결은 가장 멀리 떨어진 흩뿌린 점 하나만 한 무리로 떼어 내고 나머지 314점을 한 무리로 묶었습니다. 초승달을 전혀 가르지 못해 ARI는 0입니다. 같은 데이터에서 DBSCAN은 ARI 1.0이었습니다. 핵심점은 315점 가운데 303개이고, 나머지 12개 가운데 10개가 잡음, 2개가 경계점입니다(경계점 하나는 2번 문제에서 본 흩뿌린 점, 다른 하나는 초승달의 점). ward로 바꾸면 인원과 ARI가 달라집니다.",
        "wrong": ['from sklearn.cluster import AgglomerativeClustering\n\nlab_s = AgglomerativeClustering(n_clusters=2, linkage="ward").fit_predict(X)\nsizes_single = sorted(np.bincount(lab_s).tolist())\nari_single = round(float(adjusted_rand_score(ym, lab_s[:300])), 3)\ndb = DBSCAN(eps=0.2, min_samples=5).fit(X)\nn_core = len(db.core_sample_indices_)\n'],
    },
]
