"""시각화 트랙 6: 여러 칸 배치 (창작 문제, 가상 자료)"""
import re

import numpy as np
import pandas as pd

SLUG = "vz06_layouts"
TITLE = "6. 여러 칸 배치"
PACKAGES = ["numpy", "pandas", "matplotlib"]
INTRO = """\
**목표:** `plt.subplots(행, 열)`로 한 종이에 여러 칸을 만들고, `axes[행, 열]`과 `axes.flat`으로 칸을 골라 그립니다. 칸끼리 축 눈금을 맞추는 `sharex`·`sharey`, 종이 전체 제목 `fig.suptitle`, 단위가 다른 두 양을 겹치는 `ax.twinx()`, 범주마다 같은 모양의 작은 그림을 늘어놓는 '작은 여러 그림(small multiples)'을 익힙니다.
**유형:** 시각화 트랙 · **도구:** numpy, pandas, matplotlib
**진행 방식:**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 직접 작성` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다.

> 채점은 그림을 눈으로 보지 않고 Figure와 각 Axes 객체에서 칸 개수·제목·선과 점·축 범위를 읽어서 합니다. 그림 속 글자는 영어로 씁니다.
> 데이터는 직접 만든 **가상 자료**입니다.

**예상 시간:** 40분"""


def _mk(t):
    return {"solution": re.sub(r"«(.*?)»", r"\1", t), "stub": re.sub(r"«(.*?)»", "____", t)}


def _wrong(t, a, b):
    """정답 코드에서 한 곳을 바꾼 그럴듯한 오답."""
    s = re.sub(r"«(.*?)»", r"\1", t)
    assert a in s, a
    return s.replace(a, b, 1)


def generate(outdir):
    rng = np.random.default_rng(6206)
    month = np.arange(1, 13)
    base_temp = 12 + 13.5 * np.sin((month - 4.2) / 12 * 2 * np.pi)
    stores = {"North": (-1.5, 300), "South": (1.5, 520), "East": (0.0, 410), "West": (-0.5, 220)}
    rows = []
    for name, (dt, base) in stores.items():
        temp = base_temp + dt + rng.normal(0, 0.7, 12)
        cups = base * (1 + 0.045 * temp) + rng.normal(0, base * 0.05, 12)
        for m, t, c in zip(month, temp, cups):
            rows.append({"month": int(m), "store": name, "temp": round(float(t), 1), "cups": int(round(float(c)))})
    pd.DataFrame(rows).to_csv(outdir / "iced_drinks.csv", index=False, encoding="utf-8")


DATA_DESC = "제공된 데이터(iced_drinks.csv)는 가상의 카페 체인 네 지점(`North`, `South`, `East`, `West`)의 1년 기록이다. 한 줄이 '한 지점의 한 달'이며 `month`(1~12), `store`(지점), `temp`(그 지역 월평균 기온, ℃), `cups`(그 달 아이스 음료 하루 평균 판매 잔 수) 열이 있다."
HEAD = 'import matplotlib.pyplot as plt\nimport pandas as pd\n\nsales = pd.read_csv("data/iced_drinks.csv")\n'

