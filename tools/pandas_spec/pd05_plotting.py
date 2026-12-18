"""pandas 트랙 5: 그래프 그리기 (창작 문제, 가상 자료)"""
import re

import numpy as np
import pandas as pd

SLUG = "pd05_plotting"
TITLE = "5. 그래프 그리기"
INTRO = """\
**목표:** `fig, ax = plt.subplots()`로 그림판을 만들고, `ax.plot`과 `df.plot(kind=..., ax=ax)`로 선·막대·히스토그램·산점도를 그린 뒤 제목·축 이름·범례를 붙입니다.
**유형:** pandas 트랙 · **도구:** pandas, matplotlib
**진행 방식:**
1. 개념 설명을 읽고 **Instructions**(소문항)를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 직접 작성` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 문제마다 데이터를 새로 읽으므로 순서와 상관없이 풀 수 있습니다.

> 그림은 코드를 실행하면 아래에 나타납니다. 채점은 그림을 눈으로 보지 않고 **Axes 객체**에서 제목·축 이름·선과 막대 개수·값을 읽어 확인합니다. 글꼴 때문에 한글이 네모로 보일 수 있어 제목·축 이름·범례는 영어로 씁니다.
> 모든 데이터는 직접 만든 **가상 자료**입니다.

**예상 시간:** 40분"""


def _mk(t):
    return {"solution": re.sub(r"«(.*?)»", r"\1", t), "stub": re.sub(r"«(.*?)»", "____", t)}


def generate(outdir):
    rng = np.random.default_rng(3505)
    t = np.arange(12)
    pd.DataFrame(
        {
            "월": pd.date_range("2026-01-01", periods=12, freq="MS").strftime("%Y-%m-%d"),
            "web": (3000 + 150 * t + rng.normal(0, 220, 12)).round(0).astype(int),
            "app": (1500 + 260 * t + rng.normal(0, 220, 12)).round(0).astype(int),
        }
    ).to_csv(outdir / "monthly_visits.csv", index=False, encoding="utf-8")

    n = 180
    grade = rng.integers(1, 4, n)
    hours = rng.uniform(0.5, 6.0, n).round(1)
    score = np.clip(45 + 7 * hours + 2 * grade + rng.normal(0, 8, n), 0, 100).round(0).astype(int)
    pd.DataFrame(
        {
            "학생ID": [f"S{i:03d}" for i in range(1, n + 1)],
            "학년": grade,
            "과목": rng.choice(["math", "english", "science"], n),
            "공부시간": hours,
            "점수": score,
        }
    ).to_csv(outdir / "quiz_scores.csv", index=False, encoding="utf-8")


DATA_DESC = "제공된 데이터(monthly_visits.csv)는 가상의 학습 서비스 2026년 월별 방문 수(`web`·`app`), (quiz_scores.csv)는 학생 180명의 `학년`·`과목`·`공부시간`(주당 시간)·`점수`에 관한 자료이다."
HEAD_V = 'import matplotlib.pyplot as plt\nimport pandas as pd\n\nvisits = pd.read_csv("data/monthly_visits.csv")\n'
HEAD_VT = 'import matplotlib.pyplot as plt\nimport pandas as pd\n\nvisits = pd.read_csv("data/monthly_visits.csv", parse_dates=["월"], index_col="월")\n'
HEAD_S = 'import matplotlib.pyplot as plt\nimport pandas as pd\n\nscores = pd.read_csv("data/quiz_scores.csv")\n'

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 그림판과 축: `fig, ax = plt.subplots()`
matplotlib 그림은 두 층입니다. **Figure**(`fig`)는 종이 한 장, **Axes**(`ax`)는 그 위에 그려진 좌표축 한 칸입니다. 선을 긋고 제목을 다는 일은 모두 `ax`의 메서드로 합니다.

