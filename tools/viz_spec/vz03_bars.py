"""시각화 트랙 3: 막대 그래프 (창작 문제, 가상 자료)"""
import re

import numpy as np
import pandas as pd

SLUG = "vz03_bars"
TITLE = "3. 막대 그래프"
PACKAGES = ["numpy", "pandas", "matplotlib"]
INTRO = """\
**목표:** 범주별 값을 `ax.bar`·`ax.barh`로 그리고, 정렬해서 순위가 보이게 합니다. 두 해를 나란히 놓는 묶음 막대(x 위치 옮기기, `width`), 부분을 쌓는 누적 막대(`bottom=`), 막대 끝의 숫자(`ax.bar_label`)까지 다룹니다. 그린 막대는 `ax.patches`에서 높이와 위치를 읽어 확인합니다.
**유형:** 시각화 트랙 · **도구:** numpy, pandas, matplotlib
**진행 방식:**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 직접 작성` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다.

> 채점은 그림을 눈으로 보지 않고 `ax.patches`(막대 사각형들)의 높이·너비·위치와 `ax.texts`(막대 위 글자)를 읽어서 합니다. 그림 속 글자는 영어로 씁니다.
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
    rng = np.random.default_rng(9303)
    clubs = ["band", "chess", "coding", "dance", "film", "hiking", "photo", "robotics"]
    y2025 = rng.integers(18, 60, len(clubs))
    change = np.array([4, -6, 15, 2, -3, 9, -8, 12]) + rng.integers(-2, 3, len(clubs))
    y2026 = y2025 + change
    freshmen = np.round(y2026 * rng.uniform(0.25, 0.55, len(clubs))).astype(int)
    pd.DataFrame(
        {"club": clubs, "y2025": y2025, "y2026": y2026, "freshmen": freshmen}
    ).to_csv(outdir / "club_members.csv", index=False, encoding="utf-8")


DATA_DESC = "제공된 데이터(club_members.csv)는 어느 대학 동아리 8곳의 회원 수(가상)이다. `club`(동아리 이름), `y2025`·`y2026`(해마다 3월 기준 회원 수), `freshmen`(2026년 회원 중 신입생 수) 열이 있다."
HEAD = 'import matplotlib.pyplot as plt\nimport pandas as pd\n\nclubs = pd.read_csv("data/club_members.csv")\n'

P1 = HEAD + '\nfig1, ax1 = plt.subplots(figsize=(8, 3.5))\nax1.«bar»(clubs["club"], clubs["«y2026»"])\nax1.set_title("Members in 2026")\nax1.set_ylabel("«members»")\n'
P2 = HEAD + '\nranked = clubs.sort_values("y2026", ascending=«True»)\n\nfig2, ax2 = plt.subplots()\nax2.«barh»(ranked["club"], ranked["y2026"])\nax2.set_xlabel("members")\n\nlargest = ranked["club"].iloc[«-1»]\n'
P3 = HEAD + 'import numpy as np\n\nx = np.arange(len(clubs))\nwidth = «0.4»\n\nfig3, ax3 = plt.subplots(figsize=(9, 3.5))\nax3.bar(x «-» width / 2, clubs["y2025"], width, label="2025")\nax3.bar(x «+» width / 2, clubs["y2026"], width, label="2026")\nax3.«set_xticks»(x, clubs["club"])\nax3.legend()\n'
P4 = HEAD + '\nothers = clubs["y2026"] - clubs["freshmen"]\n\nfig4, ax4 = plt.subplots(figsize=(8, 3.5))\nax4.bar(clubs["club"], clubs["freshmen"], label="freshmen")\nax4.bar(clubs["club"], «others», «bottom»=clubs["«freshmen»"], label="others")\nax4.legend()\n\ntop_of_bars = [float(p.get_y() + p.get_height()) for p in ax4.patches[«8»:]]\n'
P5_SOL = 'import matplotlib.pyplot as plt\nimport pandas as pd\n\nclubs = pd.read_csv("data/club_members.csv")\nclubs["growth"] = clubs["y2026"] - clubs["y2025"]\nby_growth = clubs.sort_values("growth", ascending=False)\n\nfig5, ax5 = plt.subplots(figsize=(8, 3.5))\nbars = ax5.bar(by_growth["club"], by_growth["growth"])\nax5.bar_label(bars, fmt="%+d")\nax5.axhline(0, color="black", linewidth=0.8)\nax5.set_title("Change in members, 2025 to 2026")\n'

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 막대 그래프: 범주마다 값 하나
선 그래프는 '이어지는 흐름', 막대 그래프는 **떨어진 범주끼리의 크기 비교**에 씁니다. 동아리 이름처럼 순서가 없는 범주는 점을 선으로 이을 이유가 없습니다.

```python
fig, ax = plt.subplots()
ax.bar(["a", "b", "c"], [3, 5, 2])   # x: 범주 이름, height: 막대 높이
len(ax.patches)                      # 3  (막대 하나가 사각형 하나)
ax.patches[1].get_height()           # 5.0
```
막대는 **길이로 비교**하는 그림이라 세로축이 0에서 시작해야 합니다. `ax.bar`는 자동으로 0부터 그립니다.

`ax.hist`(다음 수업)와 헷갈리기 쉽습니다. `bar`는 **이미 정해진 값**을 높이로 그리고, `hist`는 **값들을 구간으로 세어서** 높이를 만듭니다.""",
        "title": "동아리 회원 수",
        "level": "하",
        "prompt": DATA_DESC + "\n- `ax1`에 동아리별 2026년 회원 수(`y2026`) 막대 그래프를 그리시오. (빈칸 2개)\n- y축 이름을 `\"members\"`로 다시오. (빈칸 1개)",
        **_mk(P1),
        "wrong": _wrong(P1, 'ax1.bar(clubs["club"], clubs["y2026"])', 'ax1.hist(clubs["y2026"])'),
        "check": 'check("막대 개수", len(ax1.patches), 8)\ncheck("막대 높이", [float(p.get_height()) for p in ax1.patches], [22.0, 49.0, 71.0, 44.0, 55.0, 69.0, 50.0, 67.0])\ncheck("눈금 이름", [t.get_text() for t in ax1.get_xticklabels()], ["band", "chess", "coding", "dance", "film", "hiking", "photo", "robotics"])\ncheck("y축 이름", ax1.get_ylabel(), "members")\n',
        "explain": "막대 8개의 높이가 그대로 회원 수입니다. `ax1.hist(clubs[\"y2026\"])`도 오류 없이 막대를 그리지만, 그것은 '회원 수가 어느 구간인 동아리가 몇 곳인가'를 센 그림이라 막대가 10개이고 동아리 이름도 없습니다. 둘 다 사각형이 늘어선 모양이라 눈으로는 헷갈리기 쉬우니, 높이가 '값'인지 '개수'인지를 먼저 따지세요.",
        "hints": [
            "범주별 값을 그리는 `ax`의 메서드, 2026년 회원 수 열 이름, y축 이름 글자입니다.",
            "빈칸은 차례로 `bar`, `y2026`, `members`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 정렬하고 가로 막대로: `sort_values`, `barh`
범주에 정해진 순서가 없으면 **값 크기 순서로 정렬**해서 그리는 것이 읽는 사람에게 친절합니다. 알파벳 순서로 두면 '몇 등인가'를 막대 길이를 하나하나 비교해서 알아내야 합니다.

범주 이름이 길거나 개수가 많으면 가로 막대 `ax.barh(y, width)`가 편합니다. 이름을 눕히지 않고 읽을 수 있기 때문입니다.

```python
s = df.sort_values("v", ascending=True)
ax.barh(s["name"], s["v"])
ax.patches[0].get_width()     # 가로 막대의 길이는 height가 아니라 width
```
`barh`는 **첫 행을 맨 아래**에 놓고 위로 쌓습니다. 그래서 가장 큰 값이 **맨 위**에 오게 하려면 *오름차순*으로 정렬해 큰 값이 마지막 행이 되게 해야 합니다.""",
        "title": "순위가 보이는 가로 막대",
        "level": "하",
        "prompt": DATA_DESC + "\n- `y2026`을 기준으로 정렬해 `ranked`에 저장하되, 가로 막대로 그렸을 때 **가장 큰 동아리가 맨 위**에 오게 하시오. (빈칸 1개)\n- `ax2`에 가로 막대 그래프를 그리시오. (빈칸 1개)\n- `ranked`에서 회원이 가장 많은 동아리 이름을 `largest`에 저장하시오. (빈칸 1개)",
        **_mk(P2),
        "wrong": _wrong(P2, "ascending=True", "ascending=False"),
        "check": 'check("막대 개수", len(ax2.patches), 8)\ncheck("맨 아래 막대 길이", float(ax2.patches[0].get_width()), 22.0)\ncheck("맨 위 막대 길이", float(ax2.patches[-1].get_width()), 71.0)\ncheck("가장 큰 동아리", largest, "coding")\n',
        "explain": "`barh`는 첫 행을 아래에 두므로 오름차순으로 정렬해야 큰 동아리가 맨 위에 옵니다. 순위표는 보통 1등을 위에 두니까 `ascending=False`가 맞을 것 같지만, 그렇게 하면 가로 막대에서는 1등이 맨 아래로 갑니다. 그러면 `iloc[-1]`도 가장 작은 동아리를 가리키게 되어 이름까지 틀립니다. 정렬 방향은 '그림에서 어디에 놓이는가'로 정하세요.",
        "hints": [
            "`barh`는 첫 행을 맨 아래에 그립니다. 큰 값이 마지막 행이 되려면 어느 방향으로 정렬할까요? 마지막 행은 `iloc`에 어떤 번호를 주면 될까요?",
            "빈칸은 차례로 `True`, `barh`, `-1`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 묶음 막대: x 위치를 옮겨 나란히
두 해의 값을 같은 범주 옆에 나란히 놓으려면, 범주 이름 대신 **숫자 위치** `x = 0, 1, 2, ...`를 쓰고 막대를 반 칸씩 좌우로 옮깁니다.

```python
x = np.arange(3)          # 0, 1, 2
w = 0.4                   # 막대 너비 (범주 한 칸의 너비는 1)
ax.bar(x - w / 2, a, w)   # 왼쪽 막대: 가운데가 x - 0.2
ax.bar(x + w / 2, b, w)   # 오른쪽 막대: 가운데가 x + 0.2
ax.set_xticks(x, ["p", "q", "r"])   # 눈금 위치와 이름을 함께
```
`ax.bar`는 기본으로 막대의 **가운데**를 x에 맞춥니다. 사각형 객체 `p`에서 `p.get_x()`는 막대의 **왼쪽 끝**, `p.get_width()`는 너비입니다. 너비 두 개의 합(0.8)이 1보다 작아야 이웃 범주 사이에 틈이 생겨 묶음이 구분됩니다.""",
        "title": "2025년과 2026년 나란히",
        "level": "중",
        "prompt": DATA_DESC + "\n- 막대 너비를 0.4로 정하고, 2025년 막대는 왼쪽, 2026년 막대는 오른쪽으로 반 칸씩 옮겨 `ax3`에 그리시오. (빈칸 3개)\n- x축 눈금을 `x` 위치에 동아리 이름으로 다시오. (빈칸 1개)",
        **_mk(P3),
        "wrong": _wrong(P3, 'ax3.bar(x + width / 2, clubs["y2026"]', 'ax3.bar(x - width / 2, clubs["y2026"]'),
        "check": 'check("막대 개수", len(ax3.patches), 16)\ncheck("2025 첫 막대 왼쪽 끝", round(float(ax3.patches[0].get_x()), 2), -0.4)\ncheck("2026 첫 막대 왼쪽 끝", round(float(ax3.patches[8].get_x()), 2), 0.0)\ncheck("막대 너비", round(float(ax3.patches[8].get_width()), 2), 0.4)\ncheck("눈금 위치", [float(v) for v in ax3.get_xticks()], [0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0])\ncheck("눈금 이름", [t.get_text() for t in ax3.get_xticklabels()][:3], ["band", "chess", "coding"])\n',
        "explain": "첫 범주(x=0)에서 2025년 막대는 -0.4~0.0, 2026년 막대는 0.0~0.4를 차지해 눈금 양옆에 나란히 섭니다. 첫 줄을 복사해 둘째 줄을 만들면서 `-`를 `+`로 고치지 않으면, 2026년 막대가 2025년 막대 위에 그대로 덮여 막대가 8개만 보입니다. 패치는 16개인데 그림에는 8개가 보이는 상황이라 `get_x()`로 위치를 확인해야 잡힙니다.",
        "hints": [
            "너비 숫자, 왼쪽으로 옮기는 부호, 오른쪽으로 옮기는 부호, 그리고 눈금 위치와 이름을 함께 정하는 메서드입니다.",
            "빈칸은 차례로 `0.4`, `-`, `+`, `set_xticks`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 누적 막대: `bottom=`으로 쌓기
전체를 이루는 부분(신입생 + 나머지 회원)을 한 막대 안에 보여 주려면, 두 번째 막대를 첫 번째 막대 **위에서 시작**하게 합니다.

```python
ax.bar(names, part1, label="part1")
ax.bar(names, part2, bottom=part1, label="part2")   # part1 위에 쌓음
p = ax.patches[3]
p.get_y(), p.get_height()    # 아래 끝, 높이 → 위 끝은 둘을 더한 값
```
`bottom`을 빼먹으면 두 번째 막대도 0에서 시작해 첫 번째 막대와 **겹칩니다.** 겹친 그림은 '두 값 중 큰 쪽'만 보여서 전체 크기가 틀리게 읽힙니다.

누적 막대는 **전체 크기**와 **맨 아래 부분**은 비교하기 쉽지만, 위에 얹힌 부분은 시작점이 막대마다 달라 비교하기 어렵다는 점도 알아 두세요.""",
        "title": "신입생과 나머지 회원 쌓기",
        "level": "중",
        "prompt": DATA_DESC + "\n- `ax4`에 동아리별 `freshmen` 막대를 그리고, 그 위에 나머지 회원 수(`others`) 막대를 쌓으시오. (빈칸 3개)\n- 두 번째로 그린 막대 8개(`ax4.patches`의 9번째부터)의 위 끝 높이를 `top_of_bars`에 모으시오. (빈칸 1개)",
        **_mk(P4),
        "wrong": _wrong(P4, ', bottom=clubs["freshmen"]', ""),
        "check": 'check("막대 개수", len(ax4.patches), 16)\ncheck("쌓은 막대의 아래 끝", [float(p.get_y()) for p in ax4.patches[8:11]], [11.0, 14.0, 18.0])\ncheck("막대 위 끝 = 2026년 회원 수", top_of_bars, [22.0, 49.0, 71.0, 44.0, 55.0, 69.0, 50.0, 67.0])\ncheck("범례", [t.get_text() for t in ax4.get_legend().get_texts()], ["freshmen", "others"])\n',
        "explain": "`bottom=clubs[\"freshmen\"]`로 두 번째 막대가 신입생 막대 위에서 시작하므로, 막대 꼭대기가 2026년 전체 회원 수와 같아집니다. `bottom`을 빼면 오류 없이 그려지지만 두 막대가 0에서 함께 시작해 겹치고, 꼭대기는 '나머지 회원 수'일 뿐 전체가 아닙니다. 색이 두 가지로 보여 쌓인 것처럼 착각하기 쉬우니 위 끝 값을 직접 확인하세요.",
        "hints": [
            "두 번째 막대의 높이는 나머지 회원 수, 시작 높이를 정하는 인자 이름, 그 인자에 줄 열 이름, 두 번째 묶음이 시작하는 패치 번호(0부터 셈)입니다.",
            "빈칸은 차례로 `others`, `bottom`, `freshmen`, `8`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 막대 끝에 숫자: `bar_label`
막대 길이만으로는 정확한 값을 읽기 어렵습니다. `ax.bar`가 돌려주는 막대 묶음을 `ax.bar_label`에 주면 막대 끝마다 값이 적힙니다.

```python
bars = ax.bar(names, values)
ax.bar_label(bars)                 # 막대 끝에 값
ax.bar_label(bars, fmt="%+d")      # +5, -3 처럼 부호를 붙인 정수
[t.get_text() for t in ax.texts]   # 적힌 글자들
```
증가·감소처럼 **0을 기준으로 위아래로 갈리는 값**은 큰 것부터 정렬하고 `axhline(0)`으로 기준선을 그으면, 늘어난 동아리와 줄어든 동아리가 한눈에 나뉩니다.""",
        "title": "회원 증감 순위",
        "level": "상",
        "prompt": DATA_DESC + "\n- `clubs`에 `growth = y2026 - y2025` 열을 만들고, `growth`가 **큰 것부터** 정렬해 `by_growth`에 저장하시오.\n- 가로 8, 세로 3.5인치 그림판 `fig5, ax5`에 동아리별 `growth` 막대를 그리고, 반환값을 `bars`에 저장하시오.\n- `bar_label`로 막대 끝에 부호가 붙은 정수(`fmt=\"%+d\"`)를 적으시오.\n- y=0에 검은 가로선(굵기 0.8)을 긋고, 제목 `\"Change in members, 2025 to 2026\"`을 다시오.",
        "stub": "import matplotlib.pyplot as plt\nimport pandas as pd\n\n# 직접 작성\n",
        "solution": P5_SOL,
        "wrong": P5_SOL.replace('sort_values("growth", ascending=False)', 'sort_values("growth")'),
        "check": 'check("막대 개수", len(ax5.patches), 8)\ncheck("막대 높이(큰 것부터)", [float(p.get_height()) for p in ax5.patches], [14.0, 13.0, 10.0, 3.0, 2.0, -1.0, -7.0, -8.0])\ncheck("막대 글자", [t.get_text() for t in ax5.texts], ["+14", "+13", "+10", "+3", "+2", "-1", "-7", "-8"])\ncheck("첫 막대 동아리", ax5.get_xticklabels()[0].get_text(), "coding")\ncheck("제목", ax5.get_title(), "Change in members, 2025 to 2026")\n',
        "explain": "큰 것부터 정렬했으므로 왼쪽에는 많이 늘어난 동아리, 오른쪽 끝에는 줄어든 동아리가 0선 아래로 내려갑니다. `sort_values(\"growth\")`만 쓰면 기본이 오름차순이라 순서가 거꾸로 되는데, 그림 모양은 그럴듯해 실수를 알아차리기 어렵습니다. `fmt=\"%+d\"`는 늘어난 값에도 `+`를 붙여 증감이라는 뜻을 글자로도 분명히 합니다.",
        "hints": [
            "`clubs[\"growth\"] = clubs[\"y2026\"] - clubs[\"y2025\"]`, `sort_values(\"growth\", ascending=False)`, `bars = ax5.bar(...)`, `ax5.bar_label(bars, fmt=\"%+d\")`, `ax5.axhline(0, ...)`.",
            "`by_growth = clubs.sort_values(\"growth\", ascending=False)`, `fig5, ax5 = plt.subplots(figsize=(8, 3.5))`, `bars = ax5.bar(by_growth[\"club\"], by_growth[\"growth\"])`, `ax5.bar_label(bars, fmt=\"%+d\")`, `ax5.axhline(0, color=\"black\", linewidth=0.8)`, `ax5.set_title(\"Change in members, 2025 to 2026\")`",
        ],
    },
]
