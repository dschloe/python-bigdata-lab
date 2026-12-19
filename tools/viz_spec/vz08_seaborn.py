"""시각화 트랙 8: seaborn 맛보기 (창작 문제, 가상 자료)"""
import re

import numpy as np
import pandas as pd

SLUG = "vz08_seaborn"
TITLE = "8. seaborn 맛보기"
PACKAGES = ["numpy", "pandas", "matplotlib", "seaborn"]
INTRO = """\
**목표:** seaborn이 matplotlib 위에 얹힌 '묶고 세고 평균 내 주는 층'이라는 것을 알고, 표(DataFrame)의 열 이름만으로 히스토그램(`histplot`), 막대(`barplot`), 상자 그림(`boxplot`), 색으로 나눈 산점도(`scatterplot`), 상관 히트맵(`heatmap`)을 그립니다. 그린 결과는 matplotlib의 Axes에서 그대로 읽어 확인합니다.
**유형:** 시각화 트랙 · **도구:** numpy, pandas, matplotlib, seaborn
**진행 방식:**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 직접 작성` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다.

> seaborn은 처음 실행할 때 브라우저가 따로 내려받으므로 첫 실행이 조금 느립니다. 모든 그림은 `fig, ax = plt.subplots()`로 만든 축을 `ax=`로 넘겨 그리고, 채점은 그 `ax`의 막대·점·글자를 읽어서 합니다. 그림 속 글자는 영어로 씁니다.
> 데이터는 직접 만든 **가상 자료**입니다.

**예상 시간:** 45분"""


def _mk(t):
    return {"solution": re.sub(r"«(.*?)»", r"\1", t), "stub": re.sub(r"«(.*?)»", "____", t)}


def _wrong(t, a, b):
    """정답 코드에서 한 곳을 바꾼 그럴듯한 오답."""
    s = re.sub(r"«(.*?)»", r"\1", t)
    assert a in s, a
    return s.replace(a, b, 1)


def generate(outdir):
    rng = np.random.default_rng(8408)
    n = 150
    mode = rng.choice(["subway", "bus", "walk", "subway", "bus"], n)
    dist = np.where(
        mode == "walk", rng.uniform(0.3, 2.5, n), np.where(mode == "bus", rng.gamma(2.2, 3.0, n) + 1, rng.gamma(2.5, 4.0, n) + 2)
    )
    speed = np.where(mode == "walk", 0.075, np.where(mode == "bus", 0.32, 0.55))  # km/분
    wait = np.where(mode == "walk", 0, np.where(mode == "bus", rng.exponential(7, n), rng.exponential(4, n) + 5))
    minutes = np.clip(dist / speed + wait + rng.normal(0, 3, n), 4, None)
    sleep = np.clip(7.4 - 0.018 * minutes + rng.normal(0, 0.6, n), 4, 9.5)
    score = np.clip(60 + 3.2 * sleep - 0.05 * minutes + rng.normal(0, 7, n), 0, 100)
    pd.DataFrame(
        {
            "mode": mode,
            "distance_km": dist.round(1),
            "minutes": minutes.round(0).astype(int),
            "sleep_h": sleep.round(1),
            "score": score.round(0).astype(int),
        }
    ).to_csv(outdir / "commute.csv", index=False, encoding="utf-8")


DATA_DESC = "제공된 데이터(commute.csv)는 가상의 대학 신입생 150명의 통학 조사이다. `mode`(통학 수단: `walk`, `bus`, `subway`), `distance_km`(집–학교 거리, km), `minutes`(편도 통학 시간, 분), `sleep_h`(평일 평균 수면 시간), `score`(1학기 중간고사 평균 점수) 열이 있다."
HEAD = 'import matplotlib.pyplot as plt\nimport pandas as pd\nimport seaborn as sns\n\ncommute = pd.read_csv("data/commute.csv")\n'
ORDER = 'order = ["walk", "bus", "subway"]\n'