```python
import matplotlib.pyplot as plt

fig, ax = plt.subplots()
ax.plot([1, 2, 3], [4, 1, 5])   # x 목록, y 목록
ax.set_title("Example")
ax.set_xlabel("x")
ax.set_ylabel("y")
```
그린 결과도 `ax`에서 다시 읽을 수 있습니다: `ax.get_title()`, `len(ax.lines)`(선 개수), `ax.lines[0].get_ydata()`(첫 선의 y값).""",
        "title": "첫 선 그래프",
        "level": "하",
        "prompt": DATA_DESC + "\n- 그림판 `fig1, ax1`을 만들고, x는 1~12월 번호 `months`, y는 `web` 방문 수로 선을 그리시오. (빈칸 2개)\n- 제목은 `\"Web visits\"`, x축 이름은 `\"month\"`, y축 이름은 `\"visits\"`로 다시오. (빈칸 2개)",
        **_mk(HEAD_V + 'months = list(range(1, 13))\n\nfig1, ax1 = plt.«subplots»()\nax1.«plot»(months, visits["web"])\nax1.«set_title»("Web visits")\nax1.set_xlabel("«month»")\nax1.set_ylabel("visits")\n'),
        "check": 'check("제목", ax1.get_title(), "Web visits")\ncheck("x축 이름", ax1.get_xlabel(), "month")\ncheck("y축 이름", ax1.get_ylabel(), "visits")\ncheck("선 개수", len(ax1.lines), 1)\ncheck("선의 y값", [int(v) for v in ax1.lines[0].get_ydata()], [3135, 3158, 3378, 3579, 3246, 4117, 3667, 3718, 3796, 4276, 4948, 4712])\n',
        "explain": "`plt.subplots()`가 돌려준 `ax1`에 `plot`으로 선을 긋고 `set_title`·`set_xlabel`·`set_ylabel`로 이름을 붙였습니다. 채점은 `ax1.lines`(선 목록)와 `get_title()` 같은 읽기 메서드로 합니다. `set_...`으로 쓰고 `get_...`으로 읽는 짝을 기억해 두세요.",
        "hints": [
            "그림판과 축을 함께 만드는 `plt`의 함수, 선을 긋는 `ax`의 메서드, 제목을 다는 메서드, 그리고 x축 이름 문자열입니다.",
            "빈칸은 차례로 `subplots`, `plot`, `set_title`, `month`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 DataFrame으로 바로: `df.plot(kind="line", ax=ax)`
pandas의 `plot`은 **인덱스를 x축**, **열마다 선 하나**를 그리고 열 이름으로 범례를 붙여 줍니다. `ax=ax`로 어느 축에 그릴지 정해 주면, 그다음은 matplotlib과 똑같이 `ax`로 꾸밉니다.

```python
fig, ax = plt.subplots()
df.plot(kind="line", ax=ax)      # 열 2개면 선 2개 + 범례
ax.set_title("Two series")
[t.get_text() for t in ax.get_legend().get_texts()]   # 범례 글자
```
날짜 인덱스이면 x축 눈금이 날짜로 나옵니다. pandas는 x축 이름을 인덱스 이름(여기서는 `월`)으로 자동으로 붙이니, 영어로 바꿔 줍니다.""",
        "title": "두 채널을 한 그림에",
        "level": "하",
        "prompt": DATA_DESC + "\n- `월`을 날짜 인덱스로 읽은 `visits`를 선 그래프로 그리시오. 축은 `ax2`입니다. (빈칸 2개)\n- 제목 `\"Monthly visits\"`, x축 이름 `\"month\"`, y축 이름 `\"visits\"`를 다시오. (빈칸 1개)",
        **_mk(HEAD_VT + '\nfig2, ax2 = plt.subplots()\nvisits.«plot»(kind="«line»", ax=ax2)\nax2.set_title("Monthly visits")\nax2.«set_xlabel»("month")\nax2.set_ylabel("visits")\n'),
        "check": 'check("선 개수", len(ax2.lines), 2)\ncheck("범례", [t.get_text() for t in ax2.get_legend().get_texts()], ["web", "app"])\ncheck("x축 이름", ax2.get_xlabel(), "month")\ncheck("app 선의 y값", [int(v) for v in ax2.lines[1].get_ydata()], [1288, 1969, 1558, 2071, 2481, 2604, 3001, 3204, 3578, 3974, 3998, 4513])\n',
        "explain": "열이 `web`, `app` 두 개라 선이 2개 생기고, 범례는 열 순서대로 붙습니다. `set_xlabel`을 빼면 x축 이름이 인덱스 이름 `월`로 남아 채점에서 걸립니다. pandas가 붙여 준 기본값도 `ax`로 덮어쓸 수 있다는 것이 포인트입니다.",
        "hints": [
            "DataFrame에서 그래프를 그리는 메서드, 선 그래프 종류 이름, x축 이름을 다는 `ax`의 메서드입니다.",
            "빈칸은 차례로 `plot`, `line`, `set_xlabel`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 막대 그래프: `kind="bar"`
`groupby` 결과(Series)를 막대로 그리면 범주가 x축, 값이 막대 높이가 됩니다. 표(DataFrame)를 그리면 **열마다 색이 다른 묶음 막대**가 되고 범례가 붙습니다.

```python
s.plot(kind="bar", ax=ax)          # 범주 3개 → 막대 3개
table.plot(kind="bar", ax=ax)      # 행 3 × 열 2 → 막대 6개
len(ax.patches)                    # 막대 개수
[p.get_height() for p in ax.patches]
ax.legend(title="group")           # 범례 제목 바꾸기
```""",
        "title": "학년별 평균과 과목별 묶음 막대",
        "level": "중",
        "prompt": DATA_DESC + "\n- ① 학년별 `점수` 평균(소수 첫째 자리 반올림)을 막대 그래프로 `ax3`에 그리고, x축 이름 `\"grade\"`, y축 이름 `\"mean score\"`를 다시오. (빈칸 1개)\n- ② 행은 `학년`, 열은 `과목`, 값은 `점수` 평균인 피벗 표 `table`을 묶음 막대로 `ax3b`에 그리고, 범례 제목을 `\"subject\"`로 바꾸시오. (빈칸 2개)",
        **_mk(HEAD_S + '\nmean_by_grade = scores.groupby("학년")["점수"].mean().round(1)\nfig3, ax3 = plt.subplots()\nmean_by_grade.plot(kind="«bar»", ax=ax3)\nax3.set_xlabel("grade")\nax3.set_ylabel("mean score")\n\ntable = scores.pivot_table(index="학년", columns="과목", values="점수", aggfunc="mean")\nfig3b, ax3b = plt.subplots()\ntable.plot(kind="bar", ax=«ax3b»)\nax3b.«legend»(title="subject")\nax3b.set_xlabel("grade")  # pandas가 붙인 한글 이름(학년)을 영어로\n'),
        "check": 'check("① 막대 개수", len(ax3.patches), 3)\ncheck("① 막대 높이", [round(float(p.get_height()), 1) for p in ax3.patches], [71.3, 71.5, 73.5])\ncheck("① y축 이름", ax3.get_ylabel(), "mean score")\ncheck("② 묶음 막대 개수", len(ax3b.patches), 9)\ncheck("② 범례", [t.get_text() for t in ax3b.get_legend().get_texts()], ["english", "math", "science"])\ncheck("② 범례 제목", ax3b.get_legend().get_title().get_text(), "subject")\n',
        "explain": "① 범주 3개(1·2·3학년)라 막대가 3개이고, 높이가 곧 평균입니다. ② 피벗 표는 3행 × 3열이라 막대가 9개입니다. 열 이름은 알파벳 순으로 정렬되어 범례도 `english, math, science` 순서입니다. pandas는 범례 제목을 열 이름표(`과목`)로 붙이므로 `ax3b.legend(title=...)`로 영어 제목을 다시 붙였습니다.",
        "hints": [
            "막대 그래프 종류 이름, 그릴 축 변수 이름, 범례를 다시 만드는 `ax`의 메서드입니다.",
            "빈칸은 차례로 `bar`, `ax3b`, `legend`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 히스토그램: `kind="hist"`와 기준선
히스토그램은 값의 범위를 `bins`개 구간으로 나눠 **각 구간에 든 개수**를 막대로 세웁니다. 막대 높이를 모두 더하면 전체 개수입니다.

```python
fig, ax = plt.subplots()
s.plot(kind="hist", bins=5, ax=ax)
ax.axvline(s.mean(), color="red")   # 평균 위치에 세로선
len(ax.patches)                     # 5
```
`axvline`이 그린 세로선도 선이라 `ax.lines`에 들어가고, `get_xdata()`로 위치를 읽을 수 있습니다.""",
        "title": "점수 분포와 평균선",
        "level": "중",
        "prompt": DATA_DESC + "\n- `점수`를 구간 8개짜리 히스토그램으로 `ax4`에 그리시오. (빈칸 2개)\n- 제목 `\"Score distribution\"`, x축 이름 `\"score\"`를 다시오.\n- `점수` 평균 위치에 빨간 세로선을 그리시오. (빈칸 1개)",
        **_mk(HEAD_S + '\nfig4, ax4 = plt.subplots()\nscores["점수"].plot(kind="«hist»", bins=«8», ax=ax4)\nax4.set_title("Score distribution")\nax4.set_xlabel("score")\nax4.«axvline»(scores["점수"].mean(), color="red")\n'),
        "check": 'check("막대 개수", len(ax4.patches), 8)\ncheck("막대 높이 합", int(sum(p.get_height() for p in ax4.patches)), 180)\ncheck("제목", ax4.get_title(), "Score distribution")\ncheck("세로선 개수", len(ax4.lines), 1)\ncheck("세로선 위치", round(float(ax4.lines[0].get_xdata()[0]), 2), 72.08)\n',
        "explain": "`bins=8`이라 막대가 8개이고, 높이의 합은 학생 수 180입니다. pandas 히스토그램은 y축 이름을 `Frequency`로 자동으로 붙입니다. 평균선은 `axvline`이라 `ax4.lines`의 유일한 선이 되고, x값이 평균입니다. 분포가 평균 근처에 몰려 있는지 눈으로 볼 때 쓰는 조합입니다.",
        "hints": [
            "히스토그램 종류 이름, 구간 개수, 세로 기준선을 긋는 `ax`의 메서드입니다.",
            "빈칸은 차례로 `hist`, `8`, `axvline`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 산점도: `kind="scatter"`
두 숫자 열의 관계를 점으로 찍습니다. `x=`와 `y=`에 열 이름을 줍니다. 점들은 선(`ax.lines`)이 아니라 **점 묶음**(`ax.collections`) 하나로 들어갑니다.

```python
fig, ax = plt.subplots()
df.plot(kind="scatter", x="a", y="b", ax=ax)
len(ax.collections)                      # 1
ax.collections[0].get_offsets().shape    # (점 개수, 2)
df["a"].corr(df["b"])                    # 상관계수
```
pandas는 축 이름을 열 이름으로 붙이니, 한글 열이면 영어로 바꿔 줍니다.""",
        "title": "공부시간과 점수",
        "level": "중",
        "prompt": DATA_DESC + "\n- x는 `공부시간`, y는 `점수`인 산점도를 `ax5`에 그리시오. (빈칸 3개)\n- x축 이름 `\"study hours\"`, y축 이름 `\"score\"`, 제목 `\"Study vs score\"`를 다시오.\n- 두 열의 상관계수를 `r`에 저장하시오(소수 셋째 자리 반올림). (빈칸 1개)",
        **_mk(HEAD_S + '\nfig5, ax5 = plt.subplots()\nscores.plot(kind="«scatter»", x="«공부시간»", y="«점수»", ax=ax5)\nax5.set_xlabel("study hours")\nax5.set_ylabel("score")\nax5.set_title("Study vs score")\nr = round(float(scores["공부시간"].«corr»(scores["점수"])), 3)\n'),
        "check": 'check("점 묶음 개수", len(ax5.collections), 1)\ncheck("점 개수", int(ax5.collections[0].get_offsets().shape[0]), 180)\ncheck("x축 이름", ax5.get_xlabel(), "study hours")\ncheck("y축 이름", ax5.get_ylabel(), "score")\ncheck("상관계수", r, 0.811)\n',
        "explain": "산점도는 점 180개가 `collections` 하나에 담깁니다. 선 그래프처럼 `ax5.lines`를 세면 0개라는 점이 헷갈리기 쉽습니다. 상관계수가 양수이고 꽤 크다면 '공부시간이 길수록 점수가 높은 경향'을 그림과 숫자로 함께 확인한 것입니다. 상관은 경향일 뿐 원인을 말해 주지는 않습니다.",
        "hints": [
            "산점도 종류 이름, x축에 쓸 열 이름, y축에 쓸 열 이름, 두 Series 사이 상관계수를 구하는 메서드입니다.",
            "빈칸은 차례로 `scatter`, `공부시간`, `점수`, `corr`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 한 그림에 여러 칸: `plt.subplots(행, 열)`
`plt.subplots(1, 2)`는 가로로 Axes 2칸을 만들고, 축들을 배열로 돌려줍니다. 풀어서 받으면 칸마다 이름을 붙일 수 있습니다.

```python
fig, (left, right) = plt.subplots(1, 2, figsize=(10, 4))
s1.plot(kind="bar", ax=left)
s2.plot(kind="hist", ax=right)
len(fig.axes)        # 2
```
`figsize=(가로, 세로)`는 인치 단위 그림 크기입니다.""",
        "title": "왼쪽은 막대, 오른쪽은 히스토그램",
        "level": "중",
        "prompt": DATA_DESC + "\n- 가로 2칸짜리 그림 `fig6`을 만들고 축을 `left`, `right`로 받으시오. (빈칸 2개)\n- `left`: 과목별 학생 수(과목 이름 순 정렬)를 막대로 그리고 제목 `\"Students per subject\"`를 다시오. (빈칸 1개)\n- `right`: `공부시간`을 구간 6개 히스토그램으로 그리고 제목 `\"Study hours\"`를 다시오.",
        **_mk(HEAD_S + '\nfig6, (left, right) = plt.subplots(«1», «2», figsize=(10, 4))\ncounts = scores["과목"].value_counts().«sort_index»()\ncounts.plot(kind="bar", ax=left)\nleft.set_title("Students per subject")\nleft.set_xlabel("subject")  # pandas가 붙인 한글 이름(과목)을 영어로\nscores["공부시간"].plot(kind="hist", bins=6, ax=right)\nright.set_title("Study hours")\n'),
        "check": 'check("칸 개수", len(fig6.axes), 2)\ncheck("칸 제목", [a.get_title() for a in fig6.axes], ["Students per subject", "Study hours"])\ncheck("왼쪽 막대 높이", [int(p.get_height()) for p in left.patches], [76, 53, 51])\ncheck("오른쪽 막대 개수", len(right.patches), 6)\n',
        "explain": "`plt.subplots(1, 2)`는 1행 2열입니다. `(2, 1)`로 쓰면 위아래 배치가 됩니다. 채점은 칸 수와 제목만 보므로 통과하지만, 문제에서 원한 가로 2칸과 다릅니다. `value_counts()`는 개수가 많은 순이라 막대 순서가 데이터에 따라 달라지고 개수가 같으면 순서를 장담할 수 없으므로, `sort_index()`로 과목 이름 순(`english, math, science`)으로 고정했습니다.",
        "hints": [
            "행 수와 열 수(가로 2칸), 그리고 인덱스(과목 이름) 순서로 정렬하는 메서드입니다.",
            "빈칸은 차례로 `1`, `2`, `sort_index`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 선 두 개와 범례 직접 붙이기
`ax.plot(x, y, label="이름")`처럼 선마다 `label`을 주고 마지막에 `ax.legend()`를 부르면 그 이름으로 범례가 만들어집니다. `linestyle="--"`는 점선입니다.

```python
fig, ax = plt.subplots()
ax.plot(x, y, label="raw")
ax.plot(x, y_smooth, label="smooth", linestyle="--")
ax.legend()
```
이동평균에 `min_periods=1`을 주면 앞부분도 `NaN` 없이 그려집니다.""",
        "title": "합계와 3개월 이동평균",
        "level": "상",
        "prompt": DATA_DESC + "\n- `월`을 날짜 인덱스로 읽은 `visits`에서 `web`과 `app`을 더한 `total`을 만드시오.\n- `total`의 3개월 이동평균(`min_periods=1`)을 `trend`로 만드시오.\n- 그림판 `fig7, ax7`에 `total`(범례 이름 `\"total\"`)과 `trend`(범례 이름 `\"3-month avg\"`, 점선 `\"--\"`)를 **이 순서로** `ax7.plot`으로 그리고 범례를 표시하시오.\n- 제목 `\"Total visits\"`, y축 이름 `\"visits\"`를 다시오.",
        "stub": HEAD_VT + "\n# 직접 작성\n",
        "solution": HEAD_VT + '\ntotal = visits["web"] + visits["app"]\ntrend = total.rolling(3, min_periods=1).mean()\n\nfig7, ax7 = plt.subplots()\nax7.plot(visits.index, total, label="total")\nax7.plot(visits.index, trend, label="3-month avg", linestyle="--")\nax7.set_title("Total visits")\nax7.set_ylabel("visits")\nax7.legend()\n',
        "check": 'check("선 개수", len(ax7.lines), 2)\ncheck("범례", [t.get_text() for t in ax7.get_legend().get_texts()], ["total", "3-month avg"])\ncheck("제목", ax7.get_title(), "Total visits")\ncheck("둘째 선 모양", ax7.lines[1].get_linestyle(), "--")\ncheck("이동평균 값", [round(float(v), 1) for v in ax7.lines[1].get_ydata()], [4423.0, 4775.0, 4828.7, 5237.7, 5437.7, 6032.7, 6372.0, 6770.3, 6988.0, 7515.3, 8190.0, 8807.0])\n',
        "explain": "`total`은 열끼리 더한 Series, `trend`는 그 3개월 이동평균입니다. `min_periods=1`이 없으면 1·2월이 `NaN`이라 선이 3월부터 시작하고 채점 값도 달라집니다. 선마다 `label`을 준 뒤 `ax7.legend()`를 불러야 범례가 생깁니다. 이동평균선은 매달의 오르내림을 눌러 주어, 한 해 동안 방문이 꾸준히 늘었는지 한눈에 보여 줍니다.",
        "hints": [
            "`total = visits[\"web\"] + visits[\"app\"]`, `trend = total.rolling(3, min_periods=1).mean()`. `ax7.plot(x, y, label=...)`을 두 번 부르고 `ax7.legend()`로 마무리합니다.",
            "`fig7, ax7 = plt.subplots()` 뒤 `ax7.plot(visits.index, total, label=\"total\")`, `ax7.plot(visits.index, trend, label=\"3-month avg\", linestyle=\"--\")`, `ax7.set_title(\"Total visits\")`, `ax7.set_ylabel(\"visits\")`, `ax7.legend()`",
        ],
    },
]
