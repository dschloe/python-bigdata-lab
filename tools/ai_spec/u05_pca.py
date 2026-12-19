"""군집 5: PCA로 칸을 줄여 한눈에 보기 (scikit-learn 와인 데이터)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _aidata import ML_NOTE, mk  # noqa: E402

SLUG = "u05_pca"
TITLE = "5. PCA: 칸을 줄여 한눈에 보기"
INTRO = f"""\
**목표:** 13개 칸을 가진 와인 데이터를 주성분 분석(PCA)으로 두세 칸에 요약합니다. 주성분이 데이터의 퍼짐을 얼마나 설명하는지 읽고, 2차원 그림으로 그리고, 주성분이 어느 원래 칸으로 이루어졌는지 해석합니다.
{ML_NOTE}

**예상 시간:** 35분 · 처음 한 번 scikit-learn·scipy·pandas·matplotlib 약 27MB를 받아요(그다음부터는 브라우저에 저장돼 빨라요)"""

HEAD = 'import numpy as np\nimport pandas as pd\nfrom sklearn.datasets import load_wine\nfrom sklearn.decomposition import PCA\nfrom sklearn.preprocessing import StandardScaler\n\nX, y = load_wine(return_X_y=True, as_frame=True)\n'
DESC = "scikit-learn에 들어 있는 와인 데이터(`load_wine`)를 쓴다. 이탈리아 한 지역의 와인 178병을 화학 분석한 13개 칸(알코올, 산도, 색의 진하기, 프롤린 등)과, 포도 품종 3가지(`y`, 0·1·2)가 있다. PCA는 `y`를 쓰지 않는다."

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 PCA: 가장 많이 퍼진 방향 찾기
점들이 길쭉한 타원처럼 퍼져 있다고 해 봅시다. 가장 길게 퍼진 방향으로 새 축(제1주성분)을 놓고, 그와 직각인 방향 중 가장 많이 퍼진 쪽에 두 번째 축을 놓습니다. 이렇게 '퍼짐(분산)이 큰 순서'로 축을 다시 세우는 것이 **주성분 분석(PCA)**입니다.

```
  y │     · ·  ╱ PC1 (가장 길게 퍼진 방향)
    │   · ·· ╱·
    │  ·· ╱ ·       PC2는 PC1과 직각
    │ · ╱··
    └───────── x
```
앞쪽 몇 개 축만 남기면, 퍼짐 대부분을 유지한 채 칸 수를 줄일 수 있습니다. `explained_variance_ratio_`는 축마다 전체 퍼짐의 몇 %를 맡았는지 알려 줍니다.

⚠️ PCA는 '퍼짐'을 보므로, 단위가 큰 칸(프롤린은 수백~천대)이 있으면 그 칸 방향이 곧 제1주성분이 되어 버립니다.""",
        "title": "표준화 없이 PCA",
        "level": "하",
        "prompt": DESC
        + "\n- 표준화하지 **않은** `X`로 `PCA()`를 학습해 `pca_raw`에 저장하시오. (빈칸 1개)\n- 제1주성분이 설명하는 비율을 소수 셋째 자리까지 `r1_raw`에 저장하시오. (빈칸 1개)\n- 분산이 가장 큰 원래 칸 이름을 `big_col`에 저장하시오.",
        **mk(HEAD + 'pca_raw = PCA().«fit»(X)\nr1_raw = round(float(pca_raw.«explained_variance_ratio_»[0]), 3)\nbig_col = X.var().idxmax()\n'),
        "check": """\
check("제1주성분 비율(표준화 없음)", r1_raw, 0.998)
check("분산이 가장 큰 칸", big_col, 'proline')""",
        "hints": ["학습은 `fit`, 비율 속성 이름은 `explained_variance_ratio_`입니다.", "빈칸은 `fit`과 `explained_variance_ratio_`입니다."],
        "explain": "제1주성분 하나가 퍼짐의 99.8%를 설명합니다. 대단해 보이지만, 사실은 프롤린 한 칸의 분산(약 10만)이 다른 칸들을 압도해서 생긴 일입니다. 다른 칸은 마그네슘(약 200)을 빼면 모두 12 이하이고, 그중 절반 넘게는 1 안팎입니다. 이 PCA는 '프롤린 축'을 찾았을 뿐입니다. `explained_variance_`(비율이 아닌 분산 자체)를 쓰면 10만 가까운 큰 숫자(99,201.8)가 나옵니다.",
        "wrong": [HEAD + 'pca_raw = PCA().fit(X)\nr1_raw = round(float(pca_raw.explained_variance_[0]), 3)\nbig_col = X.var().idxmax()\n'],
    },
    {
        "concept": """\
---
## 🔹 표준화한 뒤 PCA, 몇 개 남길까
표준화하면 13칸이 모두 분산 1로 같은 발언권을 갖습니다. 이제 주성분은 '여러 칸이 함께 움직이는 방향'을 찾습니다.

몇 개를 남길지는 **누적 설명 비율**로 정합니다. 예를 들어 80%를 넘는 첫 지점까지 남깁니다.

```python
ratio = pca.explained_variance_ratio_
np.cumsum(ratio)          # [0.36, 0.55, 0.67, ...]
```
`PCA(n_components=0.8)`처럼 0~1 사이 수를 주면 scikit-learn이 그 비율을 넘는 최소 개수를 알아서 고릅니다.""",
        "title": "누적 설명 비율",
        "level": "중",
        "prompt": "- `X`를 표준화한 `Z`로 `PCA()`를 학습해 `pca`에 저장하시오.\n- 처음 세 주성분의 설명 비율을 소수 셋째 자리까지 `r3`에 담으시오.\n- 누적 비율이 처음으로 0.8 이상이 되는 주성분 **개수**를 `n80`에 저장하시오. (빈칸 2개)",
        **mk('Z = StandardScaler().fit_transform(X)\npca = PCA().fit(Z)\nratio = pca.explained_variance_ratio_\nr3 = [round(float(v), 3) for v in ratio[:3]]\ncum = np.«cumsum»(ratio)\nn80 = int(np.argmax(cum >= 0.8)) «+ 1»\n'),
        "check": """\
check("처음 세 비율", r3, [0.362, 0.192, 0.111])
check("80%에 필요한 개수", n80, 5)
check("PCA(0.8)과 같은가", PCA(n_components=0.8).fit(Z).n_components_, n80)""",
        "hints": ["누적 합 함수는 `np.cumsum`입니다. `argmax`는 0부터 센 위치를 주므로 '개수'로 바꾸려면 1을 더합니다.", "빈칸은 `cumsum`과 `+ 1`입니다."],
        "explain": "표준화 뒤 제1주성분은 36%, 둘째는 19%, 셋째는 11%를 맡습니다. 다섯 개면 80%를 넘습니다. 13칸을 5칸으로 줄여도 퍼짐의 80%가 남는다는 뜻입니다. `argmax`의 결과(4)를 그대로 쓰면 '위치'를 '개수'로 착각한 것입니다.",
        "wrong": ['Z = StandardScaler().fit_transform(X)\npca = PCA().fit(Z)\nratio = pca.explained_variance_ratio_\nr3 = [round(float(v), 3) for v in ratio[:3]]\ncum = np.cumsum(ratio)\nn80 = int(np.argmax(cum >= 0.8))\n'],
    },
    {
        "concept": """\
---
## 🔹 13칸을 평면 하나에
처음 두 주성분만 남겨 점을 찍으면, 13차원 데이터를 평면으로 내려다볼 수 있습니다. PCA는 품종(`y`)을 보지 않았지만, 색을 품종으로 칠해 보면 품종끼리 모여 있는지 확인할 수 있습니다.

```python
P = PCA(n_components=2).fit_transform(Z)    # (178, 2)
ax.scatter(P[:, 0], P[:, 1], c=y)
```
⚠️ 주성분 축의 **방향(부호)**은 정해져 있지 않습니다. 같은 데이터라도 프로그램에 따라 그림이 좌우로 뒤집힐 수 있지만, 점들의 배치는 같습니다.""",
        "title": "2차원 지도",
        "level": "중",
        "prompt": "- 표준화한 `Z`를 주성분 2개로 줄인 `P`를 만드시오. (빈칸 1개)\n- `ax3`에 `P`의 두 열을 x, y로, 품종 `y`를 색으로 찍으시오. (빈칸 1개)\n- 축 이름은 `PC1`, `PC2`로 다시오.",
        **mk('import matplotlib.pyplot as plt\n\nP = PCA(n_components=«2»).fit_transform(Z)\nfig3, ax3 = plt.subplots()\nax3.scatter(P[:, 0], P[:, 1], c=«y», s=15)\nax3.set_xlabel("PC1")\nax3.set_ylabel("PC2")\n'),
        "check": """\
check("P의 모양", P.shape, (178, 2))
check("PC1 점수의 표준편차", round(float(P[:, 0].std()), 3), 2.169)
check("점 개수", len(ax3.collections[0].get_offsets()), 178)
check("색 종류", len(np.unique(ax3.collections[0].get_array())), 3)""",
        "hints": ["남길 주성분 수와, 색 칸에 줄 품종 번호입니다.", "빈칸은 `2`와 `y`입니다."],
        "explain": "세 품종이 평면 위에서 거의 겹치지 않는 세 덩어리로 나뉩니다. 정답을 보지 않고 찾은 두 축만으로 품종 차이가 드러난다는 뜻입니다. PC1 점수의 표준편차 2.17은 √(13 × 0.362)와 같습니다(표준화된 13칸 분산 합의 36%).",
        "wrong": ['import matplotlib.pyplot as plt\n\nP = PCA(n_components=2).fit_transform(X)\nfig3, ax3 = plt.subplots()\nax3.scatter(P[:, 0], P[:, 1], c=y, s=15)\nax3.set_xlabel("PC1")\nax3.set_ylabel("PC2")\n'],
    },
    {
        "concept": """\
---
## 🔹 주성분은 원래 칸의 섞음
주성분 하나는 원래 13칸에 가중치를 곱해 더한 것입니다.

> PC1 = 0.42 × 플라바노이드 + 0.39 × 총 페놀 + … − 0.30 × 비플라바노이드 페놀 …

이 가중치(**적재량**, loading)가 `pca.components_`의 **행**에 들어 있습니다. `components_[0]`이 PC1의 가중치 13개입니다. 절댓값이 큰 칸일수록 그 주성분을 크게 움직이는 칸이라, 주성분에 이름을 붙이는 단서가 됩니다.

```python
load1 = pd.Series(pca.components_[0], index=X.columns)
load1.abs().sort_values(ascending=False)
```""",
        "title": "PC1은 무엇인가",
        "level": "상",
        "prompt": "- 2번 문제의 `pca`에서 PC1의 적재량을 칸 이름이 붙은 시리즈 `load1`로 만드시오. (빈칸 1개)\n- 절댓값이 큰 칸 3개의 이름을 큰 순서로 `top3`에 담으시오. (빈칸 1개)",
        **mk('load1 = pd.Series(pca.components_«[0]», index=X.columns)\ntop3 = load1.«abs()».sort_values(ascending=False).head(3).index.tolist()\n'),
        "check": """\
check("적재량 제곱합", round(float((load1 ** 2).sum()), 3), 1.0)
check("top3", top3, ['flavanoids', 'total_phenols', 'od280/od315_of_diluted_wines'])""",
        "hints": ["PC1은 `components_`의 첫 번째 **행**이고, 크기만 보려면 절댓값을 씌웁니다.", "빈칸은 `[0]`과 `abs()`입니다."],
        "explain": "PC1을 움직이는 칸은 플라바노이드·총 페놀·OD280(페놀류 흡광도)입니다. 모두 페놀 성분이라 PC1은 '페놀이 많은 와인인가' 축으로 읽을 수 있습니다. 적재량의 제곱합은 1입니다(길이 1인 방향). `components_[:, 0]`처럼 **열**을 꺼내면 '알코올 칸이 각 주성분에 주는 가중치'라는 전혀 다른 숫자가 됩니다.",
        "wrong": ['load1 = pd.Series(pca.components_[:, 0], index=X.columns)\ntop3 = load1.abs().sort_values(ascending=False).head(3).index.tolist()\n'],
    },
    {
        "concept": """\
---
## 🔹 줄였다 되살리기: 얼마나 잃었나
k개 주성분으로 줄인 점수를 `inverse_transform`으로 원래 13칸 공간에 되돌릴 수 있습니다. 버린 주성분 방향의 정보는 사라졌으니 원래 값과 조금 다릅니다. 그 차이(복원 오차)로 '얼마나 잃었는지'를 잽니다.

```python
q = PCA(n_components=k).fit(Z)
R = q.inverse_transform(q.transform(Z))     # 줄였다 되살린 Z
((Z - R) ** 2).mean()                       # 칸당 평균 제곱 오차
```""",
        "title": "복원 오차",
        "level": "중",
        "prompt": "- 주성분 수 k `[1, 2, 5, 13]`마다 `Z`를 줄였다 되살려, 칸당 평균 제곱 오차를 소수 셋째 자리까지 `err`(사전, 키는 k)에 담으시오. (빈칸 2개)",
        **mk('err = {}\nfor k in [1, 2, 5, 13]:\n    q = PCA(n_components=k).fit(Z)\n    R = q.«inverse_transform»(q.transform(Z))\n    err[k] = round(float(((«Z» - R) ** 2).mean()), 3)\n'),
        "check": """\
check("k별 복원 오차", err, {1: 0.638, 2: 0.446, 5: 0.198, 13: 0.0})
check("1 − 누적 비율과 같은가", err[5], round(float(1 - cum[4]), 3))""",
        "hints": ["되돌리는 메서드는 `inverse_transform`, 비교 대상은 표준화한 원래 배열입니다.", "빈칸은 `inverse_transform`과 `Z`입니다."],
        "explain": "주성분 1개면 64%를 잃고, 5개면 20%, 13개 모두 쓰면 0입니다. 표준화한 데이터에서는 복원 오차가 정확히 '1 − 누적 설명 비율'과 같습니다. 설명 비율은 '남긴 퍼짐', 복원 오차는 '버린 퍼짐'이기 때문입니다. 표준화하지 않은 `X`와 비교하면 단위가 달라 숫자가 엉뚱해집니다.",
        "wrong": ['err = {}\nfor k in [1, 2, 5, 13]:\n    q = PCA(n_components=k).fit(Z)\n    R = q.inverse_transform(q.transform(Z))\n    err[k] = round(float(((X.values - R) ** 2).mean()), 3)\n'],
    },
]
