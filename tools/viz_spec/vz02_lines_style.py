"""시각화 트랙 2: 선 그래프 다듬기 (창작 문제, 가상 자료)"""
import re

import numpy as np
import pandas as pd

SLUG = "vz02_lines_style"
TITLE = "2. 선 그래프 다듬기"
PACKAGES = ["numpy", "pandas", "matplotlib"]
INTRO = """\
**목표:** 선의 색(`color`)·모양(`linestyle`)·점 표시(`marker`)·굵기(`linewidth`)를 정하고, `label`과 `legend`로 이름을 붙입니다. 여러 선을 반복문으로 그리고, 그린 선의 스타일을 `get_color`·`get_linestyle`로 다시 읽어 확인합니다. 날짜를 가로축에 놓는 법도 익힙니다.
**유형:** 시각화 트랙 · **도구:** numpy, pandas, matplotlib
**진행 방식:**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 직접 작성` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다.

> 채점은 그림을 눈으로 보지 않고 `ax.lines`에 들어 있는 선 객체에서 색·선 모양·값을 꺼내 확인합니다. 그림 속 글자는 영어로 씁니다.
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
    rng = np.random.default_rng(9202)
    n = 28
    day = np.arange(1, n + 1)
    dates = pd.date_range("2026-03-02", periods=n, freq="D")
    weekend = (dates.dayofweek >= 5).astype(float)
    americano = 120 + 1.2 * day - 45 * weekend + rng.normal(0, 8, n)
    latte = 70 + 0.4 * day + 15 * weekend + rng.normal(0, 6, n)
    tea = 40 - 0.6 * day + 5 * weekend + rng.normal(0, 4, n)
    pd.DataFrame(
        {
            "date": dates.strftime("%Y-%m-%d"),
            "day": day,
            "americano": americano.round(0).astype(int),
            "latte": latte.round(0).astype(int),
            "tea": tea.round(0).astype(int),
        }
    ).to_csv(outdir / "cafe_daily.csv", index=False, encoding="utf-8")


DATA_DESC = "제공된 데이터(cafe_daily.csv)는 어느 학교 앞 카페의 2026년 3월 2일(월)부터 28일 동안의 하루 판매 잔 수(가상)이다. `date`(날짜 글자), `day`(1~28번째 날), `americano`·`latte`·`tea`(메뉴별 판매 잔 수) 열이 있다."
HEAD = 'import matplotlib.pyplot as plt\nimport pandas as pd\n\ncafe = pd.read_csv("data/cafe_daily.csv")\n'

P1 = HEAD + '\nfig1, ax1 = plt.subplots()\nax1.plot(\n    cafe["day"], cafe["americano"],\n    color="«tab:red»", linestyle="«--»", marker="«o»", linewidth=«2»,\n)\nax1.set_xlabel("day")\nax1.set_ylabel("cups")\n'
P2 = HEAD + '\nfig2, ax2 = plt.subplots()\nax2.plot(cafe["day"], cafe["americano"], label="«americano»")\nax2.plot(cafe["day"], cafe["«latte»"], label="latte")\nax2.«legend»(loc="«upper left»")\nax2.set_xlabel("day")\n'
P3 = HEAD + '\nmenus = ["americano", "latte", "tea"]\nstyles = ["-", "--", ":"]\n\nfig3, ax3 = plt.subplots()\nfor menu, ls in «zip»(menus, styles):\n    ax3.plot(cafe["day"], cafe[«menu»], linestyle=«ls», label=menu)\nax3.legend()\n\nn_lines = len(ax3.«lines»)\n'
P4 = HEAD + '\nfrom matplotlib.colors import to_hex\n\nfig4, ax4 = plt.subplots()\nax4.plot(cafe["day"], cafe["americano"], color="navy", label="americano")\nax4.plot(cafe["day"], cafe["latte"], color="#000080", linestyle="--", label="latte")\nax4.plot(cafe["day"], cafe["tea"], color="darkorange", linestyle="--", label="tea")\n\nnavy_lines = [ln.get_label() for ln in ax4.lines if «to_hex»(ln.«get_color»()) == to_hex("navy")]\ndashed_lines = [ln.get_label() for ln in ax4.lines if ln.«get_linestyle»() == "«--»"]\n'
P5_SOL = 'import matplotlib.pyplot as plt\nimport pandas as pd\n\ncafe = pd.read_csv("data/cafe_daily.csv", parse_dates=["date"])\ncafe["total"] = cafe["americano"] + cafe["latte"] + cafe["tea"]\nweekly = cafe["total"].rolling(7).mean()\n\nfig5, ax5 = plt.subplots(figsize=(9, 3.5))\nax5.plot(cafe["date"], cafe["total"], color="gray", marker=".", label="daily")\nax5.plot(cafe["date"], weekly, color="black", linewidth=2, label="7-day mean")\nax5.set_title("Total cups per day")\nax5.set_xlabel("date")\nax5.legend()\nfig5.autofmt_xdate()\n'

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 선의 네 가지 옷: 색·선 모양·점 표시·굵기
`ax.plot`에 키워드 인자를 주면 선의 모양을 정할 수 있습니다.

| 인자 | 뜻 | 예 |
|---|---|---|
| `color` | 색 | `"tab:blue"`, `"navy"`, `"#1f77b4"` |
| `linestyle` | 선 모양 | `"-"` 실선, `"--"` 파선, `":"` 점선, `"-."` 일점쇄선 |
| `marker` | 데이터 점 표시 | `"o"` 동그라미, `"s"` 네모, `"."` 작은 점 |
| `linewidth` | 굵기(포인트) | 기본 1.5 |

```python
ax.plot(x, y, color="tab:green", linestyle=":", marker="s", linewidth=1)
```
`"--"`(짧은 선 조각)과 `":"`(점)는 이름이 비슷해 자주 헷갈립니다. `marker`를 달면 **실제로 측정한 날이 어디인지** 보여 줄 수 있습니다. 선은 점 사이를 이어 줄 뿐이고, 점과 점 사이에는 측정값이 없다는 것을 읽는 사람에게 알려 주는 셈입니다.""",
        "title": "아메리카노 선 꾸미기",
        "level": "하",
        "prompt": DATA_DESC + "\n- `day`에 따른 `americano` 판매량을 `ax1`에 그리되, 색 `\"tab:red\"`, **파선**(`\"--\"`), 동그라미 점(`\"o\"`), 굵기 2로 그리시오. (빈칸 4개)",
        **_mk(P1),
        "wrong": _wrong(P1, 'linestyle="--"', 'linestyle=":"'),
        "check": 'check("선 개수", len(ax1.lines), 1)\ncheck("색", ax1.lines[0].get_color(), "tab:red")\ncheck("선 모양", ax1.lines[0].get_linestyle(), "--")\ncheck("점 표시", ax1.lines[0].get_marker(), "o")\ncheck("굵기", float(ax1.lines[0].get_linewidth()), 2.0)\n',
        "explain": "`\"--\"`는 짧은 선 조각이 이어진 파선, `\":\"`는 작은 점이 이어진 점선입니다. 둘 다 '실선이 아닌 선'이라 헷갈리기 쉬운데, `get_linestyle()`로 읽으면 바로 구분됩니다. 동그라미 점 28개가 보이므로 읽는 사람은 하루에 값 하나씩 기록했다는 것을 알 수 있습니다. 주말마다 선이 푹 꺼지는 모양도 점이 있어 더 또렷합니다.",
        "hints": [
            "색 이름은 `tab:`으로 시작하고, 파선은 하이픈 두 개, 동그라미 점은 영어 소문자 o, 굵기는 숫자입니다.",
            "빈칸은 차례로 `tab:red`, `--`, `o`, `2`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 범례: `label`과 `legend(loc=...)`
선마다 `label=`로 이름을 주고 `ax.legend()`를 부르면 범례 상자가 생깁니다. 범례의 순서는 **선을 그린 순서**와 같습니다.

```python
ax.plot(x, y1, label="A")
ax.plot(x, y2, label="B")
ax.legend(loc="lower right")     # 범례 위치를 직접 정함
```
`loc`를 주지 않으면 matplotlib이 선을 가장 덜 가리는 곳(`"best"`)을 고릅니다. 위치를 정해 주는 이유는 **가장 중요한 부분을 범례가 가리지 않게** 하기 위해서입니다. 쓸 수 있는 값은 `"upper left"`, `"upper right"`, `"lower left"`, `"lower right"`, `"center"` 등입니다.

> 이름표(`label`)는 선에 붙어 다니는 값입니다. 데이터와 이름표를 엇갈려 주면 그림은 멀쩡해도 범례가 거짓말을 합니다.""",
        "title": "두 메뉴와 범례",
        "level": "하",
        "prompt": DATA_DESC + "\n- `ax2`에 `americano` 선(이름 `\"americano\"`)과 `latte` 선(이름 `\"latte\"`)을 **이 순서로** 그리시오. (빈칸 2개)\n- 범례를 왼쪽 위(`\"upper left\"`)에 표시하시오. (빈칸 2개)",
        **_mk(P2),
        "wrong": _wrong(P2, 'cafe["americano"], label="americano")\nax2.plot(cafe["day"], cafe["latte"], label="latte")', 'cafe["americano"], label="latte")\nax2.plot(cafe["day"], cafe["latte"], label="americano")'),
        "check": 'check("선 개수", len(ax2.lines), 2)\ncheck("범례 글자", [t.get_text() for t in ax2.get_legend().get_texts()], ["americano", "latte"])\ncheck("첫 선 이름", ax2.lines[0].get_label(), "americano")\ncheck("latte 선의 첫 값", float(ax2.lines[1].get_ydata()[0]), 71.0)\n',
        "explain": "선 객체마다 `get_label()`로 자기 이름을 갖고 있어서, 범례 글자만이 아니라 '어느 선이 어느 이름인지'까지 확인할 수 있습니다. 이름을 엇갈려 주면 범례 글자 순서는 [latte, americano]가 되고, 판매량이 많은 위쪽 선을 latte라고 소개하는 잘못된 그림이 됩니다. 아메리카노가 아직 적게 팔리던 첫 주 위쪽은 비어 있어 범례를 두기 좋은 자리입니다.",
        "hints": [
            "첫 선의 이름표, 둘째 선에 쓸 열 이름, 범례를 켜는 메서드, 그리고 왼쪽 위를 뜻하는 위치 문자열입니다.",
            "빈칸은 차례로 `americano`, `latte`, `legend`, `upper left`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 여러 선을 반복문으로
열이 세 개, 열 개로 늘어나면 `plot`을 한 줄씩 쓰는 대신 반복문을 씁니다. 이름 목록과 스타일 목록을 `zip`으로 짝지어 돌면 됩니다.

```python
for name, ls in zip(["a", "b"], ["-", "--"]):
    ax.plot(df["x"], df[name], linestyle=ls, label=name)
```
여기서 중요한 것은 **그림판(`fig, ax = plt.subplots()`)을 반복문 바깥에서 한 번만** 만드는 것입니다. 반복문 안에서 만들면 돌 때마다 새 종이가 생겨, 마지막 `ax`에는 선이 하나만 남습니다.

색 대신 선 모양으로 구분해 두면 흑백으로 인쇄하거나 색을 잘 구분하지 못하는 사람이 볼 때도 세 선을 가릴 수 있습니다.""",
        "title": "세 메뉴를 한 번에",
        "level": "중",
        "prompt": DATA_DESC + "\n- `menus`와 `styles`를 짝지어 돌면서 `ax3`에 메뉴별 선을 그리시오. 선 모양은 `styles`의 값, 이름은 메뉴 이름으로 한다. (빈칸 3개)\n- `ax3`에 그려진 선의 개수를 `n_lines`에 저장하시오. (빈칸 1개)",
        **_mk(P3),
        "wrong": _wrong(P3, '\nfig3, ax3 = plt.subplots()\nfor menu, ls in zip(menus, styles):\n', '\nfor menu, ls in zip(menus, styles):\n    fig3, ax3 = plt.subplots()\n'),
        "check": 'check("선 개수", n_lines, 3)\ncheck("선 모양", [ln.get_linestyle() for ln in ax3.lines], ["-", "--", ":"])\ncheck("범례", [t.get_text() for t in ax3.get_legend().get_texts()], ["americano", "latte", "tea"])\ncheck("tea 선의 마지막 값", float(ax3.lines[2].get_ydata()[-1]), 35.0)\n',
        "explain": "그림판을 반복문 바깥에서 한 번 만들었기 때문에 세 선이 한 `ax3`에 쌓였습니다. 그림판을 반복문 안으로 옮기면 오류 없이 그림 세 장이 생기고, 마지막 `ax3`에는 tea 선 하나만 남아 `n_lines`가 1이 됩니다. 화면에 그림이 여러 장 나오는 것을 보고 '잘 됐다'고 넘어가기 쉬운 실수입니다. 그림에서는 아메리카노는 늘고 차는 줄어드는 흐름이 선 모양만으로도 구분됩니다.",
        "hints": [
            "두 목록을 짝짓는 내장 함수, 반복 변수로 열 고르기, 반복 변수로 선 모양 정하기, 그리고 축이 선을 모아 두는 속성 이름입니다.",
            "빈칸은 차례로 `zip`, `menu`, `ls`, `lines`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 그린 선의 스타일 다시 읽기와 색 비교
선 객체는 자기 스타일을 기억합니다.

```python
ln = ax.lines[0]
ln.get_color()       # 그릴 때 준 그대로: 'navy' 또는 '#000080'
ln.get_linestyle()   # '--'
ln.get_marker()      # 'o' (없으면 'None')
ln.get_label()       # 범례 이름
```
색은 같은 색이라도 이름(`"navy"`), 16진수(`"#000080"`), RGB 튜플(`(0, 0, 0.5)`)처럼 여러 방식으로 쓸 수 있습니다. 그래서 **글자끼리 비교하면 같은 색을 다른 색으로 판단**합니다. `matplotlib.colors.to_hex`로 모두 `'#rrggbb'` 꼴로 바꾼 뒤 비교해야 합니다.

```python
from matplotlib.colors import to_hex
to_hex("navy"), to_hex("#000080"), to_hex((0, 0, 0.5))   # 모두 '#000080'
```""",
        "title": "같은 색인 선 찾기",
        "level": "중",
        "prompt": DATA_DESC + "\n- `ax4`에는 선 세 개가 이미 그려져 있다. 색이 `\"navy\"`와 **같은 색**인 선의 이름을 `navy_lines`에 모으시오. 색은 `to_hex`로 바꿔 비교한다. (빈칸 2개)\n- 파선(`\"--\"`)인 선의 이름을 `dashed_lines`에 모으시오. (빈칸 2개)",
        **_mk(P4),
        "wrong": _wrong(P4, "if to_hex(ln.get_color()) ==", "if ln.get_color() =="),
        "check": 'check("navy 선", navy_lines, ["americano", "latte"])\ncheck("파선", dashed_lines, ["latte", "tea"])\n',
        "explain": "americano는 `\"navy\"`, latte는 `\"#000080\"`으로 그렸지만 둘은 같은 색입니다. `to_hex`로 바꾸면 둘 다 `'#000080'`이 되어 두 선이 모두 잡힙니다. 선 쪽을 바꾸지 않고 `get_color()`를 그대로 비교하면 글자가 `'#000080'`인 latte만 잡히고 americano는 빠집니다. 같은 색 두 선을 파선/실선으로만 구분한 것도 이 그림의 약점이라, 실제로는 색을 다르게 주는 편이 낫습니다.",
        "hints": [
            "색을 `'#rrggbb'` 꼴로 바꾸는 함수와 선의 색을 읽는 메서드, 선 모양을 읽는 메서드와 파선 기호입니다.",
            "빈칸은 차례로 `to_hex`, `get_color`, `get_linestyle`, `--`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 날짜를 가로축에: `parse_dates`와 이동 평균
CSV의 날짜는 읽으면 그냥 **글자**입니다. 글자를 가로축에 놓으면 matplotlib은 그것을 '이름표가 붙은 칸'으로 보고 칸마다 이름을 하나씩 적어, 눈금이 빽빽해지고 날짜 사이 간격의 의미도 사라집니다. `pd.read_csv(..., parse_dates=["date"])`로 읽어 **날짜 자료형**으로 바꾸면 matplotlib이 달력처럼 눈금을 알맞게 골라 줍니다.

```python
df = pd.read_csv("file.csv", parse_dates=["date"])
df["date"].dtype                     # datetime64[...]
ax.plot(df["date"], df["value"])
fig.autofmt_xdate()                  # 날짜 글자를 비스듬히 눕혀 겹치지 않게
```
하루하루 값은 요일에 따라 출렁입니다. `rolling(7).mean()`은 '그날까지 7일의 평균'이라 요일 효과가 상쇄되어 큰 흐름이 보입니다. 처음 6일은 7일이 다 차지 않아 값이 비어 있습니다(NaN).""",
        "title": "날짜 축과 7일 평균",
        "level": "상",
        "prompt": DATA_DESC + "\n- `cafe_daily.csv`를 `date` 열을 **날짜로** 읽어 `cafe`에 저장하고, 세 메뉴의 합을 `total` 열로 만드시오.\n- `total`의 7일 이동 평균을 `weekly`에 저장하시오.\n- 가로 9, 세로 3.5인치 그림판 `fig5, ax5`에 날짜별 `total`(회색, 작은 점 `\".\"`, 이름 `\"daily\"`)과 `weekly`(검정, 굵기 2, 이름 `\"7-day mean\"`)를 **이 순서로** 그리시오.\n- 제목 `\"Total cups per day\"`, x축 이름 `\"date\"`, 범례를 달고 `fig5.autofmt_xdate()`로 날짜 글자를 눕히시오.",
        "stub": "import matplotlib.pyplot as plt\nimport pandas as pd\n\n# 직접 작성\n",
        "solution": P5_SOL,
        "wrong": P5_SOL.replace(', parse_dates=["date"]', ""),
        "check": 'check("선 개수", len(ax5.lines), 2)\ncheck("가로축이 날짜형", str(pd.Series(ax5.lines[0].get_xdata()).dtype).startswith("datetime64"), True)\ncheck("첫 날짜", str(pd.Timestamp(pd.Series(ax5.lines[0].get_xdata()).iloc[0]).date()), "2026-03-02")\ncheck("7일 평균 마지막 값", round(float(pd.Series(ax5.lines[1].get_ydata()).iloc[-1]), 2), 252.14)\ncheck("범례", [t.get_text() for t in ax5.get_legend().get_texts()], ["daily", "7-day mean"])\ncheck("제목", ax5.get_title(), "Total cups per day")\n',
        "explain": "`parse_dates`로 읽으면 가로축이 진짜 날짜가 되어 눈금이 며칠 간격으로 알맞게 찍힙니다. 빼먹으면 오류 없이 그림이 나오지만 가로축은 글자 28칸이 되고, 날짜 글자가 겹쳐 읽기 어렵습니다. 그래프 모양이 비슷해 보여 놓치기 쉬우니, `dtype`을 확인하는 습관을 들이세요. 회색 일별 선은 주말마다 꺼지지만 검은 7일 평균 선은 천천히 올라가, 손님이 조금씩 늘고 있다는 흐름이 드러납니다.",
        "hints": [
            "`pd.read_csv(..., parse_dates=[\"date\"])`, `cafe[\"total\"] = ...`, `cafe[\"total\"].rolling(7).mean()`, `plt.subplots(figsize=(9, 3.5))`, `ax5.plot(cafe[\"date\"], ...)` 두 번.",
            "`cafe = pd.read_csv(\"data/cafe_daily.csv\", parse_dates=[\"date\"])`, `weekly = cafe[\"total\"].rolling(7).mean()`, `ax5.plot(cafe[\"date\"], cafe[\"total\"], color=\"gray\", marker=\".\", label=\"daily\")`, `ax5.plot(cafe[\"date\"], weekly, color=\"black\", linewidth=2, label=\"7-day mean\")`, 그리고 제목·x축 이름·`ax5.legend()`·`fig5.autofmt_xdate()`",
        ],
    },
]
