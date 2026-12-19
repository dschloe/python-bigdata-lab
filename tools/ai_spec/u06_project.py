"""군집 6: 종합 — 손글씨 숫자를 정답 없이 묶기 (scikit-learn digits 데이터)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _aidata import ML_NOTE, mk  # noqa: E402

SLUG = "u06_project"
TITLE = "6. 종합: 손글씨 숫자를 정답 없이 묶기"
INTRO = f"""\
**목표:** 8×8 손글씨 숫자 1,797장을 정답 없이 K-평균으로 열 무리로 묶고, 정답과 비교해 얼마나 맞았는지, 어떤 숫자가 무리를 얻지 못했는지 봅니다. PCA로 칸을 줄여도 결과가 유지되는지, 무리 중심이 어떤 모양인지 그림으로 확인합니다.
{ML_NOTE}

**예상 시간:** 40분 · 처음 한 번 scikit-learn·scipy·matplotlib 약 25MB를 받아요(그다음부터는 브라우저에 저장돼 빨라요)"""

HEAD = 'import numpy as np\nfrom sklearn.cluster import KMeans\nfrom sklearn.datasets import load_digits\nfrom sklearn.metrics import adjusted_rand_score\n\nD, t = load_digits(return_X_y=True)     # D: (1797, 64) 픽셀 밝기 0~16, t: 실제 숫자\n'
DESC = "scikit-learn에 들어 있는 손글씨 숫자(`load_digits`)를 쓴다. 한 장은 8×8 = 64칸의 밝기(0~16)이고, `D`의 한 행이 한 장이다. 실제 숫자 `t`는 **채점할 때만** 쓴다."

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 그림도 숫자 표
손글씨 한 장은 8×8 격자의 밝기 64개입니다. 이것을 한 줄로 펴면 64칸짜리 행 하나가 되고, 1,797장이 모이면 1797 × 64 표가 됩니다. 군집에서는 이 64칸이 곧 특성입니다.

```
 0  0  5 13  9  1  0  0        한 줄로 펴기
 0  0 13 15 10 15  5  0   →   [0, 0, 5, 13, 9, 1, 0, 0, 0, 0, 13, ...]
 ...                               (64칸)
```
그림으로 볼 때는 다시 `reshape(8, 8)`로 접어서 `imshow`로 그립니다.""",
        "title": "숫자 열 장 보기",
        "level": "하",
        "prompt": DESC
        + "\n- 2행 5열의 작은 그림 10개(`fig1`, `axes1`)에 처음 10장을 8×8로 접어 회색조(`cmap=\"gray_r\"`)로 그리시오. (빈칸 2개)\n- 각 그림의 제목은 실제 숫자 `t[i]`로 단다.",
        **mk('import matplotlib.pyplot as plt\n\n' + HEAD + 'fig1, axes1 = plt.subplots(2, 5, figsize=(6, 3))\nfor i, ax in enumerate(axes1.ravel()):\n    ax.«imshow»(D[i].reshape(«8, 8»), cmap="gray_r")\n    ax.set_title(str(t[i]))\n    ax.axis("off")\n'),
        "check": """\
check("D의 모양", D.shape, (1797, 64))
check("그림 칸 수", len(fig1.axes), 10)
check("한 장의 모양", fig1.axes[0].images[0].get_array().shape, (8, 8))
check("제목", [ax.get_title() for ax in fig1.axes], ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9'])""",
        "hints": ["이미지를 그리는 함수는 `imshow`, 64칸을 정사각형으로 접는 모양은 8 × 8입니다.", "빈칸은 `imshow`와 `8, 8`입니다."],
        "explain": "0부터 9까지 손글씨가 차례로 보입니다. 해상도가 낮아도 사람 눈에는 숫자가 또렷합니다. K-평균은 이 64개 밝기 값의 거리만 보고 비슷한 장끼리 묶게 됩니다. `reshape(4, 16)`처럼 접으면 숫자 모양이 깨져 보이고 모양도 채점에서 틀립니다.",
        "wrong": ['import matplotlib.pyplot as plt\n\n' + HEAD + 'fig1, axes1 = plt.subplots(2, 5, figsize=(6, 3))\nfor i, ax in enumerate(axes1.ravel()):\n    ax.imshow(D[i].reshape(4, 16), cmap="gray_r")\n    ax.set_title(str(t[i]))\n    ax.axis("off")\n'],
    },
    {
        "concept": """\
---
## 🔹 열 무리로 묶고 정답과 견주기
K-평균에 무리 10개를 주고 64칸 그대로 묶습니다. 정답 `t`는 학습에 쓰지 않고 **채점에만** 씁니다. 무리 번호와 숫자는 이름이 다르니(무리 3번이 숫자 7일 수도 있음) ARI로 비교합니다.

⚠️ 1수업에서는 단위가 다른 칸을 맞추려고 표준화했습니다. 여기서는 64칸이 **모두 같은 단위(밝기 0~16)**입니다. 표준화하면 가장자리처럼 거의 늘 0인 칸의 작은 흔들림까지 크게 부풀려, 오히려 묶음이 나빠질 수 있습니다.""",
        "title": "K-평균 10무리",
        "level": "중",
        "prompt": "- `D`를 `KMeans`(무리 10개, `n_init=10`, `random_state=2`)로 묶은 모델 `km`을 만드시오. (빈칸 1개)\n- 실제 숫자 `t`와의 ARI를 소수 셋째 자리까지 `ari_raw`에 저장하시오. (빈칸 1개)\n- 비교를 위해 표준화한 `D`로 같은 방법을 써 ARI를 소수 셋째 자리까지 `ari_z`에 저장하시오.",
        **mk('from sklearn.preprocessing import StandardScaler\n\nkm = KMeans(n_clusters=«10», n_init=10, random_state=2).fit(D)\nari_raw = round(float(adjusted_rand_score(«t», km.labels_)), 3)\nDz = StandardScaler().fit_transform(D)\nari_z = round(float(adjusted_rand_score(t, KMeans(n_clusters=10, n_init=10, random_state=2).fit_predict(Dz))), 3)\n'),
        "check": """\
check("ARI(그대로)", ari_raw, 0.664)
check("ARI(표준화)", ari_z, 0.467)""",
        "hints": ["숫자는 0~9 열 가지이고, 비교 대상은 실제 숫자 `t`입니다.", "빈칸은 `10`과 `t`입니다."],
        "explain": "정답을 한 번도 보지 않았는데 ARI가 0.66입니다. 같은 숫자끼리 상당히 잘 모였다는 뜻입니다. 표준화하면 0.47로 떨어집니다. 표준화는 '단위가 다를 때' 쓰는 도구이지, 늘 붙이는 의식이 아닙니다.",
        "wrong": ['from sklearn.preprocessing import StandardScaler\n\nkm = KMeans(n_clusters=8, n_init=10, random_state=2).fit(D)\nari_raw = round(float(adjusted_rand_score(t, km.labels_)), 3)\nDz = StandardScaler().fit_transform(D)\nari_z = round(float(adjusted_rand_score(t, KMeans(n_clusters=10, n_init=10, random_state=2).fit_predict(Dz))), 3)\n'],
    },
    {
        "concept": """\
---
## 🔹 무리마다 이름 붙이기: 다수결
무리 하나에 들어간 장들의 실제 숫자를 세어, **가장 많은 숫자**를 그 무리의 이름으로 붙입니다. 이름대로 맞힌 비율을 **순도(purity)**라고 합니다.

```
어떤 무리: 숫자 7이 170장, 4가 8장, 3과 9가 7장씩 …  → 이름 '7'
```
이름을 붙이고 나면 '어떤 숫자가 무리를 하나도 얻지 못했는지'도 보입니다. 두 무리가 같은 숫자를 이름으로 가져가면, 어딘가 다른 숫자는 자기 무리가 없습니다.

```python
counts = np.bincount(t[km.labels_ == c], minlength=10)
counts.argmax()
```""",
        "title": "다수결 이름과 순도",
        "level": "상",
        "prompt": "- 무리 번호 c(0~9)마다 그 무리 안 실제 숫자의 다수결로 이름을 정해 `name_of`(사전: 무리 번호 → 숫자)에 담으시오. (빈칸 1개)\n- 이름대로 맞힌 비율(순도)을 소수 셋째 자리까지 `purity`에 저장하시오. (빈칸 1개)\n- 어느 무리의 이름도 되지 못한 숫자를 정렬해 `orphan`에 담으시오.",
        **mk('name_of = {}\nfor c in range(10):\n    counts = np.bincount(t[km.labels_ == c], minlength=10)\n    name_of[c] = int(counts.«argmax()»)\npred_digit = np.array([name_of[c] for c in km.labels_])\npurity = round(float((pred_digit == «t»).mean()), 3)\norphan = sorted(set(range(10)) - set(name_of.values()))\n'),
        "check": """\
check("이름들(정렬)", sorted(name_of.values()), [0, 1, 1, 2, 3, 4, 5, 6, 7, 9])
check("순도", purity, 0.791)
check("이름을 못 얻은 숫자", orphan, [8])""",
        "hints": ["가장 많은 숫자의 위치는 `argmax()`, 맞힌 비율은 실제 숫자 `t`와 비교합니다.", "빈칸은 `argmax()`와 `t`입니다."],
        "explain": "순도는 79%입니다. 그런데 숫자 1이 무리 두 개를 가져가고, 숫자 8은 자기 무리를 얻지 못했습니다. 숫자 8 174장 가운데 절반 넘게는 숫자 1과 8이 거의 반반(약 100장씩) 섞인 무리에 들어갔는데, 그 무리의 다수결이 아슬아슬하게 1에게 돌아갔습니다. 나머지 8도 50장 남짓이 9 무리에 섞였습니다. 8은 획이 많아 여러 숫자와 두루 닮았기 때문입니다. 무리 번호를 그대로 숫자로 여기면(무리 0 = 숫자 0) 순도가 엉터리로 나옵니다.",
        "wrong": ['name_of = {}\nfor c in range(10):\n    counts = np.bincount(t[km.labels_ == c], minlength=10)\n    name_of[c] = c\npred_digit = np.array([name_of[c] for c in km.labels_])\npurity = round(float((pred_digit == t).mean()), 3)\norphan = sorted(set(range(10)) - set(name_of.values()))\n'],
    },
    {
        "concept": """\
---
## 🔹 PCA로 줄인 뒤 묶기
64칸 가운데 실제로 정보를 담은 방향은 그보다 적습니다. PCA로 퍼짐의 90%만 남기면 칸 수가 크게 줄고, 군집이 빨라지며, 잡음 방향이 빠집니다. 다만 2개까지 줄이면 그림으로 보기엔 좋아도 숫자를 가를 정보가 모자랍니다.

```python
from sklearn.decomposition import PCA
p90 = PCA(n_components=0.9).fit(D)
p90.n_components_          # 90%에 필요한 개수
D90 = p90.transform(D)
```""",
        "title": "줄여서 묶기",
        "level": "중",
        "prompt": "- 퍼짐의 90%를 남기는 PCA `p90`을 학습하고, 필요한 주성분 수를 `n90`에 저장하시오. (빈칸 1개)\n- 줄인 `D90`과 2개만 남긴 `D2`로 각각 `KMeans`(무리 10개, `n_init=10`, `random_state=2`)를 돌려 ARI를 소수 셋째 자리까지 `ari_90`, `ari_2`에 저장하시오. (빈칸 1개)",
        **mk('from sklearn.decomposition import PCA\n\np90 = PCA(n_components=«0.9»).fit(D)\nn90 = int(p90.n_components_)\nD90 = p90.transform(D)\nD2 = PCA(n_components=2).fit_transform(D)\nari_90 = round(float(adjusted_rand_score(t, KMeans(n_clusters=10, n_init=10, random_state=2).fit_predict(«D90»))), 3)\nari_2 = round(float(adjusted_rand_score(t, KMeans(n_clusters=10, n_init=10, random_state=2).fit_predict(D2))), 3)\n'),
        "check": """\
check("90%에 필요한 주성분 수", n90, 21)
check("ARI(90%)", ari_90, 0.67)
check("ARI(2개)", ari_2, 0.388)""",
        "hints": ["0~1 사이 비율을 주면 그만큼 남기는 개수를 골라 줍니다. 묶을 때는 줄인 배열을 씁니다.", "빈칸은 `0.9`와 `D90`입니다."],
        "explain": "64칸을 21칸으로 줄여도 ARI는 0.67로 거의 그대로입니다(조금 오르기까지 합니다). 버린 43칸은 숫자를 가르는 데 거의 쓸모가 없었다는 뜻입니다. 2칸까지 줄이면 0.39로 크게 떨어집니다. 2차원 그림이 보기 좋다고 그 공간에서 묶으면 안 되는 이유입니다.",
        "wrong": ['from sklearn.decomposition import PCA\n\np90 = PCA(n_components=0.9).fit(D)\nn90 = int(p90.n_components_)\nD90 = p90.transform(D)\nD2 = PCA(n_components=2).fit_transform(D)\nari_90 = round(float(adjusted_rand_score(t, KMeans(n_clusters=10, n_init=10, random_state=2).fit_predict(D2))), 3)\nari_2 = round(float(adjusted_rand_score(t, KMeans(n_clusters=10, n_init=10, random_state=2).fit_predict(D2))), 3)\n'],
    },
    {
        "concept": """\
---
## 🔹 무리 중심을 그림으로
`km.cluster_centers_`의 한 행은 그 무리에 속한 장들의 **평균 그림**(64칸)입니다. 8×8로 접어 그리면 무리가 '어떤 숫자의 평균 얼굴'인지 눈으로 확인할 수 있습니다. 제목에는 3번 문제의 다수결 이름을 답니다.

```python
ax.imshow(km.cluster_centers_[c].reshape(8, 8), cmap="gray_r")
ax.set_title(str(name_of[c]))
```""",
        "title": "평균 얼굴",
        "level": "하",
        "prompt": "- 2행 5열 그림(`fig5`, `axes5`)의 c번째 칸에 무리 c의 중심을 8×8 회색조로 그리시오. (빈칸 1개)\n- 제목은 그 무리의 다수결 이름(`name_of[c]`)으로 다시오. (빈칸 1개)",
        **mk('import matplotlib.pyplot as plt\n\nfig5, axes5 = plt.subplots(2, 5, figsize=(6, 3))\nfor c, ax in enumerate(axes5.ravel()):\n    ax.imshow(km.«cluster_centers_»[c].reshape(8, 8), cmap="gray_r")\n    ax.set_title(str(«name_of[c]»))\n    ax.axis("off")\n'),
        "check": """\
check("그림 칸 수", len(fig5.axes), 10)
check("제목(정렬)", sorted(ax.get_title() for ax in fig5.axes), ['0', '1', '1', '2', '3', '4', '5', '6', '7', '9'])
check("가장 밝은 중심 칸(반올림)", round(float(max(ax.images[0].get_array().max() for ax in fig5.axes)), 1), 15.1)""",
        "hints": ["중심 배열은 `cluster_centers_`, 제목은 무리 번호가 아니라 다수결 이름입니다.", "빈칸은 `cluster_centers_`와 `name_of[c]`입니다."],
        "explain": "평균 얼굴은 흐릿하지만 0, 7, 6처럼 또렷한 숫자가 보입니다. 제목에 1이 두 번 나옵니다. 그중 하나는 1과 8이 반반 섞인 무리라, 평균 얼굴이 1도 8도 아닌 흐릿한 세로 막대로 보입니다. 8만의 평균 얼굴은 어디에도 없습니다. 제목에 무리 번호 `c`를 쓰면 0~9가 한 번씩 나와 마치 모든 숫자를 찾은 것처럼 보입니다.",
        "wrong": ['import matplotlib.pyplot as plt\n\nfig5, axes5 = plt.subplots(2, 5, figsize=(6, 3))\nfor c, ax in enumerate(axes5.ravel()):\n    ax.imshow(km.cluster_centers_[c].reshape(8, 8), cmap="gray_r")\n    ax.set_title(str(c))\n    ax.axis("off")\n'],
    },
]
