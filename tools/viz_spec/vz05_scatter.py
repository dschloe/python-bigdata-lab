"""시각화 트랙 5: 산점도와 관계 (창작 문제, 가상 자료)"""
import re

import numpy as np
import pandas as pd

SLUG = "vz05_scatter"
TITLE = "5. 산점도와 관계"
PACKAGES = ["numpy", "pandas", "matplotlib"]
INTRO = """\
**목표:** 두 변수의 관계를 `ax.scatter`로 그립니다. 점의 크기(`s`)와 색(`c`, `cmap`)으로 셋째·넷째 변수를 얹고 `fig.colorbar`로 색 막대를 붙입니다. `np.polyfit`으로 구한 추세선을 점 위에 겹치고, 추세에서 가장 벗어난 점에 `ax.annotate`로 화살표를 답니다. 마지막으로 상관계수 하나만 보고는 관계를 알 수 없다는 것을 그림으로 확인합니다.
**유형:** 시각화 트랙 · **도구:** numpy, pandas, matplotlib
**진행 방식:**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 직접 작성` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다.

> 채점은 `ax.collections[0]`(점 묶음)의 좌표·크기·색 값, `ax.lines`, `ax.texts`, `fig.axes`를 읽어서 합니다. 그림 속 글자는 영어로 씁니다.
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
    rng = np.random.default_rng(9505)
    n = 120
    study = rng.uniform(1, 10, n).round(1)
    sleep = rng.uniform(4.5, 9.5, n).round(1)
    absences = rng.integers(0, 7, n)
    score = 38 + 5 * study - 3 * (sleep - 7) ** 2 - 1.5 * absences + rng.normal(0, 4, n)
    score[57], study[57], sleep[57], absences[57] = 30, 9.4, 7.1, 1  # 추세에서 크게 벗어난 학생 한 명
    pd.DataFrame(
        {
            "student": [f"S{i:03d}" for i in range(1, n + 1)],
            "study_hours": study,
            "sleep_hours": sleep,
            "absences": absences,
            "score": np.clip(score, 0, 100).round(0).astype(int),
        }
    ).to_csv(outdir / "study_sleep.csv", index=False, encoding="utf-8")


DATA_DESC = "제공된 데이터(study_sleep.csv)는 어느 교양 수업 수강생 120명의 기록(가상)이다. `student`(학생 번호), `study_hours`(시험 전 주의 하루 평균 공부 시간), `sleep_hours`(하루 평균 수면 시간), `absences`(결석 횟수), `score`(기말 점수) 열이 있다."
HEAD = 'import matplotlib.pyplot as plt\nimport pandas as pd\n\nstudents = pd.read_csv("data/study_sleep.csv")\n'

P1 = HEAD + '\nfig1, ax1 = plt.subplots()\nax1.«scatter»(students["«study_hours»"], students["«score»"])\nax1.set_xlabel("study hours per day")\nax1.set_ylabel("final score")\n'
P2 = HEAD + '\nfig2, ax2 = plt.subplots()\npts = ax2.scatter(\n    students["study_hours"], students["score"],\n    s=students["«absences»"] * 20 + 10,\n    c=students["«sleep_hours»"], cmap="«viridis»",\n)\nfig2.«colorbar»(pts, ax=ax2, label="sleep hours")\nax2.set_xlabel("study hours per day")\n'
P3 = HEAD + 'import numpy as np\n\nx = students["study_hours"]\ny = students["score"]\nslope, intercept = np.polyfit(x, y, «1»)\nxs = np.linspace(x.min(), x.max(), 50)\n\nfig3, ax3 = plt.subplots()\nax3.scatter(x, y, alpha=0.6)\nax3.«plot»(xs, «slope» * xs + «intercept», color="red")\nax3.set_xlabel("study hours per day")\n'
P4 = HEAD + 'import numpy as np\n\nx = students["study_hours"]\ny = students["score"]\nslope, intercept = np.polyfit(x, y, 1)\nresid = y - (slope * x + intercept)\ni = resid.«abs»().«idxmax»()\n\nfig4, ax4 = plt.subplots()\nax4.scatter(x, y, alpha=0.6)\nax4.«annotate»(\n    students.loc[i, "student"],\n    xy=(x[i], y[i]),\n    xytext=(x[i] - 3, y[i] - 5),\n    arrowprops=dict(arrowstyle="->"),\n)\noutlier = students.loc[i, "«student»"]\n'
P5_SOL = 'import matplotlib.pyplot as plt\nimport numpy as np\nimport pandas as pd\n\nstudents = pd.read_csv("data/study_sleep.csv")\nr_study = float(np.corrcoef(students["study_hours"], students["score"])[0, 1])\nr_sleep = float(np.corrcoef(students["sleep_hours"], students["score"])[0, 1])\n\nfig5, (ax5a, ax5b) = plt.subplots(1, 2, figsize=(10, 4), sharey=True)\nax5a.scatter(students["study_hours"], students["score"], s=12)\nax5b.scatter(students["sleep_hours"], students["score"], s=12)\nax5a.set_title(f"study: r = {r_study:.2f}")\nax5b.set_title(f"sleep: r = {r_sleep:.2f}")\n'

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 산점도: 한 사람이 점 하나
산점도(scatter plot)는 관측 하나(여기서는 학생 한 명)를 **(x값, y값) 위치의 점 하나**로 찍은 그림입니다. 점들이 이루는 모양으로 두 변수의 관계(함께 커지는지, 상관없는지, 곡선인지)를 봅니다.

```python
pts = ax.scatter(df["a"], df["b"])
ax.collections[0].get_offsets()   # 점 좌표들, 모양 (점 개수, 2), 각 행이 [x, y]
```
`ax.plot`처럼 점을 잇지 않는 이유는 학생들 사이에 순서가 없기 때문입니다. 산점도의 점들은 `ax.lines`가 아니라 `ax.collections`에 **한 묶음**으로 들어갑니다.

원인으로 생각하는 변수(공부 시간)를 x에, 결과로 생각하는 변수(점수)를 y에 두는 것이 관례입니다. 바꿔 그리면 같은 점들이 대각선으로 뒤집혀, 읽는 사람이 '점수가 공부 시간을 정한다'고 읽게 됩니다.""",
        "title": "공부 시간과 점수",
        "level": "하",
        "prompt": DATA_DESC + "\n- `ax1`에 `study_hours`를 가로축, `score`를 세로축으로 한 산점도를 그리시오. (빈칸 3개)",
        **_mk(P1),
        "wrong": _wrong(P1, 'students["study_hours"], students["score"])', 'students["score"], students["study_hours"])'),
        "check": 'check("점 묶음 개수", len(ax1.collections), 1)\ncheck("점 개수", len(ax1.collections[0].get_offsets()), 120)\ncheck("첫 점의 좌표", [float(v) for v in ax1.collections[0].get_offsets()[0]], [1.8, 33.0])\ncheck("x축 이름", ax1.get_xlabel(), "study hours per day")\n',
        "explain": "학생 120명이 점 120개가 되었고, 오른쪽으로 갈수록 점이 올라가는 모양에서 '공부를 많이 한 학생이 대체로 점수가 높다'가 보입니다. x와 y를 바꿔 넣어도 오류는 나지 않고 축 이름은 그대로라, 그림은 '가로축이 공부 시간'이라고 말하면서 실제로는 점수를 가로로 깔아 놓은 거짓 그림이 됩니다. 첫 점의 좌표를 꺼내 보면 바로 드러납니다.",
        "hints": [
            "점을 찍는 `ax`의 메서드, 가로축에 둘 열, 세로축에 둘 열입니다.",
            "빈칸은 차례로 `scatter`, `study_hours`, `score`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 크기와 색으로 변수 더 얹기: `s`, `c`, `cmap`, `colorbar`
점의 위치는 두 변수만 보여 줍니다. 크기와 색을 쓰면 변수를 더 얹을 수 있습니다.

- `s`: 점의 **넓이**(포인트²). 값에 비례하게 주되, 0이면 점이 사라지므로 작은 수를 더해 둡니다.
- `c`: 점마다 숫자 하나. `cmap`(색 지도)이 그 숫자를 색으로 바꿉니다. `"viridis"`는 어두운 보라 → 밝은 노랑으로 밝기가 고르게 변해, 흑백으로 인쇄해도 순서가 읽힙니다.
- `fig.colorbar(점묶음, ax=ax)`: 어떤 색이 어떤 숫자인지 알려 주는 색 막대. 색 막대는 **새 축 하나**로 종이에 붙으므로 `fig.axes`가 2개가 됩니다.

```python
pts = ax.scatter(x, y, s=w * 10 + 5, c=z, cmap="viridis")
fig.colorbar(pts, ax=ax, label="z")
pts.get_sizes()[:3], pts.get_array()[:3], pts.get_cmap().name
```
색은 미세한 차이를 읽기 어렵고, 크기는 더 어렵습니다. 그래서 가장 중요한 관계는 **위치(x, y)**에 두고, 크기·색에는 보조 정보를 둡니다.""",
        "title": "결석은 크기, 수면은 색",
        "level": "하",
        "prompt": DATA_DESC + "\n- `ax2`에 공부 시간–점수 산점도를 그리되, 점 크기는 `absences × 20 + 10`, 색은 `sleep_hours`로 하고 색 지도는 `\"viridis\"`로 하시오. (빈칸 3개)\n- 색 막대를 붙이시오. (빈칸 1개)",
        **_mk(P2),
        "wrong": _wrong(P2, 's=students["absences"] * 20 + 10,\n    c=students["sleep_hours"]', 's=students["sleep_hours"] * 20 + 10,\n    c=students["absences"]'),
        "check": 'check("축 개수(색 막대 포함)", len(fig2.axes), 2)\ncheck("색 지도", pts.get_cmap().name, "viridis")\ncheck("처음 세 점의 크기", [float(v) for v in pts.get_sizes()[:3]], [130.0, 130.0, 30.0])\ncheck("처음 세 점의 색 값", [float(v) for v in pts.get_array()[:3]], [6.5, 6.8, 5.3])\n',
        "explain": "결석이 많은 학생일수록 점이 크고, 잠을 많이 잔 학생일수록 점이 밝습니다. 색 막대가 붙어 `fig2.axes`가 2개가 되었습니다. `s`와 `c`에 줄 열을 바꿔 넣어도 그림은 그럴듯하게 나오고, 색 막대 이름표도 'sleep hours' 그대로라 틀린 것을 알아채기 어렵습니다. 그래서 점 크기와 색 값을 `get_sizes()`, `get_array()`로 직접 꺼내 확인했습니다.",
        "hints": [
            "크기에 쓸 열(결석), 색에 쓸 열(수면), 색 지도 이름, 그리고 색 막대를 붙이는 `fig`의 메서드입니다.",
            "빈칸은 차례로 `absences`, `sleep_hours`, `viridis`, `colorbar`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 추세선 겹치기: `np.polyfit`
점들 사이로 직선 하나를 긋고 싶다면, 각 점에서 직선까지의 **세로 거리 제곱의 합**이 가장 작은 직선(최소제곱 직선)을 씁니다. `np.polyfit(x, y, 1)`이 그 직선의 기울기와 절편을 줍니다(마지막 인자 1은 '1차식').

```python
slope, intercept = np.polyfit(x, y, 1)      # y ≈ slope * x + intercept
xs = np.linspace(x.min(), x.max(), 50)
ax.scatter(x, y)
ax.plot(xs, slope * xs + intercept)          # 점 위에 선을 겹침
```
'세로 거리'를 줄이는 직선이라 x와 y를 바꾸면 다른 직선이 나옵니다. **y를 x로 예측**하는 선을 원하면 `polyfit(x, y, 1)` 순서를 지켜야 합니다.

기울기는 'x가 1 늘 때 y가 평균적으로 얼마나 느는가'입니다. 여기서는 '하루 공부 1시간당 점수 몇 점'으로 읽습니다.""",
        "title": "점 위에 추세선",
        "level": "중",
        "prompt": DATA_DESC + "\n- `np.polyfit`으로 공부 시간(`x`)으로 점수(`y`)를 예측하는 직선의 기울기와 절편을 구하시오. (빈칸 1개)\n- `ax3`에 산점도를 그리고, 그 위에 빨간 추세선을 겹치시오. (빈칸 3개)",
        **_mk(P3),
        "wrong": _wrong(P3, "np.polyfit(x, y, 1)", "np.polyfit(y, x, 1)"),
        "check": 'check("점 묶음 개수", len(ax3.collections), 1)\ncheck("선 개수", len(ax3.lines), 1)\ncheck("기울기", round(float(slope), 3), 5.269)\ncheck("절편", round(float(intercept), 3), 25.391)\ncheck("선의 오른쪽 끝 높이", round(float(ax3.lines[0].get_ydata()[-1]), 2), 78.08)\n',
        "explain": "기울기가 약 5.27이라서 '하루 공부가 1시간 늘 때 점수가 평균 5점 남짓 높다'고 읽습니다. `polyfit(y, x, 1)`처럼 순서를 바꾸면 '점수로 공부 시간을 예측하는' 직선의 계수가 나오는데, 그 숫자를 그대로 `slope * xs + intercept`에 넣으면 점들과 전혀 맞지 않는 선이 그려집니다. 두 직선은 서로 역수 관계도 아니라는 점(세로 거리를 줄이는 방향이 다르므로)도 기억해 두세요.",
        "hints": [
            "1차식의 차수, 선을 긋는 `ax`의 메서드, 직선식에 들어갈 기울기와 절편 변수입니다.",
            "빈칸은 차례로 `1`, `plot`, `slope`, `intercept`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 튀는 점에 이름표: `ax.annotate`
추세에서 크게 벗어난 점은 읽는 사람이 꼭 봐야 할 점입니다. 직선과의 세로 차이를 **잔차**(residual)라고 합니다.

> 잔차 = 실제 y − 직선이 예측한 y

잔차가 음수면 예측보다 낮은 점, 양수면 높은 점입니다. '가장 많이 벗어난 점'은 부호와 상관없이 **절댓값**이 가장 큰 점입니다.

```python
i = resid.abs().idxmax()            # 절댓값이 가장 큰 행의 인덱스
ax.annotate("note", xy=(x[i], y[i]),            # 화살표 끝: 가리킬 점
            xytext=(x[i] - 2, y[i] + 5),         # 글자 위치
            arrowprops=dict(arrowstyle="->"))
ax.texts[0].get_text(), ax.texts[0].xy           # 'note', (가리킨 좌표)
```
`annotate`로 단 글자는 `ax.texts`에 들어가고, 가리키는 좌표를 `.xy`로 기억합니다.""",
        "title": "추세에서 가장 벗어난 학생",
        "level": "중",
        "prompt": DATA_DESC + "\n- 추세선에 대한 잔차 `resid`에서 **절댓값이 가장 큰** 행의 인덱스를 `i`에 저장하시오. (빈칸 2개)\n- `ax4`에 그 학생의 번호를 글자로, 그 점을 화살표로 가리키는 주석을 다시오. (빈칸 1개)\n- 그 학생의 번호를 `outlier`에 저장하시오. (빈칸 1개)",
        **_mk(P4),
        "wrong": _wrong(P4, "resid.abs().idxmax()", "resid.idxmax()"),
        "check": 'check("주석 개수", len(ax4.texts), 1)\ncheck("주석 글자", ax4.texts[0].get_text(), "S058")\ncheck("화살표가 가리키는 점", [float(v) for v in ax4.texts[0].xy], [9.4, 30.0])\ncheck("벗어난 학생", outlier, "S058")\n',
        "explain": "S058 학생은 하루 9시간 넘게 공부했는데 점수가 30점으로, 추세선 예측보다 45점쯤 낮습니다. `abs()` 없이 `idxmax()`만 쓰면 '예측보다 가장 높은' 학생을 고르게 되어, 정작 아래로 크게 벗어난 학생을 놓칩니다. 이 학생은 시험 당일 사정이 있었을 수도, 기록이 잘못됐을 수도 있습니다. 그림에 표시해 두는 것은 지우자는 뜻이 아니라 '따로 확인할 점'이라고 알리는 것입니다.",
        "hints": [
            "부호를 떼는 메서드, 가장 큰 값의 인덱스를 주는 메서드, 화살표 주석을 다는 `ax`의 메서드, 학생 번호가 있는 열 이름입니다.",
            "빈칸은 차례로 `abs`, `idxmax`, `annotate`, `student`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 상관계수만 믿지 말고 그려 보기
피어슨 상관계수 r은 두 변수가 **직선 관계**에 얼마나 가까운지를 −1~1로 잰 값입니다. `np.corrcoef(a, b)`는 2×2 행렬을 돌려주는데, 대각선 `[0, 0]`, `[1, 1]`은 자기 자신과의 상관이라 언제나 1이고, 우리가 원하는 값은 `[0, 1]`입니다.

```python
np.corrcoef(a, b)          # [[1, r], [r, 1]]
r = np.corrcoef(a, b)[0, 1]
```
r이 0에 가깝다는 것은 '직선 관계가 약하다'는 뜻이지 '관계가 없다'는 뜻이 아닙니다. 가운데가 볼록한 곡선 관계는 왼쪽 절반의 오르막과 오른쪽 절반의 내리막이 서로 지워져 r이 0 가까이 나옵니다. 그래서 **r을 보고하기 전에 반드시 산점도를 먼저 봅니다.**

```python
fig, (axa, axb) = plt.subplots(1, 2, sharey=True)   # 두 칸이 세로축 범위를 공유
```""",
        "title": "r이 작아도 관계는 있다",
        "level": "상",
        "prompt": DATA_DESC + "\n- `study_hours`와 `score`의 상관계수를 `r_study`, `sleep_hours`와 `score`의 상관계수를 `r_sleep`에 `float`로 저장하시오.\n- 가로 10, 세로 4인치 종이에 세로축을 공유하는 축 두 칸 `fig5, (ax5a, ax5b)`를 가로로 만드시오.\n- 왼쪽에 공부 시간–점수, 오른쪽에 수면 시간–점수 산점도를 점 크기 12로 그리시오.\n- 제목을 각각 `f\"study: r = {r_study:.2f}\"`, `f\"sleep: r = {r_sleep:.2f}\"`로 다시오.",
        "stub": "import matplotlib.pyplot as plt\nimport numpy as np\nimport pandas as pd\n\n# 직접 작성\n",
        "solution": P5_SOL,
        "wrong": P5_SOL.replace('np.corrcoef(students["sleep_hours"], students["score"])[0, 1]', 'np.corrcoef(students["sleep_hours"], students["score"])[0, 0]'),
        "check": 'check("축 개수", len(fig5.axes), 2)\ncheck("r_study", round(r_study, 3), 0.85)\ncheck("r_sleep", round(r_sleep, 3), 0.01)\ncheck("제목", [ax5a.get_title(), ax5b.get_title()], ["study: r = 0.85", "sleep: r = 0.01"])\ncheck("오른쪽 점의 x는 수면 시간", [float(v) for v in ax5b.collections[0].get_offsets()[:2, 0]], [6.5, 6.8])\n',
        "explain": "공부 시간은 r = 0.85로 뚜렷한 직선 관계이고, 수면 시간은 r = 0.01로 거의 0입니다. 그런데 오른쪽 그림을 보면 7시간 안팎에서 점수가 가장 높고 양쪽으로 갈수록 낮아지는 **산 모양** 관계가 분명합니다. r만 봤다면 '수면은 점수와 상관없다'는 틀린 결론을 냈을 것입니다. `[0, 0]`을 꺼내면 자기 자신과의 상관이라 언제나 1.00이 나오는데, '수면과 점수가 완벽히 비례한다'는 정반대의 틀린 제목이 붙습니다.",
        "hints": [
            "`np.corrcoef(a, b)[0, 1]`을 두 번, `plt.subplots(1, 2, figsize=(10, 4), sharey=True)`, `scatter(..., s=12)` 두 번, f-문자열 제목 두 개.",
            "`r_study = float(np.corrcoef(students[\"study_hours\"], students[\"score\"])[0, 1])`, `r_sleep = float(np.corrcoef(students[\"sleep_hours\"], students[\"score\"])[0, 1])`, `fig5, (ax5a, ax5b) = plt.subplots(1, 2, figsize=(10, 4), sharey=True)`, `ax5a.scatter(students[\"study_hours\"], students[\"score\"], s=12)`, `ax5b.scatter(students[\"sleep_hours\"], students[\"score\"], s=12)`, 그리고 `ax5a.set_title(f\"study: r = {r_study:.2f}\")`, `ax5b.set_title(f\"sleep: r = {r_sleep:.2f}\")`",
        ],
    },
]
