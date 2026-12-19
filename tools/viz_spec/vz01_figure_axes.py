"""시각화 트랙 1: 그림의 구조, Figure와 Axes (창작 문제, 가상 자료)"""
import re

import numpy as np
import pandas as pd

SLUG = "vz01_figure_axes"
TITLE = "1. 그림의 구조: Figure와 Axes"
PACKAGES = ["numpy", "pandas", "matplotlib"]
INTRO = """\
**목표:** matplotlib 그림이 종이(Figure)와 좌표축(Axes) 두 층으로 되어 있다는 것을 알고, `fig, ax = plt.subplots()`로 만든 축에 선을 긋고 제목·축 이름·범위·크기를 정합니다. 그린 결과를 `ax`에서 다시 읽는 법도 익힙니다.
**유형:** 시각화 트랙 · **도구:** numpy, pandas, matplotlib
**진행 방식:**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 직접 작성` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다.

> 그림은 실행할 때마다 새로 그려 화면에만 띄우고, 저장하지 않습니다. 채점은 그림을 눈으로 보지 않고 **Axes 객체**에서 제목·축 이름·선 개수·그린 값을 읽어서 합니다. 글꼴 때문에 한글이 네모로 보일 수 있어 그림 속 글자는 영어로 씁니다.
> 데이터는 직접 만든 **가상 자료**입니다.

**예상 시간:** 35분"""


def _mk(t):
    return {"solution": re.sub(r"«(.*?)»", r"\1", t), "stub": re.sub(r"«(.*?)»", "____", t)}


def _wrong(t, a, b):
    """정답 코드에서 한 곳을 바꾼 그럴듯한 오답."""
    s = re.sub(r"«(.*?)»", r"\1", t)
    assert a in s, a
    return s.replace(a, b, 1)


def generate(outdir):
    rng = np.random.default_rng(9101)
    hour = np.arange(24)
    temp = 8 + 7 * np.sin((hour - 9) / 24 * 2 * np.pi) + rng.normal(0, 0.6, 24)
    wind = np.clip(2.5 + 1.5 * np.sin((hour - 13) / 24 * 2 * np.pi) + rng.normal(0, 0.4, 24), 0.2, None)
    feels = temp - 1.2 * wind
    pd.DataFrame(
        {"hour": hour, "temp": temp.round(1), "wind": wind.round(1), "feels_like": feels.round(1)}
    ).to_csv(outdir / "campus_weather.csv", index=False, encoding="utf-8")


DATA_DESC = "제공된 데이터(campus_weather.csv)는 어느 대학 캠퍼스의 하루 24시간 날씨 기록(가상)이다. `hour`(0~23시), `temp`(기온, ℃), `wind`(풍속, m/s), `feels_like`(체감 온도, ℃) 열이 있다."
HEAD = 'import matplotlib.pyplot as plt\nimport pandas as pd\n\nweather = pd.read_csv("data/campus_weather.csv")\n'

P1 = 'import matplotlib.pyplot as plt\nimport numpy as np\n\nx = np.linspace(-3, 3, «61»)\ny = x ** 2\n\nfig1, ax1 = plt.«subplots»()\nax1.«plot»(x, y)\n'
P2 = HEAD + '\nfig2, ax2 = plt.subplots()\nax2.plot(weather["hour"], weather["temp"])\nax2.«set_title»("Temperature by hour")\nax2.«set_xlabel»("hour")\nax2.«set_ylabel»("temp (C)")\n'
P3 = HEAD + '\nfig3, ax3 = plt.subplots(figsize=(«8», «3»))\nax3.plot(weather["hour"], weather["wind"])\nax3.«set_xlim»(0, 23)\nax3.set_ylim(«0», 6)\nax3.set_title("Wind speed")\n'
P4 = HEAD + '\nfig4, ax4 = plt.subplots()\nax4.plot(weather["hour"], weather["temp"], label="«temp»")\nax4.plot(weather["hour"], weather["«feels_like»"], label="feels like")\nax4.«legend»()\nax4.set_xlabel("hour")\n\ncoldest_gap = float((weather["temp"] - weather["feels_like"]).«max»())\n'
P5_SOL = 'import matplotlib.pyplot as plt\nimport numpy as np\n\nt = np.linspace(0, 2 * np.pi, 100)\n\nfig5, ax5 = plt.subplots()\nax5.plot(t, np.sin(t), label="sin")\nax5.plot(t, np.cos(t), label="cos")\nax5.axhline(0, color="gray")\nax5.set_title("Sine and cosine")\nax5.set_xlabel("t (radian)")\nax5.legend()\n'

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 종이와 좌표축: Figure와 Axes
그래프 한 장은 두 층으로 생각하면 편합니다.