P1 = HEAD + 'north = sales[sales["store"] == "North"]\n\nfig1, axes1 = plt.subplots(«2», «2», figsize=(8, 6))\naxes1[0, 0].plot(north["month"], north["cups"])\naxes1[0, 0].set_title("cups")\naxes1[«0», «1»].plot(north["month"], north["temp"])\naxes1[0, 1].set_title("temp")\naxes1[1, 0].bar(north["month"], north["cups"])\naxes1[1, 0].set_title("cups (bar)")\naxes1[1, 1].scatter(north["temp"], north["cups"])\naxes1[1, 1].set_title("temp vs cups")\n'
P2 = HEAD + 'stores = ["North", "South", "East", "West"]\n\nfig2, axes2 = plt.subplots(2, 2, figsize=(8, 6))\nfor ax, store in zip(axes2.«flat», stores):\n    part = sales[sales["store"] == store]\n    «ax».plot(part["month"], part["cups"])\n    ax.set_title(«store»)\n'
P3 = HEAD + 'north = sales[sales["store"] == "North"]\nsouth = sales[sales["store"] == "South"]\n\nfig3, axes3 = plt.subplots(1, 2, figsize=(9, 3.5), «sharey»=True)\naxes3[0].plot(north["month"], north["cups"])\naxes3[0].set_title("North")\naxes3[1].plot(south["month"], south["cups"])\naxes3[1].set_title("South")\naxes3[0].set_ylabel("cups per day")\nfig3.«suptitle»("Iced drinks: North vs South")\n'
P4 = HEAD + 'north = sales[sales["store"] == "North"]\n\nfig4, ax4 = plt.subplots()\nax4.plot(north["month"], north["temp"], color="tab:red")\nax4.set_ylabel("temp (C)")\nax4b = ax4.«twinx»()\nax4b.plot(north["month"], north["«cups»"], color="tab:blue")\nax4b.«set_ylabel»("cups per day")\nax4.set_xlabel("month")\n'
P5_SOL = HEAD + '\nfig5, axes5 = plt.subplots(1, 4, figsize=(12, 3), sharey=True)\nfor ax, (store, part) in zip(axes5, sales.groupby("store")):\n    ax.scatter(part["temp"], part["cups"])\n    ax.set_title(store)\n    ax.set_xlabel("temp (C)")\naxes5[0].set_ylabel("cups per day")\nfig5.suptitle("Cups vs temperature by store")\n'

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 한 종이에 칸 여러 개: `plt.subplots(행, 열)`
`plt.subplots()`에 숫자 두 개를 주면 종이(Figure) 한 장에 좌표축(Axes)이 바둑판처럼 놓입니다. 이때 돌려받는 둘째 값은 Axes 하나가 아니라 **Axes들이 들어 있는 2차원 numpy 배열**입니다.

```python
fig, axes = plt.subplots(2, 3)   # 2행 3열 = 칸 6개
axes.shape                       # (2, 3)
axes[1, 0]                       # 둘째 줄, 첫째 칸 (0부터 셉니다)
len(fig.axes)                    # 6
```

