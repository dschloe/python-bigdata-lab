"""시각화 트랙 7: 읽히는 그림 — 눈금·기준선·주석·저장 (창작 문제, 가상 자료)"""
import re

import numpy as np
import pandas as pd

SLUG = "vz07_annotate_style"
TITLE = "7. 읽히는 그림: 눈금·기준선·주석·저장"
PACKAGES = ["numpy", "pandas", "matplotlib"]
INTRO = """\
**목표:** 그린 그림을 '읽히는 그림'으로 다듬습니다. 눈금 위치와 이름(`set_xticks`), 기준선(`axhline`·`axvline`), 범위 띠(`fill_between`), 글자와 화살표 주석(`ax.text`·`ax.annotate`), 격자와 테두리 정리(`ax.grid`·`ax.spines`)를 쓰고, 그림을 파일 대신 메모리(`io.BytesIO`)에 PNG로 저장해 그 크기를 확인합니다.
**유형:** 시각화 트랙 · **도구:** numpy, pandas, matplotlib
**진행 방식:**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 직접 작성` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다.

> 채점은 Axes 객체에서 눈금·선·띠·글자를 읽어서 합니다. 이 사이트는 그림을 파일로 저장하지 않으므로, 저장 연습은 메모리 버퍼에 PNG를 쓰고 그 첫 바이트를 확인하는 것으로 합니다. 그림 속 글자는 영어로 씁니다.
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
    rng = np.random.default_rng(7307)
    day = np.arange(1, 29)
    weekly = np.array([0, 40, 60, 50, 20, -120, -160])[(day - 1) % 7]
    forecast = 1000 + 6 * day + weekly
    users = forecast + rng.normal(0, 45, 28)
    users[14] += 420  # 15일 이벤트
    users[15] += 160
    pd.DataFrame(
        {
            "day": day,
            "users": users.round(0).astype(int),
            "forecast": forecast.round(0).astype(int),
            "low": (forecast - 90).round(0).astype(int),
            "high": (forecast + 90).round(0).astype(int),
        }
    ).to_csv(outdir / "app_users.csv", index=False, encoding="utf-8")


DATA_DESC = "제공된 데이터(app_users.csv)는 가상의 단어 학습 앱이 문을 연 뒤 28일(4주) 동안의 하루 사용자 기록이다. `day`(1~28일째), `users`(그날 사용자 수), `forecast`(미리 세운 예상치), `low`·`high`(예상 범위의 아래·위 끝) 열이 있다. 15일째에 홍보 행사가 있었다."
HEAD = 'import matplotlib.pyplot as plt\nimport pandas as pd\n\napp = pd.read_csv("data/app_users.csv")\n'

P1 = HEAD + '\nfig1, ax1 = plt.subplots(figsize=(8, 3))\nax1.plot(app["day"], app["users"])\nax1.«set_xticks»([«1», 8, 15, 22])\nax1.«set_xticklabels»(["W1", "W2", "W3", "W4"])\nax1.set_ylabel("users")\n'
P2 = HEAD + '\nfig2, ax2 = plt.subplots(figsize=(8, 3))\nax2.plot(app["day"], app["users"])\nax2.«axhline»(1200, color="gray", linestyle="--")\nax2.«axvline»(15, color="red")\nax2.set_xlabel("day")\n\nabove = int((app["users"] «>» 1200).sum())\n'
P3 = HEAD + '\nfig3, ax3 = plt.subplots(figsize=(8, 3))\nax3.«fill_between»(app["day"], app["«low»"], app["«high»"], alpha=0.3)\nax3.plot(app["day"], app["forecast"], linestyle="--")\nax3.plot(app["day"], app["users"])\n\noutside = int(((app["users"] < app["low"]) | (app["users"] > app["high"])).«sum»())\n'
P4 = HEAD + '\npeak_row = app.loc[app["users"].«idxmax»()]\npeak_day = int(peak_row["day"])\npeak_users = int(peak_row["users"])\n\nfig4, ax4 = plt.subplots(figsize=(8, 3))\nax4.plot(app["day"], app["users"])\nax4.«annotate»("promotion", xy=(«peak_day», peak_users), xytext=(peak_day + 4, peak_users - 150),\n             arrowprops=dict(arrowstyle="->"))\nax4.«text»(1, 1300, "launch month")\n'
P5 = HEAD + 'app["week"] = (app["day"] - 1) // 7 + 1\nweekly = app.groupby("week")["users"].sum()\n\nfig5, ax5 = plt.subplots()\nax5.bar(["W1", "W2", "W3", "W4"], weekly.values)\nax5.grid(axis="«y»", alpha=0.3)\nax5.spines["«top»"].set_visible(«False»)\nax5.spines["right"].set_visible(False)\nax5.set_ylabel("users per week")\n'
P6_SOL = HEAD + 'import io\n\nfig6, ax6 = plt.subplots(figsize=(6, 3))\nax6.plot(app["day"], app["users"])\nax6.axhline(1200, color="gray", linestyle="--")\nax6.set_title("Daily users")\nax6.spines["top"].set_visible(False)\nax6.spines["right"].set_visible(False)\n\nbuf = io.BytesIO()\nfig6.savefig(buf, format="png", dpi=150)\npng = buf.getvalue()\n'

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 눈금 위치와 이름: `set_xticks`, `set_xticklabels`
matplotlib은 눈금을 자동으로 0, 5, 10, … 처럼 '둥근 숫자'에 놓습니다. 그런데 날짜처럼 의미 있는 단위(주, 학기)가 있으면 그 경계에 눈금을 두는 편이 읽기 쉽습니다.

```python
ax.set_xticks([1, 4, 7, 10])                  # 눈금을 놓을 x 위치
ax.set_xticklabels(["Q1", "Q2", "Q3", "Q4"])  # 그 위치에 쓸 글자 (개수가 같아야 함)
list(ax.get_xticks())                         # [1, 4, 7, 10]
[t.get_text() for t in ax.get_xticklabels()]  # ['Q1', 'Q2', 'Q3', 'Q4']
```

눈금 **위치는 데이터 좌표**입니다. 이 자료는 1일째부터 시작하므로 첫 주의 첫날은 x=1, 둘째 주의 첫날은 x=8입니다. 0부터 세는 파이썬 습관대로 0, 7, 14, 21에 두면 이름표가 하루씩 앞당겨집니다.""",
        "title": "주 단위 눈금",
        "level": "하",
        "prompt": DATA_DESC + "\n- 날짜별 사용자 선 그래프 `ax1`의 x 눈금을 각 주의 첫날(1, 8, 15, 22일째)에 놓고 이름을 `W1`~`W4`로 바꾸시오. (빈칸 3개)",
        **_mk(P1),
        "wrong": _wrong(P1, "[1, 8, 15, 22]", "[0, 7, 14, 21]"),
        "check": 'check("눈금 위치", [float(v) for v in ax1.get_xticks()], [1.0, 8.0, 15.0, 22.0])\ncheck("눈금 이름", [t.get_text() for t in ax1.get_xticklabels()], ["W1", "W2", "W3", "W4"])\ncheck("선의 점 개수", len(ax1.lines[0].get_xdata()), 28)\n',
        "explain": "x 값이 1일째부터 시작하므로 주의 첫날은 1, 8, 15, 22입니다. 0, 7, 14, 21에 두면 오류 없이 이름표가 붙지만 'W3'이 14일째(둘째 주 마지막 날)를 가리켜, 15일째 행사가 셋째 주 둘째 날처럼 읽힙니다. 눈금 이름은 위치가 맞을 때만 의미가 있습니다.",
        "hints": [
            "눈금 위치를 정하는 메서드, 첫 주 첫날의 x 값(데이터는 1일째부터), 눈금 이름을 정하는 메서드입니다.",
            "빈칸은 차례로 `set_xticks`, `1`, `set_xticklabels`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 기준선: `axhline`(가로), `axvline`(세로)
목표치, 평균, 사건이 일어난 날처럼 **읽는 사람이 비교해야 할 기준**을 선으로 그어 주면 그림의 질문이 분명해집니다.

```python
ax.axhline(50, color="gray", linestyle="--")   # y = 50 인 가로선 (h = horizontal)
ax.axvline(3, color="red")                     # x = 3 인 세로선 (v = vertical)
ax.lines[-1].get_xdata()                       # 세로선은 x가 [3, 3]
```

`axhline(y)`는 **y값 하나**를 받아 축의 왼쪽 끝부터 오른쪽 끝까지 긋고, `axvline(x)`는 x값 하나를 받아 아래에서 위까지 긋습니다. 두 선 모두 `ax.lines`에 들어갑니다. 세로선의 y 데이터는 '축 높이의 비율'인 [0, 1]로 저장됩니다.""",
        "title": "목표선과 행사일",
        "level": "하",
        "prompt": DATA_DESC + "\n- 사용자 선 그래프 `ax2`에 목표치 1200명을 나타내는 회색 점선 **가로선**과, 행사일(15일째)을 나타내는 빨간 **세로선**을 그으시오. (빈칸 2개)\n- 사용자가 1200명을 **넘은** 날 수를 `above`에 저장하시오. (빈칸 1개)",
        **_mk(P2),
        "wrong": _wrong(P2, "ax2.axhline(1200", "ax2.axvline(1200"),
        "check": 'check("선 개수(데이터 + 기준선 2개)", len(ax2.lines), 3)\ncheck("가로선의 y", [float(v) for v in ax2.lines[1].get_ydata()], [1200.0, 1200.0])\ncheck("세로선의 x", [float(v) for v in ax2.lines[2].get_xdata()], [15.0, 15.0])\ncheck("x축 범위가 28일 근처", float(ax2.get_xlim()[1]) < 40, True)\ncheck("1200명을 넘은 날", above, 3)\n',
        "explain": "`axhline(1200)`은 y=1200 높이의 가로선이라 '목표를 넘은 날'이 선 위로 솟은 점으로 보입니다. `axvline(1200)`으로 쓰면 오류 없이 x=1200 위치(1200일째)에 세로선이 생겨, x축이 1200까지 늘어나고 28일치 데이터가 왼쪽 끝에 납작하게 눌립니다. h는 horizontal(가로), v는 vertical(세로)입니다.",
        "hints": [
            "목표치는 y값이므로 가로선, 행사일은 x값이므로 세로선입니다. '넘은'은 등호를 포함하지 않습니다.",
            "빈칸은 차례로 `axhline`, `axvline`, `>`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 범위를 띠로: `fill_between`
예상치에는 보통 '이 정도는 오차'라는 폭이 있습니다. 선 두 개(아래 끝, 위 끝)를 그어도 되지만, 그 사이를 옅게 칠하면 '이 띠 안이면 평소대로'라는 뜻이 한눈에 읽힙니다.

```python
ax.fill_between(x, lower, upper, alpha=0.3)   # x마다 lower~upper 사이를 칠함
len(ax.collections)                           # 1 (띠는 lines가 아니라 collections에 들어감)
```

`alpha`는 투명도(0 투명 ~ 1 불투명)입니다. 띠를 옅게 깔고 그 위에 실제 값 선을 그리면, 띠 밖으로 튀어나온 날이 '평소와 다른 날'로 바로 보입니다.""",
        "title": "예상 범위 띠",
        "level": "중",
        "prompt": DATA_DESC + "\n- `ax3`에 `low`부터 `high`까지 예상 범위를 반투명 띠로 칠하시오. (빈칸 3개)\n- 그 위에 `forecast`(점선)와 `users` 선이 그려져 있다. 사용자 수가 예상 범위 **밖**(low보다 작거나 high보다 큰)이었던 날 수를 `outside`에 저장하시오. (빈칸 1개)",
        **_mk(P3),
        "wrong": _wrong(P3, 'app["low"], app["high"], alpha', 'app["low"], app["forecast"], alpha'),
        "check": 'check("띠 개수", len(ax3.collections), 1)\ncheck("띠의 위 끝", round(float(ax3.collections[0].get_paths()[0].vertices[:, 1].max()), 1), 1294.0)\ncheck("띠의 아래 끝", round(float(ax3.collections[0].get_paths()[0].vertices[:, 1].min()), 1), 792.0)\ncheck("선 개수", len(ax3.lines), 2)\ncheck("범위 밖이었던 날", outside, 4)\n',
        "explain": "`fill_between(x, low, high)`가 예상 범위 전체를 칠해, 28일 가운데 띠 밖으로 나간 날이 몇 안 된다는 것(그중 하나가 15일째 행사일)이 보입니다. 위 끝에 `forecast`를 넣으면 띠가 예상치 아래쪽 절반만 덮어서, 실제로는 평범한 날도 띠 밖으로 나간 것처럼 보입니다. 띠는 `ax.lines`가 아니라 `ax.collections`에 들어 있다는 점도 기억하세요.",
        "hints": [
            "띠를 칠하는 메서드에 x, 아래 끝 열, 위 끝 열을 차례로 줍니다. True/False Series의 True 개수는 어떤 메서드로 셀까요?",
            "빈칸은 차례로 `fill_between`, `low`, `high`, `sum`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 글자와 화살표: `ax.text`, `ax.annotate`
그림에서 가장 중요한 점 하나는 말로 짚어 주는 것이 좋습니다.

```python
ax.text(2, 10, "note")                          # (2, 10) 위치에 글자만
ax.annotate("peak", xy=(5, 30),                 # 화살표 끝 = 가리킬 점
            xytext=(7, 25),                     # 글자 위치
            arrowprops=dict(arrowstyle="->"))   # 글자 → 점 방향 화살표
ax.texts[0].get_text()                          # 'note'
ax.texts[1].xy                                  # (5, 30)
```

`annotate`에서 **`xy`는 가리키는 점, `xytext`는 글자가 놓일 곳**입니다. 둘을 바꾸면 글자가 데이터 점 위에 얹히고 화살표는 빈 곳을 가리킵니다. 가장 큰 값이 있는 행은 `Series.idxmax()`(가장 큰 값의 인덱스)로 찾고 `df.loc[...]`로 그 행을 꺼냅니다.""",
        "title": "행사일에 화살표",
        "level": "중",
        "prompt": DATA_DESC + "\n- 사용자 수가 가장 많은 행을 찾아 `peak_day`, `peak_users`에 저장하시오. (빈칸 1개)\n- `ax4`에 그 점을 가리키는 화살표 주석 `\"promotion\"`을 달고(글자는 오른쪽 아래 `(peak_day + 4, peak_users - 150)`에), (1, 1300)에 글자 `\"launch month\"`를 쓰시오. (빈칸 3개)",
        **_mk(P4),
        "wrong": _wrong(P4, "xy=(peak_day, peak_users), xytext=(peak_day + 4, peak_users - 150)", "xy=(peak_day + 4, peak_users - 150), xytext=(peak_day, peak_users)"),
        "check": 'check("가장 많은 날", peak_day, 15)\ncheck("그날 사용자", peak_users, 1543)\ncheck("글자 개수", len(ax4.texts), 2)\ncheck("화살표가 가리키는 점", tuple(float(v) for v in ax4.texts[0].xy), (15.0, 1543.0))\ncheck("주석 글자", ax4.texts[0].get_text(), "promotion")\ncheck("둘째 글자", ax4.texts[1].get_text(), "launch month")\n',
        "explain": "`idxmax()`가 가장 큰 값의 행 번호를 주고, `loc`로 그 행의 날짜와 사용자 수를 꺼냈습니다. `annotate`의 `xy`가 그 점이어야 화살표 끝이 15일째 꼭대기에 닿습니다. `xy`와 `xytext`를 바꾸면 'promotion' 글자가 선 꼭대기를 덮고 화살표는 아무것도 없는 오른쪽 아래를 가리킵니다. 이름이 비슷하니 'xy = 가리킬 곳'으로 기억하세요.",
        "hints": [
            "가장 큰 값의 인덱스를 돌려주는 Series 메서드, 화살표 주석 메서드, 가리킬 x 좌표, 글자만 쓰는 메서드입니다.",
            "빈칸은 차례로 `idxmax`, `annotate`, `peak_day`, `text`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 군더더기 덜기: `ax.grid`, `ax.spines`
막대그래프에서 읽는 사람이 하는 일은 '막대 끝이 눈금 몇쯤인가'입니다. 그래서 **가로 격자선**(y 눈금마다 긋는 선)은 도움이 되고, 세로 격자선은 막대와 겹쳐 방해만 됩니다.

```python
ax.grid(axis="y", alpha=0.3)            # y 눈금에만 옅은 가로 격자
ax.spines["top"].set_visible(False)     # 위쪽 테두리 숨김
ax.spines["right"].set_visible(False)   # 오른쪽 테두리 숨김
ax.spines["top"].get_visible()          # False
```

`spines`는 축을 둘러싼 네 테두리(`"top"`, `"bottom"`, `"left"`, `"right"`)입니다. 위·오른쪽 테두리는 눈금이 없어 정보를 주지 않으므로 지우면 그림이 가벼워집니다. `axis="y"`는 'y 눈금에서 나온 선', 곧 **가로선**이라는 점에 주의하세요.""",
        "title": "주별 합계 막대 다듬기",
        "level": "중",
        "prompt": DATA_DESC + "\n- 주(`week`)별 사용자 합계 막대그래프 `ax5`에 **가로 격자선**만 옅게 넣으시오. (빈칸 1개)\n- 위쪽과 오른쪽 테두리를 숨기시오. (빈칸 2개)",
        **_mk(P5),
        "wrong": _wrong(P5, 'grid(axis="y"', 'grid(axis="x"'),
        "check": 'check("막대 개수", len(ax5.patches), 4)\ncheck("셋째 주 합계", float(ax5.patches[2].get_height()), 8172.0)\ncheck("가로 격자선(y 눈금) 켜짐", bool(ax5.yaxis.get_gridlines()[0].get_visible()), True)\ncheck("세로 격자선(x 눈금) 꺼짐", bool(ax5.xaxis.get_gridlines()[0].get_visible()), False)\ncheck("위 테두리", ax5.spines["top"].get_visible(), False)\ncheck("오른쪽 테두리", ax5.spines["right"].get_visible(), False)\n',
        "explain": "`grid(axis=\"y\")`는 y 눈금 위치마다 가로선을 그어 막대 끝 높이를 읽기 쉽게 합니다. `axis=\"x\"`로 쓰면 막대 한가운데를 지나는 세로선이 생겨 오히려 막대를 가립니다. 'x축 방향으로 뻗은 선'이라고 생각해 x를 고르기 쉬운데, 기준은 선의 방향이 아니라 **어느 축의 눈금에서 나온 선인가**입니다.",
        "hints": [
            "막대 높이를 읽게 돕는 가로선은 어느 축의 눈금에서 나올까요? 숨길 테두리 이름과 '보이지 않게'를 뜻하는 값을 쓰세요.",
            "빈칸은 차례로 `y`, `top`, `False`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 저장: `fig.savefig`, 인치 × dpi = 픽셀
보고서나 발표에 넣으려면 그림을 이미지로 저장합니다. 보통은 `fig.savefig("a.png")`로 파일에 쓰지만, 여기서는 파일 대신 **메모리 속 파일** `io.BytesIO()`에 씁니다. 사용법은 파일과 같습니다.

```python
import io
buf = io.BytesIO()
fig.savefig(buf, format="png", dpi=100)
png = buf.getvalue()        # PNG 파일 내용 전체(bytes)
png[:4]                     # b'\\x89PNG' : 모든 PNG 파일의 첫 네 바이트
```

저장된 그림의 픽셀 크기는 **figsize(인치) × dpi(인치당 점 수)** 입니다. `figsize=(4, 2)`, `dpi=100`이면 400×200 픽셀입니다. PNG 파일은 16~23번째 바이트에 가로·세로 픽셀 수를 4바이트씩 적어 두므로 `int.from_bytes(png[16:20], "big")`로 가로 픽셀 수를 읽을 수 있습니다. 같은 figsize라도 dpi를 올리면 글자와 선이 그대로인 채 더 선명한(픽셀이 많은) 그림이 됩니다.""",
        "title": "900×450 픽셀 PNG로 저장",
        "level": "상",
        "prompt": DATA_DESC + "\n- 크기 (6, 3)인 그림판 `fig6, ax6`에 날짜별 `users` 선, y=1200 회색 점선 가로선, 제목 `\"Daily users\"`를 그리고 위·오른쪽 테두리를 숨기시오.\n- `io.BytesIO()` 버퍼 `buf`에 이 그림을 **가로 900픽셀, 세로 450픽셀** PNG로 저장하고, 그 내용을 `png`(bytes)에 담으시오. dpi는 직접 계산하시오.",
        "stub": HEAD + "import io\n\n# 직접 작성\n",
        "solution": P6_SOL,
        "wrong": P6_SOL.replace("dpi=150", "dpi=100"),
        "check": 'check("PNG 첫 바이트", png[:4] == b"\\x89PNG", True)\ncheck("가로 픽셀", int.from_bytes(png[16:20], "big"), 900)\ncheck("세로 픽셀", int.from_bytes(png[20:24], "big"), 450)\ncheck("제목", ax6.get_title(), "Daily users")\ncheck("선 개수", len(ax6.lines), 2)\ncheck("위 테두리", ax6.spines["top"].get_visible(), False)\n',
        "explain": "6인치 × 150dpi = 900픽셀, 3인치 × 150dpi = 450픽셀입니다. dpi를 기본값 근처인 100으로 두면 600×300 픽셀이 되어, 같은 그림이지만 슬라이드에 크게 띄우면 흐려집니다. 크기를 키우려고 figsize를 (9, 4.5)로 바꾸는 방법도 픽셀 수는 맞지만, 그러면 글자가 상대적으로 작아집니다. '종이 크기는 figsize, 선명도는 dpi'로 나눠 생각하세요.",
        "hints": [
            "`fig6, ax6 = plt.subplots(figsize=(6, 3))`로 그린 뒤, 900 ÷ 6 = ? 를 dpi로 씁니다. `buf = io.BytesIO()`, `fig6.savefig(buf, format=\"png\", dpi=...)`, `png = buf.getvalue()`.",
            "`ax6.plot(app[\"day\"], app[\"users\"])`, `ax6.axhline(1200, color=\"gray\", linestyle=\"--\")`, `ax6.set_title(\"Daily users\")`, 테두리 두 줄, 그리고 `fig6.savefig(buf, format=\"png\", dpi=150)`, `png = buf.getvalue()`",
        ],
    },
]