- **Figure**(`fig`): 종이 한 장. 크기와 칸 배치를 정합니다.
- **Axes**(`ax`): 종이 위에 놓인 좌표축 한 칸. 선을 긋고, 제목을 달고, 범위를 정하는 일은 모두 여기서 합니다.

```python
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 1, 11)      # 0부터 1까지 '양 끝 포함' 11개 점
fig, ax = plt.subplots()       # 종이 한 장 + 좌표축 한 칸
ax.plot(x, x ** 3)             # 점 11개를 차례로 이은 선
```

`ax.plot(x, y)`는 곡선을 그리는 게 아니라 **점들을 직선으로 잇습니다.** 점이 촘촘할수록 곡선처럼 보입니다. `np.linspace(a, b, n)`은 a와 b를 **포함해** n개를 같은 간격으로 놓으므로, -3에서 3까지 0.1 간격이면 n은 60이 아니라 61입니다(구간 60개, 점 61개).""",
        "title": "포물선 그리기",
        "level": "하",
        "prompt": "- -3부터 3까지 0.1 간격의 점 `x`를 `np.linspace`로 만드시오(양 끝 포함). (빈칸 1개)\n- 그림판 `fig1, ax1`을 만들고 y = x² 그래프를 그리시오. (빈칸 2개)",
        **_mk(P1),
        "wrong": _wrong(P1, "61)", "60)"),
        "check": 'check("선 개수", len(ax1.lines), 1)\ncheck("점 개수", len(ax1.lines[0].get_xdata()), 61)\ncheck("x=0.1 에서의 y", round(float(ax1.lines[0].get_ydata()[31]), 4), 0.01)\ncheck("가장 큰 y", float(max(ax1.lines[0].get_ydata())), 9.0)\n',
        "explain": "점 61개를 이은 선 하나가 생겼습니다. 60을 쓰면 간격이 6/59 ≈ 0.1017이 되어 x=0.1 같은 깔끔한 점이 사라집니다. '구간 수 + 1 = 점 수'는 그래프를 그릴 때 자주 쓰는 셈이니 기억해 두세요. 채점은 `ax1.lines[0].get_xdata()`처럼 축이 기억하고 있는 데이터를 꺼내 확인했습니다.",
        "hints": [
            "-3에서 3까지 0.1 간격이면 구간이 60개, 점은 몇 개일까요? 그림판을 만드는 `plt`의 함수와 선을 긋는 `ax`의 메서드도 채우세요.",
            "빈칸은 차례로 `61`, `subplots`, `plot`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 이름표 달기: `set_title`, `set_xlabel`, `set_ylabel`
축 이름이 없는 그래프는 단위가 없는 숫자와 같습니다. 무엇을 그렸는지는 그리는 사람만 압니다. Axes의 `set_...` 메서드로 쓰고, 같은 이름의 `get_...` 메서드로 읽습니다.

```python
ax.set_title("Sales")         # 그림 위 제목
ax.set_xlabel("month")        # 가로축 이름
ax.set_ylabel("count")        # 세로축 이름
ax.get_xlabel()               # 'month'
```
가로축(x)에는 보통 **원인 쪽, 순서가 있는 쪽**(시간, 시각)을, 세로축(y)에는 **관심 있는 측정값**을 둡니다.""",
        "title": "시간별 기온에 이름표",
        "level": "하",
        "prompt": DATA_DESC + "\n- `hour`를 가로축, `temp`를 세로축으로 한 선 그래프가 `ax2`에 그려져 있다.\n- 제목 `\"Temperature by hour\"`, x축 이름 `\"hour\"`, y축 이름 `\"temp (C)\"`를 다시오. (빈칸 3개)",
        **_mk(P2),
        "wrong": _wrong(P2, 'ax2.set_xlabel("hour")\nax2.set_ylabel("temp (C)")', 'ax2.set_xlabel("temp (C)")\nax2.set_ylabel("hour")'),
        "check": 'check("제목", ax2.get_title(), "Temperature by hour")\ncheck("x축 이름", ax2.get_xlabel(), "hour")\ncheck("y축 이름", ax2.get_ylabel(), "temp (C)")\ncheck("가장 높은 기온", float(max(ax2.lines[0].get_ydata())), 15.2)\n',
        "explain": "`set_xlabel`은 가로축, `set_ylabel`은 세로축입니다. 둘을 바꿔 쓰면 그림은 멀쩡해 보여도 '시각이 기온에 따라 변한다'는 엉뚱한 그래프가 됩니다. 이 날의 최고 기온 15.2℃는 오후에 나왔습니다. 그림을 그린 뒤 `get_ydata()`로 숫자를 다시 읽어 보면 눈으로 본 인상을 확인할 수 있습니다.",
        "hints": [
            "제목, 가로축 이름, 세로축 이름을 다는 `ax`의 메서드 세 개입니다. 모두 `set_`으로 시작합니다.",
            "빈칸은 차례로 `set_title`, `set_xlabel`, `set_ylabel`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 크기와 범위: `figsize`, `set_xlim`, `set_ylim`
- `plt.subplots(figsize=(가로, 세로))`: 종이 크기(인치). 시간에 따라 변하는 값은 가로로 긴 그림이 읽기 좋습니다.
- `ax.set_xlim(왼쪽, 오른쪽)`, `ax.set_ylim(아래, 위)`: 보여 줄 범위. matplotlib은 데이터에 맞춰 범위를 자동으로 잡는데, 이때 **세로축이 0에서 시작하지 않을 수 있습니다.** 그러면 작은 차이가 크게 보입니다.

```python
fig, ax = plt.subplots(figsize=(8, 3))
ax.set_ylim(0, 10)         # 아래를 0으로 고정
fig.get_size_inches()      # array([8., 3.])
ax.get_ylim()              # (0.0, 10.0)
```""",
        "title": "가로로 긴 풍속 그래프",
        "level": "중",
        "prompt": DATA_DESC + "\n- 가로 8인치, 세로 3인치 그림판 `fig3, ax3`을 만드시오. (빈칸 2개)\n- `hour`에 따른 `wind` 선을 그린 뒤, x축 범위를 0~23, y축 범위를 0~6으로 정하시오. (빈칸 2개)",
        **_mk(P3),
        "wrong": _wrong(P3, "figsize=(8, 3)", "figsize=(3, 8)"),
        "check": 'check("그림 크기", [float(v) for v in fig3.get_size_inches()], [8.0, 3.0])\ncheck("x축 범위", tuple(float(v) for v in ax3.get_xlim()), (0.0, 23.0))\ncheck("y축 범위", tuple(float(v) for v in ax3.get_ylim()), (0.0, 6.0))\ncheck("제목", ax3.get_title(), "Wind speed")\n',
        "explain": "`figsize`는 (가로, 세로) 순서입니다. (3, 8)로 쓰면 세로로 길쭉해져 24시간 흐름이 눌려 보입니다. y축을 0부터 시작하게 고정하면 '바람이 두 배로 세졌다' 같은 비율을 눈으로 바르게 읽을 수 있습니다. 자동 범위는 편하지만, 읽는 사람을 오해하게 만들 수 있다는 점을 기억하세요.",
        "hints": [
            "`figsize`는 (가로, 세로) 순서의 인치 값입니다. 가로축 범위를 정하는 메서드는 `set_xlim`이고, y축 아래쪽 끝은 0입니다.",
            "빈칸은 차례로 `8`, `3`, `set_xlim`, `0`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 한 축에 선 두 개와 범례
같은 `ax`에 `plot`을 두 번 부르면 선이 두 개 겹쳐 그려지고, 색은 자동으로 다르게 정해집니다. 어느 선이 무엇인지 알려 주려면 `label=`로 이름을 주고 `ax.legend()`를 부릅니다.

```python
ax.plot(x, y1, label="A")
ax.plot(x, y2, label="B")
ax.legend()                                         # 범례 상자
[t.get_text() for t in ax.get_legend().get_texts()] # ['A', 'B']
ax.lines[1].get_ydata()                             # 두 번째 선의 y값
```
같은 단위(여기서는 ℃)의 두 양을 비교할 때 이렇게 한 축에 겹쳐 그립니다. 단위가 다르면 다음 수업들에서 볼 '칸 나누기'나 '오른쪽 축'을 씁니다.""",
        "title": "기온과 체감 온도",
        "level": "중",
        "prompt": DATA_DESC + "\n- `ax4`에 `temp` 선(범례 이름 `\"temp\"`)과 `feels_like` 선(범례 이름 `\"feels like\"`)을 **이 순서로** 그리고 범례를 표시하시오. (빈칸 3개)\n- 기온과 체감 온도의 차이(`temp - feels_like`)가 가장 큰 값을 `coldest_gap`에 저장하시오. (빈칸 1개)",
        **_mk(P4),
        "wrong": _wrong(P4, 'weather["feels_like"], label="feels like"', 'weather["temp"], label="feels like"'),
        "check": 'check("선 개수", len(ax4.lines), 2)\ncheck("범례", [t.get_text() for t in ax4.get_legend().get_texts()], ["temp", "feels like"])\ncheck("둘째 선의 최솟값", float(min(ax4.lines[1].get_ydata())), -1.3)\ncheck("가장 큰 차이", round(coldest_gap, 1), 5.3)\n',
        "explain": "두 선을 겹쳐 놓으면 '바람이 센 오후에 체감 온도가 기온보다 훨씬 낮다'는 것이 한눈에 보입니다. 두 번째 `plot`에 실수로 `temp`를 또 넣으면 선 두 개가 정확히 겹쳐 하나처럼 보이는데, 범례에는 이름이 둘 다 나오므로 그림만 보고는 알아차리기 어렵습니다. 그래서 채점은 두 번째 선의 값을 직접 꺼내 확인합니다.",
        "hints": [
            "첫 선의 범례 이름, 두 번째 선에 쓸 열 이름, 범례를 표시하는 메서드, 그리고 Series에서 가장 큰 값을 구하는 메서드입니다.",
            "빈칸은 차례로 `temp`, `feels_like`, `legend`, `max`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 함수 그래프와 기준선: `axhline`
수학 함수를 그릴 때는 x를 촘촘히 만들고 y = f(x)를 배열 연산으로 계산합니다. 0 같은 기준값에 가로선을 그으면 부호가 바뀌는 곳이 잘 보입니다.

```python
t = np.linspace(0, 2 * np.pi, 100)
ax.plot(t, np.sin(t), label="sin")
ax.axhline(0, color="gray")    # y=0 가로선 (ax.lines에 하나 더 들어갑니다)
```
`axhline`이 그린 선도 `ax.lines`에 들어가므로, 이 그림의 선은 3개가 됩니다. `label`이 없는 선은 범례에 나오지 않습니다.""",
        "title": "사인과 코사인",
        "level": "상",
        "prompt": "- 0부터 2π까지 점 100개(양 끝 포함)로 `t`를 만드시오.\n- 그림판 `fig5, ax5`에 sin(t)(범례 이름 `\"sin\"`)과 cos(t)(범례 이름 `\"cos\"`)를 **이 순서로** 그리시오.\n- y=0 위치에 회색 가로선을 그리시오.\n- 제목 `\"Sine and cosine\"`, x축 이름 `\"t (radian)\"`을 달고 범례를 표시하시오.",
        "stub": "import matplotlib.pyplot as plt\nimport numpy as np\n\n# 직접 작성\n",
        "solution": P5_SOL,
        "wrong": P5_SOL.replace("np.linspace(0, 2 * np.pi, 100)", "np.arange(0, 2 * np.pi, 0.0628)"),
        "check": 'check("선 개수(가로선 포함)", len(ax5.lines), 3)\ncheck("범례", [t.get_text() for t in ax5.get_legend().get_texts()], ["sin", "cos"])\ncheck("제목", ax5.get_title(), "Sine and cosine")\ncheck("점 개수", len(ax5.lines[0].get_xdata()), 100)\ncheck("마지막 점이 2π", round(float(ax5.lines[0].get_xdata()[-1]), 4), 6.2832)\ncheck("cos의 첫 값", float(ax5.lines[1].get_ydata()[0]), 1.0)\n',
        "explain": "`np.linspace(0, 2 * np.pi, 100)`은 2π를 포함하므로 두 곡선이 한 바퀴를 완전히 닫습니다. `np.arange`로 간격을 정하면 끝값 2π가 빠지고 점 개수도 어림이 되기 쉽습니다. 가로선은 `axhline`이라 범례에는 안 나오지만 `ax5.lines`에는 들어 있어 선이 3개입니다. 두 곡선은 모양이 같고 π/2만큼 옆으로 밀려 있다는 것이 그림에서 보입니다.",
        "hints": [
            "`t = np.linspace(0, 2 * np.pi, 100)`. `ax5.plot(t, np.sin(t), label=\"sin\")`처럼 두 번, `ax5.axhline(0, color=\"gray\")`, 이름표 두 개, `ax5.legend()`.",
            "`fig5, ax5 = plt.subplots()` 다음에 `ax5.plot(t, np.sin(t), label=\"sin\")`, `ax5.plot(t, np.cos(t), label=\"cos\")`, `ax5.axhline(0, color=\"gray\")`, `ax5.set_title(\"Sine and cosine\")`, `ax5.set_xlabel(\"t (radian)\")`, `ax5.legend()`",
        ],
    },
]