P1 = HEAD + '\nfig1, ax1 = plt.subplots()\nsns.«histplot»(data=commute, x="«minutes»", «bins»=10, ax=«ax1»)\nax1.set_xlabel("minutes")\n'
P2 = HEAD + ORDER + '\nfig2, ax2 = plt.subplots()\nsns.histplot(data=commute, x="minutes", «hue»="mode", hue_order=«order», bins=10, ax=ax2)\n'
P3 = HEAD + ORDER + '\nfig3, ax3 = plt.subplots()\nsns.barplot(data=commute, x="mode", y="minutes", order=order,\n            estimator="«median»", errorbar=«None», ax=ax3)\nax3.set_ylabel("median minutes")\n\nmedians = commute.groupby("mode")["minutes"].«median»()\n'
P4 = HEAD + ORDER + '\nfig4, ax4 = plt.subplots()\nsns.«boxplot»(data=commute, x="«mode»", y="«minutes»", order=order, ax=ax4)\n\nq = commute.groupby("mode")["minutes"].quantile([0.25, 0.75]).unstack()\niqr = (q[0.75] - q[0.25])[order]\n'
P5 = HEAD + ORDER + '\nfig5, ax5 = plt.subplots()\nsns.scatterplot(data=commute, x="distance_km", y="minutes", «hue»="mode", hue_order=order, ax=ax5)\nax5.set_xlabel("distance (km)")\n'
P6_SOL = HEAD + '\ncorr = commute.corr(numeric_only=True)\n\nfig6, ax6 = plt.subplots(figsize=(5, 4))\nsns.heatmap(corr, annot=True, fmt=".2f", vmin=-1, vmax=1, cmap="coolwarm", ax=ax6)\nax6.set_title("Correlation")\n'

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 seaborn은 matplotlib 위의 한 층
seaborn은 그림을 새로 그리는 도구가 아니라, **matplotlib에 그릴 것을 대신 계산해 주는 층**입니다. 표와 열 이름을 받으면 묶고(group), 세고(count), 평균 내는(aggregate) 일을 seaborn이 하고, 실제 막대·점·선은 matplotlib의 Axes에 그립니다.

```python
import seaborn as sns
fig, ax = plt.subplots()
sns.histplot(data=df, x="height", bins=8, ax=ax)   # 구간 8개로 나눠 세고, 막대 8개를 ax에 그림
len(ax.patches)                                    # 8  (matplotlib 막대 객체)
sum(p.get_height() for p in ax.patches)            # 전체 행 수
```

