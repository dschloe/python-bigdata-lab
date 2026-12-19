"""군집 1: K-평균으로 비슷한 회원끼리 묶기 (창작 문제, 가상 자료)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _aidata import ML_NOTE, mk, shoppers  # noqa: E402

SLUG = "u01_kmeans"
TITLE = "1. K-평균: 비슷한 회원끼리 묶기"
INTRO = f"""\
**목표:** 정답(y) 없이 데이터를 묶는 군집을 처음 해 봅니다. 거리가 단위에 휘둘린다는 것을 숫자로 확인하고, 표준화한 뒤 `KMeans`로 회원을 네 무리로 나눠 각 무리의 중심을 원래 단위로 읽습니다.
{ML_NOTE}

**예상 시간:** 30분 · 처음 한 번 scikit-learn·scipy·pandas·matplotlib 약 27MB를 받아요(그다음부터는 브라우저에 저장돼 빨라요)"""


def generate(outdir):
    shoppers(outdir)


DESC = "제공된 데이터(shoppers.csv)는 가상의 온라인 서점 회원 300명의 한 해 기록이다. `회원ID`, `구매횟수`(회), `평균금액`(천 원), `야간비율`(밤 10시 이후 주문 비율, 0~1), `할인사용률`(0~1)이 있다. **정답 칸은 없다.**"
HEAD = 'import numpy as np\nimport pandas as pd\n\nshop = pd.read_csv("data/shoppers.csv")\n'

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 군집: 정답 없이 묶기
분류와 회귀에는 맞힐 칸(y)이 있었습니다. **군집(clustering)**에는 y가 없습니다. 대신 "가까운 것끼리 한 무리"라는 생각 하나로 데이터를 나눕니다. 그래서 먼저 **가깝다**를 숫자로 정해야 합니다. 가장 흔한 것은 칸마다 차이를 제곱해 더하고 제곱근을 씌우는 **유클리드 거리**입니다.

```
회원 A: 구매 14회, 평균 5.0천 원       차이²: (14−22)² = 64
회원 B: 구매 22회, 평균 10.1천 원             (5.0−10.1)² = 26
                                       거리 = √(64 + 26 + …)
```
⚠️ 칸마다 단위가 다르면 숫자가 큰 칸이 거리를 독차지합니다. 비율 칸(0~1)의 차이는 제곱해도 1을 넘지 못하니, 거리에 거의 보태지 못합니다.""",
        "title": "거리는 단위에 휘둘린다",
        "level": "하",
        "prompt": DESC
        + "\n- `회원ID`를 뺀 네 칸을 `X`에 담으시오. (빈칸 1개)\n- 첫 두 회원(0번, 1번 행) 사이의 유클리드 거리를 소수 둘째 자리까지 `dist`에 저장하시오.\n- 그 거리의 제곱 가운데 `야간비율`과 `할인사용률` 두 칸이 차지하는 몫을 소수 넷째 자리까지 `share_rate`에 저장하시오. (빈칸 1개)",
        **mk(HEAD + 'X = shop.«drop(columns=["회원ID"])»\ndiff = X.iloc[0] - X.iloc[1]\ndist = round(float(np.sqrt((diff ** 2).sum())), 2)\nshare_rate = round(float((diff[«["야간비율", "할인사용률"]»] ** 2).sum() / (diff ** 2).sum()), 4)\n'),
        "check": """\
check("X의 모양", X.shape, (300, 4))
check("두 회원의 거리", dist, 9.5)
check("비율 두 칸의 몫", share_rate, 0.0028)""",
        "hints": ["표에서 칸을 빼는 메서드는 `drop(columns=[...])`이고, 칸 두 개를 고를 때는 목록을 씁니다.", "빈칸은 `drop(columns=[\"회원ID\"])`와 `[\"야간비율\", \"할인사용률\"]`입니다."],
        "explain": "두 회원은 밤 주문 비율이 0.68과 0.19로 전혀 다른데도, 비율 두 칸은 거리의 제곱에서 0.3%도 차지하지 못합니다. 거리는 거의 구매횟수와 평균금액의 차이로만 정해집니다. 이대로 묶으면 '야행성 회원' 같은 무리는 보이지 않습니다.",
        "wrong": [HEAD + 'X = shop.drop(columns=["회원ID"])\ndiff = X.iloc[0] - X.iloc[1]\ndist = round(float(np.sqrt((diff ** 2).sum())), 2)\nshare_rate = round(float((diff[["구매횟수", "평균금액"]] ** 2).sum() / (diff ** 2).sum()), 4)\n'],
    },
    {
        "concept": """\
---
## 🔹 표준화: 모든 칸을 같은 잣대로
칸마다 **(값 − 평균) ÷ 표준편차**로 바꾸면, 모든 칸이 평균 0, 표준편차 1이 됩니다. 이제 '1'은 어느 칸에서나 '평균에서 표준편차 하나만큼 떨어짐'이라 칸끼리 공평하게 거리를 보탭니다.

```python
from sklearn.preprocessing import StandardScaler
scaler = StandardScaler()
Z = scaler.fit_transform(X)     # numpy 배열 (300, 4)
```
분류·회귀에서는 학습용으로만 `fit`했지만, 군집은 평가용이 따로 없으니 전체로 `fit`합니다.""",
        "title": "표준화",
        "level": "하",
        "prompt": "- `StandardScaler`로 `X`를 표준화한 배열 `Z`를 만드시오. (빈칸 1개)\n- 표준화한 공간에서 0번·1번 회원의 거리를 소수 둘째 자리까지 `dist_z`에, 비율 두 칸(3·4번째 열)의 몫을 소수 셋째 자리까지 `share_z`에 저장하시오. (빈칸 1개)",
        **mk('from sklearn.preprocessing import StandardScaler\n\nscaler = StandardScaler()\nZ = scaler.«fit_transform»(X)\ndz = Z[0] - Z[1]\ndist_z = round(float(np.sqrt((dz ** 2).sum())), 2)\nshare_z = round(float((dz[«2:»] ** 2).sum() / (dz ** 2).sum()), 3)\n'),
        "check": """\
check("Z 칸별 평균(반올림)", np.round(Z.mean(axis=0), 6).tolist(), [0.0, 0.0, -0.0, -0.0])
check("Z 칸별 표준편차(반올림)", np.round(Z.std(axis=0), 6).tolist(), [1.0, 1.0, 1.0, 1.0])
check("표준화 뒤 거리", dist_z, 2.26)
check("비율 두 칸의 몫", share_z, 0.709)""",
        "hints": ["학습과 변환을 한 번에 하는 메서드는 `fit_transform`입니다. 넘파이 배열에서 3·4번째 열은 2번 칸부터 끝까지입니다.", "빈칸은 `fit_transform`과 `2:`입니다."],
        "explain": "표준화 뒤에는 비율 두 칸이 거리 제곱의 71%를 차지합니다. 밤 주문 비율의 큰 차이가 이제야 거리에 제대로 반영됩니다. 칸별 평균은 0, 표준편차는 1로 맞춰졌습니다.",
        "wrong": ['from sklearn.preprocessing import StandardScaler\n\nscaler = StandardScaler()\nZ = scaler.fit_transform(X)\ndz = Z[0] - Z[1]\ndist_z = round(float(np.sqrt((dz ** 2).sum())), 2)\nshare_z = round(float((dz[:2] ** 2).sum() / (dz ** 2).sum()), 3)\n'],
    },
    {
        "concept": """\
---
## 🔹 K-평균: 중심 잡기 ↔ 가까운 중심에 붙기
K-평균은 무리 수 k를 정해 주면 두 단계를 번갈아 합니다.

```
① 중심 k개를 놓는다            ★     ★
② 점마다 가장 가까운 중심에 붙는다   ·· ★ ··   ··★·
③ 무리마다 점들의 평균으로 중심을 옮긴다
④ ②③을 더 바뀌지 않을 때까지 반복
```
처음 중심을 어디 놓느냐에 따라 결과가 달라질 수 있어 `n_init=10`(열 번 시작해 가장 좋은 것), `random_state`(같은 결과 재현)를 줍니다.

```python
from sklearn.cluster import KMeans
km = KMeans(n_clusters=4, n_init=10, random_state=0).fit(Z)
km.labels_            # 회원마다 0~3 무리 번호
np.bincount(km.labels_)   # 무리별 인원
```
⚠️ 무리 번호 0~3은 이름일 뿐 순서가 없습니다. 다시 돌리면 번호가 바뀔 수 있어, 인원은 **정렬**해서 비교합니다.""",
        "title": "네 무리로 나누기",
        "level": "중",
        "prompt": "- 표준화한 `Z`로 `KMeans`(무리 4개, `n_init=10`, `random_state=0`) 모델 `km`을 학습하시오. (빈칸 2개)\n- 무리별 인원을 작은 것부터 정렬한 목록을 `sizes`에 저장하시오.\n- 무리 번호를 `shop`의 새 칸 `군집`에 넣으시오.",
        **mk('from sklearn.cluster import KMeans\n\nkm = KMeans(n_clusters=«4», n_init=10, random_state=0).fit(«Z»)\nsizes = sorted(np.bincount(km.labels_).tolist())\nshop["군집"] = km.labels_\n'),
        "check": """\
check("무리별 인원(정렬)", sizes, [50, 80, 80, 90])
check("군집 칸 값의 종류", sorted(shop["군집"].unique().tolist()), [0, 1, 2, 3])""",
        "hints": ["무리 수는 4, 학습에는 표준화한 배열을 씁니다.", "빈칸은 `4`와 `Z`입니다."],
        "explain": "50·80·80·90명의 네 무리가 나옵니다. 표준화하지 않은 `X`로 묶으면 79·85·86처럼 경계가 흐려집니다. 평균금액이 거리를 독차지해 '밤 주문' 차이로 갈라야 할 회원을 섞어 버리기 때문입니다.",
        "wrong": ['from sklearn.cluster import KMeans\n\nkm = KMeans(n_clusters=4, n_init=10, random_state=0).fit(X)\nsizes = sorted(np.bincount(km.labels_).tolist())\nshop["군집"] = km.labels_\n'],
    },
    {
        "concept": """\
---
## 🔹 중심을 원래 단위로 읽기
`km.cluster_centers_`는 표준화된 공간의 좌표라 "평균금액 2.1"처럼 읽기 어렵습니다. 표준화를 거꾸로 돌리면(`inverse_transform`) 원래 단위로 돌아옵니다.

```python
centers = pd.DataFrame(scaler.inverse_transform(km.cluster_centers_), columns=X.columns)
```
같은 일을 `shop.groupby("군집").mean()`으로도 할 수 있습니다(무리 안 회원들의 평균 = 중심). 중심표를 보고 무리마다 이름을 붙여 보는 것이 군집 분석의 진짜 목적입니다.""",
        "title": "무리에 이름 붙이기",
        "level": "중",
        "prompt": "- 무리 중심을 원래 단위로 되돌린 표 `centers`를 만드시오(칸 이름은 `X`와 같게). (빈칸 1개)\n- 평균금액이 가장 큰 무리의 평균금액을 소수 첫째 자리까지 `big_spend`에, 야간비율이 가장 큰 무리의 야간비율을 소수 둘째 자리까지 `night`에 저장하시오. (빈칸 1개)\n- 새 회원 (구매 5회, 평균 16천 원, 야간 0.1, 할인 0.65)이 속하는 무리의 평균 할인사용률을 소수 둘째 자리까지 `new_disc`에 저장하시오.",
        **mk('centers = pd.DataFrame(scaler.«inverse_transform»(km.cluster_centers_), columns=X.columns)\nbig_spend = round(float(centers["평균금액"].«max()»), 1)\nnight = round(float(centers["야간비율"].max()), 2)\nnew = pd.DataFrame([[5, 16, 0.1, 0.65]], columns=X.columns)\nnew_label = int(km.predict(scaler.transform(new))[0])\nnew_disc = round(float(centers.loc[new_label, "할인사용률"]), 2)\n'),
        "check": """\
check("big_spend", big_spend, 75.1)
check("night", night, 0.74)
check("새 회원 무리의 할인사용률", new_disc, 0.6)""",
        "hints": ["표준화를 되돌리는 메서드는 `inverse_transform`, 칸의 가장 큰 값은 `max()`입니다.", "빈칸은 `inverse_transform`과 `max()`입니다."],
        "explain": "평균 7만5천 원을 쓰는 '큰손', 주문의 3/4이 밤인 '올빼미', 그리고 할인을 60% 넘게 쓰는 '할인 사냥꾼'이 보입니다. 새 회원은 할인 사냥꾼 무리로 들어갑니다. 새 회원도 **같은 scaler로 변환한 뒤** `predict`해야 합니다. `cluster_centers_`를 그대로 읽으면 평균금액이 2 남짓한 표준화 값이 나옵니다.",
        "wrong": ['centers = pd.DataFrame(km.cluster_centers_, columns=X.columns)\nbig_spend = round(float(centers["평균금액"].max()), 1)\nnight = round(float(centers["야간비율"].max()), 2)\nnew = pd.DataFrame([[5, 16, 0.1, 0.65]], columns=X.columns)\nnew_label = int(km.predict(scaler.transform(new))[0])\nnew_disc = round(float(centers.loc[new_label, "할인사용률"]), 2)\n'],
    },
    {
        "concept": """\
---
## 🔹 그림으로 확인하기
칸이 넷이라 한 번에 그릴 수는 없지만, 두 칸을 골라 무리 색으로 칠하면 묶음이 보입니다. 중심은 원래 단위로 되돌린 `centers`를 큰 ×로 겹칩니다.

```python
ax.scatter(shop["야간비율"], shop["평균금액"], c=shop["군집"], s=12)
ax.scatter(centers["야간비율"], centers["평균금액"], marker="x", s=150, color="black")
```
`c=`에 무리 번호를 주면 번호마다 다른 색이 칠해집니다.""",
        "title": "무리 지도",
        "level": "하",
        "prompt": "- `ax5`에 x=`야간비율`, y=`평균금액`으로 회원을 무리 색(`c=`)으로 찍으시오. (빈칸 1개)\n- 그 위에 무리 중심 4개를 원래 단위로 `marker=\"x\"`, 검은색으로 찍으시오. (빈칸 1개)\n- 축 이름은 `night`, `spend`로 다시오.",
        **mk('import matplotlib.pyplot as plt\n\nfig5, ax5 = plt.subplots()\nax5.scatter(shop["야간비율"], shop["평균금액"], c=«shop["군집"]», s=12)\nax5.scatter(«centers»["야간비율"], centers["평균금액"], marker="x", s=150, color="black")\nax5.set_xlabel("night")\nax5.set_ylabel("spend")\n'),
        "check": """\
check("점 무리 수", len(ax5.collections), 2)
check("회원 점 개수", len(ax5.collections[0].get_offsets()), 300)
check("중심 점 개수", len(ax5.collections[1].get_offsets()), 4)
check("중심의 가장 큰 y(반올림)", round(float(ax5.collections[1].get_offsets()[:, 1].max()), 1), 75.1)
check("회원 점의 색 종류", len(np.unique(ax5.collections[0].get_array())), 4)""",
        "hints": ["색 칸에는 무리 번호 칸을, 중심은 원래 단위의 중심표에서 꺼냅니다.", "빈칸은 `shop[\"군집\"]`과 `centers`입니다."],
        "explain": "오른쪽(밤 주문 비율 큼)에 올빼미 무리, 위쪽(평균금액 큼)에 큰손 무리가 따로 떨어져 있고, 중심 ×가 각 무리 한가운데에 놓입니다. `km.cluster_centers_`를 그대로 찍으면 표준화된 좌표(−1~2 정도)라 ×가 그림 맨 아래(평균금액 0 근처)에 깔리고, 일부는 야간비율이 음수이거나 1을 넘는, 회원이 있을 수 없는 자리에 찍힙니다.",
        "wrong": ['import matplotlib.pyplot as plt\n\nfig5, ax5 = plt.subplots()\nax5.scatter(shop["야간비율"], shop["평균금액"], c=shop["군집"], s=12)\nax5.scatter(km.cluster_centers_[:, 2], km.cluster_centers_[:, 1], marker="x", s=150, color="black")\nax5.set_xlabel("night")\nax5.set_ylabel("spend")\n'],
    },
]