번호는 **(행, 열)** 순서이고 0부터 셉니다. 그래서 '오른쪽 위 칸'은 `axes[0, 1]`(0행 1열)이고, `axes[1, 0]`은 '왼쪽 아래 칸'입니다. 한 데이터를 여러 방식(선, 막대, 산점도)으로 나란히 놓으면 읽는 사람이 같은 숫자를 여러 각도에서 볼 수 있습니다.""",
        "title": "2×2 칸에 네 가지 그림",
        "level": "하",
        "prompt": DATA_DESC + "\n- 2행 2열 그림판 `fig1, axes1`을 만드시오. (빈칸 2개)\n- North 지점의 기온 선 그래프를 **오른쪽 위 칸**에 그리시오. (빈칸 2개) 나머지 칸은 이미 채워져 있다.",
        **_mk(P1),
        "wrong": _wrong(P1, "axes1[0, 1].plot(", "axes1[1, 0].plot("),
        "check": 'check("칸 배열의 모양", tuple(axes1.shape), (2, 2))\ncheck("칸 개수", len(fig1.axes), 4)\ncheck("오른쪽 위 칸의 선 개수", len(axes1[0, 1].lines), 1)\ncheck("오른쪽 위 칸의 가장 높은 기온", float(max(axes1[0, 1].lines[0].get_ydata())), 25.2)\ncheck("왼쪽 아래 칸의 선 개수", len(axes1[1, 0].lines), 0)\n',
        "explain": "`axes1[0, 1]`은 0행(위) 1열(오른쪽) 칸입니다. `axes1[1, 0]`으로 쓰면 기온 선이 왼쪽 아래 막대그래프 위에 겹쳐 그려지고, 'temp'라고 제목이 달린 칸은 비어 버립니다. 행과 열을 (x, y) 좌표처럼 '가로 먼저'로 생각하기 쉬운데, 배열 번호는 표처럼 **행(세로 위치) 먼저**입니다.",
        "hints": [
            "칸 배열은 (행, 열)로 고르고 0부터 셉니다. 오른쪽 위는 몇 행 몇 열일까요?",
            "빈칸은 차례로 `2`, `2`, `0`, `1`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 칸을 차례로 돌기: `axes.flat`과 `ax.plot` vs `plt.plot`
칸이 많으면 `for` 문으로 돕니다. 2차원 배열 `axes`를 그대로 돌면 '한 줄씩(행 배열)' 나오므로, 칸 하나씩 받으려면 납작하게 편 `axes.flat`을 씁니다(왼쪽 위 → 오른쪽 → 다음 줄 순서).

```python
fig, axes = plt.subplots(2, 2)
for ax, name in zip(axes.flat, ["a", "b", "c", "d"]):
    ax.set_title(name)      # 왼위 a, 오위 b, 왼아래 c, 오아래 d
```

반복문 안에서는 반드시 **그 칸의 `ax`** 에 그려야 합니다. `plt.plot(...)`은 '지금 선택된 칸'(보통 마지막에 만든 칸)에 그리므로, 네 번 불러도 선이 전부 오른쪽 아래 한 칸에 몰립니다. 칸이 여러 개일 때는 `plt.` 대신 `ax.`를 쓰는 습관이 안전합니다.""",
        "title": "지점별로 한 칸씩",
        "level": "하",
        "prompt": DATA_DESC + "\n- 2×2 칸을 `axes2.flat`으로 차례로 돌며, 각 칸에 `stores` 순서대로 그 지점의 월별 `cups` 선을 그리고 제목을 지점 이름으로 다시오. (빈칸 3개)",
        **_mk(P2),
        "wrong": _wrong(P2, "    ax.plot(", "    plt.plot("),
        "check": 'check("칸마다 선 개수", [len(a.lines) for a in axes2.flat], [1, 1, 1, 1])\ncheck("칸 제목", [a.get_title() for a in axes2.flat], ["North", "South", "East", "West"])\ncheck("오른쪽 위(South) 칸의 7월 판매", float(axes2[0, 1].lines[0].get_ydata()[6]), 1146.0)\n',
        "explain": "`axes2.flat`은 칸을 왼쪽 위부터 한 줄씩 꺼내 주고, `zip`이 지점 이름과 짝을 지어 줍니다. `plt.plot`으로 쓰면 오류 없이 돌지만 선 네 개가 모두 마지막 칸(오른쪽 아래)에 겹치고 나머지 세 칸은 제목만 있는 빈 칸이 됩니다. 제목은 `ax.set_title`로 제대로 붙어 있어서, 그림을 대충 보면 실수를 놓치기 쉽습니다.",
        "hints": [
            "2차원 배열을 칸 하나씩 꺼내는 속성, 그 칸에 그리는 변수, 제목으로 쓸 변수입니다.",
            "빈칸은 차례로 `flat`, `ax`, `store`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 같은 눈금으로 비교하기: `sharey`와 `fig.suptitle`
칸마다 matplotlib이 세로축 범위를 **따로** 자동으로 잡습니다. 그러면 하루 300~650잔을 파는 지점과 500~1,100잔을 파는 지점의 선이 비슷한 높이로 보여, 읽는 사람이 '두 지점이 비슷하다'고 오해합니다. `sharey=True`를 주면 모든 칸이 세로축 하나를 함께 씁니다(가로축은 `sharex=True`).

```python
fig, axes = plt.subplots(1, 2, sharey=True)
axes[0].get_ylim() == axes[1].get_ylim()               # True
axes[0].get_shared_y_axes().joined(axes[0], axes[1])   # True
fig.suptitle("Overall title")    # 칸 제목들 위에 붙는 종이 전체 제목
fig.get_suptitle()               # 'Overall title'
```

`ax.set_title`은 칸 하나의 제목, `fig.suptitle`은 종이 전체의 제목입니다. 세로축을 함께 쓰면 오른쪽 칸의 눈금 숫자는 생략되므로 `set_ylabel`은 왼쪽 칸에만 달면 됩니다.""",
        "title": "두 지점을 같은 눈금으로",
        "level": "중",
        "prompt": DATA_DESC + "\n- 1행 2열 그림판 `fig3, axes3`을 **세로축을 함께 쓰도록** 만드시오. (빈칸 1개)\n- 왼쪽에 North, 오른쪽에 South의 월별 `cups`가 그려져 있다. 종이 전체 제목 `\"Iced drinks: North vs South\"`를 다시오. (빈칸 1개)",
        **_mk(P3),
        "wrong": _wrong(P3, ", sharey=True)", ")"),
        "check": 'check("세로축 공유", bool(axes3[0].get_shared_y_axes().joined(axes3[0], axes3[1])), True)\ncheck("두 칸의 세로 범위가 같다", tuple(axes3[0].get_ylim()) == tuple(axes3[1].get_ylim()), True)\ncheck("전체 제목", fig3.get_suptitle(), "Iced drinks: North vs South")\ncheck("칸 제목", [a.get_title() for a in axes3], ["North", "South"])\n',
        "explain": "`sharey=True`로 두 칸이 같은 세로 눈금을 쓰니 South가 North보다 훨씬 많이 판다는 것이 높이 차이로 바로 보입니다. 빼먹어도 그림은 그려지지만, 칸마다 범위가 따로 잡혀 두 선이 비슷한 높이에서 오르내리는 것처럼 보입니다. 비교하려고 나란히 놓은 그림이라면 축을 맞추는 것이 기본입니다.",
        "hints": [
            "`plt.subplots`에 '세로축(y)을 함께 쓴다'는 키워드를 True로 주고, 종이(fig)에 붙이는 전체 제목 메서드를 씁니다.",
            "빈칸은 차례로 `sharey`, `suptitle`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 단위가 다른 두 양: `ax.twinx()`
기온(℃)과 판매량(잔)은 단위도 크기도 다릅니다. 한 축에 같이 그리면 기온 선(0~30)이 판매량 선(수백) 아래에 납작하게 깔립니다. `ax.twinx()`는 **가로축은 함께 쓰고 세로축만 오른쪽에 새로 단** Axes를 하나 더 만듭니다.

```python
fig, ax = plt.subplots()
ax.plot(x, y_celsius, color="tab:red")      # 왼쪽 세로축
ax2 = ax.twinx()                            # 오른쪽 세로축을 가진 새 칸
ax2.plot(x, y_count, color="tab:blue")
len(fig.axes)                               # 2
ax2.yaxis.get_label_position()              # 'right'
```

이름이 비슷한 `ax.twiny()`는 반대로 세로축을 함께 쓰고 **가로축을 위쪽에** 새로 답니다. 두 세로축을 쓴 그림은 어느 선이 어느 축인지 헷갈리기 쉬우므로, 선 색과 축 이름을 짝지어 주는 것이 좋습니다.""",
        "title": "기온과 판매량을 한 그림에",
        "level": "중",
        "prompt": DATA_DESC + "\n- North 지점의 월별 기온 선이 `ax4`(왼쪽 세로축)에 그려져 있다.\n- 가로축을 함께 쓰고 오른쪽에 세로축을 둔 `ax4b`를 만들고, 거기에 `cups` 선을 그린 뒤 세로축 이름 `\"cups per day\"`를 다시오. (빈칸 3개)",
        **_mk(P4),
        "wrong": _wrong(P4, "ax4.twinx()", "ax4.twiny()"),
        "check": 'check("Axes 개수", len(fig4.axes), 2)\ncheck("가로축 공유", bool(ax4.get_shared_x_axes().joined(ax4, ax4b)), True)\ncheck("ax4b 세로축 이름 위치", ax4b.yaxis.get_label_position(), "right")\ncheck("ax4b 세로축 이름", ax4b.get_ylabel(), "cups per day")\ncheck("ax4b 선의 가장 큰 값", float(max(ax4b.lines[0].get_ydata())), 649.0)\n',
        "explain": "`twinx`는 x를 함께 쓰는 쌍둥이 축이라 같은 달끼리 위아래가 맞고, 판매량은 오른쪽 눈금으로 읽습니다. `twiny`를 쓰면 오류는 없지만 세로축을 왼쪽 기온 축과 함께 쓰게 되어, 수백 잔짜리 판매량 때문에 세로 범위가 커지고 기온 선이 바닥에 깔립니다. 이름이 한 글자 차이라 헷갈리기 쉬우니 '**x를 공유하는 쌍둥이 = twinx**'로 외워 두세요.",
        "hints": [
            "가로축(x)을 공유하는 쌍둥이 축을 만드는 메서드, 그릴 열 이름, 세로축 이름을 다는 메서드입니다.",
            "빈칸은 차례로 `twinx`, `cups`, `set_ylabel`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 범주마다 같은 그림: 작은 여러 그림(small multiples)
범주가 여럿일 때 한 칸에 색만 바꿔 겹치면 점들이 뒤엉킵니다. 대신 **범주마다 같은 모양의 작은 칸**을 나란히 놓고 축을 맞추면, 읽는 사람은 칸끼리 위치만 비교하면 됩니다. 이것을 small multiples라고 부릅니다.

`df.groupby("열")`을 `for`로 돌면 `(범주 이름, 그 범주의 행들)` 짝이 **범주 이름의 정렬 순서**(문자열이면 알파벳순)로 나옵니다.

```python
for name, part in df.groupby("team"):    # ('A', A팀 행들), ('B', B팀 행들), ...
    print(name, len(part))
```

이것을 `zip(axes, df.groupby(...))`로 칸과 짝지으면 범주 수만큼 칸을 채우는 코드가 몇 줄로 끝납니다. 칸 수는 범주 수와 같게 만드세요(`zip`은 짧은 쪽에서 멈춥니다).""",
        "title": "지점별 기온–판매 산점도",
        "level": "상",
        "prompt": DATA_DESC + "\n- 1행 4열, 크기 (12, 3), **세로축을 함께 쓰는** 그림판 `fig5, axes5`를 만드시오.\n- `sales.groupby(\"store\")`를 돌며 칸마다 가로축 `temp`, 세로축 `cups`의 산점도(`scatter`)를 그리고, 칸 제목은 지점 이름, 가로축 이름은 `\"temp (C)\"`로 하시오.\n- 첫 칸에만 세로축 이름 `\"cups per day\"`를 달고, 전체 제목 `\"Cups vs temperature by store\"`를 다시오.",
        "stub": HEAD + "\n# 직접 작성\n",
        "solution": P5_SOL,
        "wrong": P5_SOL.replace('ax.scatter(part["temp"], part["cups"])', 'ax.scatter(part["cups"], part["temp"])'),
        "check": 'check("칸 개수", len(fig5.axes), 4)\ncheck("칸 제목(groupby 순서)", [a.get_title() for a in axes5], ["East", "North", "South", "West"])\ncheck("칸마다 점 개수", [len(a.collections[0].get_offsets()) for a in axes5], [12, 12, 12, 12])\ncheck("세로축 공유", bool(axes5[0].get_shared_y_axes().joined(axes5[0], axes5[3])), True)\ncheck("East 칸 점들의 가장 큰 x(기온)", float(axes5[0].collections[0].get_offsets()[:, 0].max()), 25.4)\ncheck("전체 제목", fig5.get_suptitle(), "Cups vs temperature by store")\n',
        "explain": "`groupby`는 지점 이름을 알파벳순(East, North, South, West)으로 내주므로 칸 제목도 그 순서입니다. 네 칸이 세로축을 함께 쓰니 '어느 지점이나 더울수록 많이 팔지만, 같은 기온에서 South가 가장 많이 판다'가 칸 높이로 읽힙니다. `scatter(cups, temp)`처럼 두 열을 바꾸면 그림은 그려지지만 가로축에 판매량이 놓여, 가로축 이름 'temp (C)'와 맞지 않는 그림이 됩니다.",
        "hints": [
            "`fig5, axes5 = plt.subplots(1, 4, figsize=(12, 3), sharey=True)` 다음 `for ax, (store, part) in zip(axes5, sales.groupby(\"store\")):` 안에서 `ax.scatter(...)`, `ax.set_title(store)`, `ax.set_xlabel(...)`.",
            "반복문 안: `ax.scatter(part[\"temp\"], part[\"cups\"])`, `ax.set_title(store)`, `ax.set_xlabel(\"temp (C)\")`. 반복문 밖: `axes5[0].set_ylabel(\"cups per day\")`, `fig5.suptitle(\"Cups vs temperature by store\")`",
        ],
    },
]