규칙은 세 가지입니다. ① `data=`에 DataFrame, ② `x=`, `y=`에 **열 이름(문자열)**, ③ `ax=`에 그릴 칸. `ax=`를 빼도 '지금 선택된 칸'에 그려지지만, 칸이 여러 개면 엉뚱한 곳에 그려지므로 늘 넘겨 주는 습관을 들입니다. `bins=10`은 '구간 10개', 비슷한 이름의 `binwidth=10`은 '구간 폭 10'이라는 전혀 다른 뜻입니다.""",
        "title": "통학 시간 히스토그램",
        "level": "하",
        "prompt": DATA_DESC + "\n- `fig1, ax1`에 `minutes`의 히스토그램을 **구간 10개**로 그리시오. (빈칸 4개)",
        **_mk(P1),
        "wrong": _wrong(P1, "bins=10", "binwidth=10"),
        "check": 'check("막대 개수", len(ax1.patches), 10)\ncheck("막대 높이 합(학생 수)", int(sum(p.get_height() for p in ax1.patches)), 150)\ncheck("가장 높은 막대", int(max(p.get_height() for p in ax1.patches)), 32)\ncheck("x축 이름", ax1.get_xlabel(), "minutes")\n',
        "explain": "seaborn이 `minutes`의 최솟값~최댓값을 10구간으로 나눠 센 뒤, matplotlib 막대 10개(`ax1.patches`)를 그렸습니다. 높이를 다 더하면 150명입니다. `binwidth=10`으로 쓰면 오류 없이 '폭 10분짜리 구간'으로 나뉘어 막대 수가 범위에 따라 달라집니다. 두 인자는 이름이 비슷하지만 '몇 개로'와 '얼마 폭으로'의 차이입니다.",
        "hints": [
            "히스토그램 함수 이름, 그릴 열 이름, '구간 개수' 인자 이름, 그릴 칸 변수입니다.",
            "빈칸은 차례로 `histplot`, `minutes`, `bins`, `ax1`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 색으로 나누기: `hue`와 `hue_order`
`hue="열"`을 주면 seaborn이 그 열의 범주마다 **따로 세어** 색을 달리 그리고 범례도 붙입니다. matplotlib만으로는 `groupby` → 범주마다 `hist` → `label` → `legend`를 손으로 해야 하는 일입니다.

```python
sns.histplot(data=df, x="height", hue="team", hue_order=["A", "B"], bins=8, ax=ax)
len(ax.patches)                                          # 16 = 구간 8개 × 범주 2개
[t.get_text() for t in ax.get_legend().get_texts()]      # ['A', 'B']
```

`hue_order`를 주지 않으면 범주 순서가 **표에 처음 나온 순서**가 되어 데이터가 바뀔 때마다 색과 범례 순서가 바뀝니다. 걷기 → 버스 → 지하철처럼 의미 있는 순서가 있으면 직접 정해 줍니다. 구간 경계는 모든 범주가 함께 씁니다.""",
        "title": "통학 수단별로 색 나누기",
        "level": "하",
        "prompt": DATA_DESC + "\n- `ax2`에 `minutes` 히스토그램(구간 10개)을 그리되, `mode`별로 색을 나누고 범례 순서를 `order`(walk, bus, subway)로 정하시오. (빈칸 2개)",
        **_mk(P2),
        "wrong": _wrong(P2, ", hue_order=order", ""),
        "check": 'check("막대 개수(10구간 × 3수단)", len(ax2.patches), 30)\ncheck("범례 순서", [t.get_text() for t in ax2.get_legend().get_texts()], ["walk", "bus", "subway"])\ncheck("막대 높이 합", int(sum(p.get_height() for p in ax2.patches)), 150)\n',
        "explain": "`hue=\"mode\"`로 수단마다 따로 세어 막대가 10 × 3 = 30개 생겼고, `hue_order`로 범례가 walk, bus, subway 순서가 됐습니다. `hue_order`를 빼도 그림은 그려지지만 범례가 표에 처음 나온 순서(이 자료는 bus, subway, walk)를 따릅니다. 수단의 '느린 → 빠른' 같은 순서를 독자에게 보여 주고 싶다면 순서는 우연에 맡기지 않습니다.",
        "hints": [
            "색으로 나눌 열을 받는 인자 이름과, 범주 순서를 담은 변수입니다.",
            "빈칸은 차례로 `hue`, `order`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 묶어서 요약한 막대: `sns.barplot`의 `estimator`
`sns.barplot(x="범주 열", y="수치 열")`은 **범주마다 y를 하나의 값으로 요약**한 막대를 그립니다. 요약 방법은 `estimator`로 정하고, 기본값은 평균(`"mean"`)입니다.

```python
sns.barplot(data=df, x="team", y="score", estimator="mean", errorbar=None, ax=ax)
[p.get_height() for p in ax.patches]     # 팀별 평균 = df.groupby("team")["score"].mean()
```

기본으로는 막대 위에 신뢰구간 선(error bar)도 그리는데, 이것은 다시 뽑기(bootstrap)라는 난수 계산을 써서 실행할 때마다 조금씩 달라질 수 있습니다. 여기서는 `errorbar=None`으로 끕니다.

통학 시간처럼 **오른쪽으로 꼬리가 긴** 자료에서는 아주 먼 곳에서 오는 몇 명이 평균을 끌어올립니다. '보통 학생'의 시간을 보여 주려면 중앙값(`"median"`)이 더 정직한 요약입니다.""",
        "title": "수단별 통학 시간 중앙값",
        "level": "중",
        "prompt": DATA_DESC + "\n- `ax3`에 수단별(`order` 순서) 통학 시간의 **중앙값** 막대를 그리고, 오차 막대는 그리지 마시오. (빈칸 2개)\n- 같은 값을 pandas로 계산해 `medians`에 저장하시오. (빈칸 1개)",
        **_mk(P3),
        "wrong": _wrong(P3, 'estimator="median", ', ""),
        "check": 'check("막대 개수", len(ax3.patches), 3)\ncheck("막대 높이(walk, bus, subway)", [float(p.get_height()) for p in ax3.patches], [18.0, 25.0, 29.0])\ncheck("오차 막대 없음", len(ax3.lines), 0)\ncheck("pandas로 구한 bus 중앙값", float(medians["bus"]), 25.0)\n',
        "explain": "seaborn이 `groupby(\"mode\")[\"minutes\"].median()`과 같은 계산을 해서 막대 높이로 썼습니다. `estimator`를 빼면 기본값인 평균으로 요약되어, 오래 걸리는 몇 명 때문에 버스·지하철 막대가 중앙값보다 높아집니다(평균은 walk 18.2, bus 28.0, subway 31.3분). 같은 자료라도 무엇으로 요약하느냐에 따라 막대가 달라지므로, 축 이름에 'median'처럼 요약 방법을 적어 두는 것이 좋습니다.",
        "hints": [
            "중앙값을 뜻하는 문자열, 오차 막대를 끄는 값, 그리고 pandas에서 중앙값을 구하는 메서드입니다.",
            "빈칸은 차례로 `median`, `None`, `median`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 분포를 한 상자로: `sns.boxplot`
막대 하나는 값 하나(평균이나 중앙값)만 보여 줍니다. 상자 그림은 범주마다 **분포의 다섯 숫자**를 보여 줍니다.

- 상자의 아래·위 끝: 1사분위수(Q1, 하위 25%)와 3사분위수(Q3, 하위 75%). 상자 높이 = Q3 − Q1 = **IQR**(가운데 50%가 퍼진 폭)
- 상자 안의 선: 중앙값
- 수염: 상자에서 1.5 × IQR 안에 있는 가장 먼 값까지, 그 밖의 점은 따로 찍음(이상값 후보)

```python
sns.boxplot(data=df, x="team", y="score", order=["A", "B"], ax=ax)
ax.patches[0].get_path().vertices[:, 1].min()   # A 상자의 아래 끝 = A의 Q1
```

범주 열을 `x`, 수치 열을 `y`에 주면 세로 상자가 됩니다. 둘을 바꾸면 상자가 옆으로 눕습니다.""",
        "title": "수단별 통학 시간 상자 그림",
        "level": "중",
        "prompt": DATA_DESC + "\n- `ax4`에 가로축 `mode`(`order` 순서), 세로축 `minutes`의 **세로** 상자 그림을 그리시오. (빈칸 3개)\n- 수단별 IQR(Q3 − Q1)이 `iqr`에 계산되어 있다.",
        **_mk(P4),
        "wrong": _wrong(P4, 'x="mode", y="minutes"', 'x="minutes", y="mode"'),
        "check": 'check("상자 개수", len(ax4.patches), 3)\ncheck("상자 아래 끝(Q1)", [round(float(p.get_path().vertices[:, 1].min()), 2) for p in ax4.patches], [13.0, 17.0, 21.0])\ncheck("상자 위 끝(Q3)", [round(float(p.get_path().vertices[:, 1].max()), 2) for p in ax4.patches], [25.0, 39.0, 36.75])\ncheck("가로축 눈금 이름", [t.get_text() for t in ax4.get_xticklabels()], ["walk", "bus", "subway"])\ncheck("IQR이 가장 큰 수단", str(iqr.idxmax()), "bus")\n',
        "explain": "상자의 아래·위 끝이 pandas `quantile(0.25)`, `quantile(0.75)`와 같은 값입니다. 상자 높이를 보면 버스 통학생의 시간이 가장 넓게 퍼져 있습니다. `x`와 `y`를 바꾸면 오류 없이 누운 상자가 그려지는데, 그러면 세로축이 범주(0, 1, 2 위치)가 되어 상자의 위·아래 끝이 사분위수가 아니게 됩니다. 비교하려는 수치를 어느 축에 둘지 먼저 정하세요.",
        "hints": [
            "상자 그림 함수 이름, 가로축에 둘 범주 열, 세로축에 둘 수치 열입니다.",
            "빈칸은 차례로 `boxplot`, `mode`, `minutes`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 색으로 나눈 산점도: `sns.scatterplot`의 `hue`
산점도에 `hue="범주 열"`을 주면 범주마다 점 색이 달라지고 범례가 붙습니다. 점들은 matplotlib의 점 묶음 하나(`ax.collections[0]`)에 들어 있고, 점마다 색이 따로 저장됩니다.

```python
sns.scatterplot(data=df, x="h", y="w", hue="team", hue_order=["A", "B"], ax=ax)
pts = ax.collections[0]
len(pts.get_offsets())                     # 점 개수
len({tuple(c) for c in pts.get_facecolors()})   # 서로 다른 색 개수 = 2
```

비슷한 인자 `style="열"`은 색이 아니라 **점 모양**(●, ✕, ■)으로 범주를 나눕니다. 흑백 인쇄에는 도움이 되지만, 점이 많으면 모양 차이는 색보다 훨씬 덜 눈에 띕니다.""",
        "title": "거리와 시간, 수단별 색",
        "level": "중",
        "prompt": DATA_DESC + "\n- `ax5`에 가로축 `distance_km`, 세로축 `minutes`의 산점도를 그리되, `mode`별로 **점 색**을 나누고 범례 순서를 `order`로 정하시오. (빈칸 1개)",
        **_mk(P5),
        "wrong": _wrong(P5, 'hue="mode", hue_order=order', 'style="mode", style_order=order'),
        "check": 'check("점 개수", len(ax5.collections[0].get_offsets()), 150)\ncheck("서로 다른 점 색 개수", len({tuple(round(float(v), 3) for v in c) for c in ax5.collections[0].get_facecolors()}), 3)\ncheck("범례", [t.get_text() for t in ax5.get_legend().get_texts()], ["walk", "bus", "subway"])\ncheck("가장 먼 학생의 거리", float(ax5.collections[0].get_offsets()[:, 0].max()), 37.0)\n',
        "explain": "`hue`로 수단마다 색이 달라져, 걷는 학생은 왼쪽 아래 짧은 구간에, 지하철 학생은 멀지만 기울기가 완만한 띠에 모인다는 것이 보입니다. `style`로 쓰면 범례 이름은 같아도 점 색이 모두 같고 모양만 달라, 150개 점 사이에서 수단을 가려내기 어렵습니다. 범례만 보고 '나눠졌다'고 판단하지 말고 점 색이 실제로 몇 가지인지 확인하세요.",
        "hints": [
            "점 **색**으로 범주를 나누는 인자 이름입니다.",
            "빈칸은 `hue`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 상관계수 표를 색으로: `sns.heatmap`
`df.corr(numeric_only=True)`는 수치 열끼리의 상관계수(−1 ~ 1)를 정사각형 표로 줍니다(글자 열 `mode`는 빠집니다). `sns.heatmap`은 이 표의 칸마다 색을 칠하고, `annot=True`면 숫자도 적습니다.

```python
corr = df.corr(numeric_only=True)
sns.heatmap(corr, annot=True, fmt=".2f", vmin=-1, vmax=1, cmap="coolwarm", ax=ax)
[t.get_text() for t in ax.texts]       # 칸 숫자들 (왼쪽 위부터 한 줄씩)
ax.collections[0].get_clim()           # 색 범위 (-1.0, 1.0)
```

`vmin=-1, vmax=1`이 중요합니다. 지정하지 않으면 색 범위가 표 안의 최솟값~최댓값(대각선의 1 포함)으로 잡혀, 상관이 0에 가까운 칸이 '음의 상관'처럼 진한 색으로 칠해질 수 있습니다. −1 ~ 1로 고정하고 가운데가 흰색인 `coolwarm`을 쓰면 **색만 보고도 부호와 세기**를 읽을 수 있습니다.""",
        "title": "상관 히트맵",
        "level": "상",
        "prompt": DATA_DESC + "\n- 수치 열끼리의 상관계수 표를 `corr`에 저장하시오(글자 열은 제외).\n- 크기 (5, 4)인 `fig6, ax6`에 `corr`의 히트맵을 그리시오. 칸마다 소수 둘째 자리까지 숫자를 쓰고, 색 범위는 −1 ~ 1, 색 지도는 `\"coolwarm\"`으로 하시오.\n- 제목 `\"Correlation\"`을 다시오.",
        "stub": HEAD + "\n# 직접 작성\n",
        "solution": P6_SOL,
        "wrong": P6_SOL.replace("vmin=-1, vmax=1, ", ""),
        "check": 'check("상관 표 크기", tuple(corr.shape), (4, 4))\ncheck("칸 숫자 개수", len(ax6.texts), 16)\ncheck("distance_km–minutes 칸 숫자", ax6.texts[1].get_text(), "0.84")\ncheck("sleep_h–minutes 칸 숫자", ax6.texts[9].get_text(), "-0.23")\ncheck("색 범위", tuple(float(v) for v in ax6.collections[0].get_clim()), (-1.0, 1.0))\ncheck("제목", ax6.get_title(), "Correlation")\n',
        "explain": "히트맵의 16칸 중 거리와 통학 시간의 상관이 0.84로 가장 강하고, 통학 시간과 수면은 -0.23로 음의 상관입니다(오래 다닐수록 덜 잔다). `vmin`, `vmax`를 빼면 숫자는 그대로지만 색 범위가 표의 최솟값~1로 잡혀, 약한 음의 상관이 진한 파랑으로 칠해집니다. 숫자를 적더라도 독자는 색을 먼저 보므로, 상관 히트맵은 −1 ~ 1로 고정합니다.",
        "hints": [
            "`corr = commute.corr(numeric_only=True)`, `fig6, ax6 = plt.subplots(figsize=(5, 4))`, `sns.heatmap(corr, annot=True, fmt=\".2f\", ...)`에 색 범위 두 개와 `cmap`, `ax=ax6`.",
            "`sns.heatmap(corr, annot=True, fmt=\".2f\", vmin=-1, vmax=1, cmap=\"coolwarm\", ax=ax6)` 다음 `ax6.set_title(\"Correlation\")`",
        ],
    },
]
