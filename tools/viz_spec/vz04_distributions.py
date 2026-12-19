"""시각화 트랙 4: 분포 보기, 히스토그램과 상자 그림 (창작 문제, 가상 자료)"""
import re

import numpy as np
import pandas as pd

SLUG = "vz04_distributions"
TITLE = "4. 분포 보기: 히스토그램과 상자 그림"
PACKAGES = ["numpy", "pandas", "matplotlib"]
INTRO = """\
**목표:** 값이 어떻게 퍼져 있는지(분포)를 `ax.hist`와 `ax.boxplot`으로 봅니다. 구간(`bins`, `range`)을 정하고, `hist`가 돌려주는 도수와 경계를 읽고, `density=True`로 넓이가 1인 히스토그램을 만들고, 두 집단을 반투명하게 겹쳐 비교합니다. 상자 그림에서 중앙값을 꺼내고, 구간 수에 따라 같은 자료가 다르게 보인다는 것을 확인합니다.
**유형:** 시각화 트랙 · **도구:** numpy, pandas, matplotlib
**진행 방식:**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 직접 작성` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다.

> 채점은 `hist`가 돌려준 도수·경계와 `ax.patches`(막대), 상자 그림의 선 객체를 읽어서 합니다. 그림 속 글자는 영어로 씁니다.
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
    rng = np.random.default_rng(9404)
    spec = [("walk", 70, 14, 4), ("bike", 60, 21, 5), ("bus", 90, 45, 7), ("subway", 80, 40, 5)]
    modes, minutes = [], []
    for name, n, mu, sd in spec:
        modes += [name] * n
        minutes.append(np.clip(rng.normal(mu, sd, n), 3, 75).round(1))
    df = pd.DataFrame({"mode": modes, "minutes": np.concatenate(minutes)})
    df = df.sample(frac=1, random_state=4).reset_index(drop=True)
    df.insert(0, "student", [f"S{i:03d}" for i in range(1, len(df) + 1)])
    df.to_csv(outdir / "commute_times.csv", index=False, encoding="utf-8")


DATA_DESC = "제공된 데이터(commute_times.csv)는 어느 대학 학생 300명의 통학 시간(가상)이다. `student`(학생 번호), `mode`(통학 수단: `walk`·`bike`·`bus`·`subway`), `minutes`(편도 통학 시간, 분) 열이 있다."
HEAD = 'import matplotlib.pyplot as plt\nimport pandas as pd\n\ncommute = pd.read_csv("data/commute_times.csv")\n'
PEAKS = 'import matplotlib.pyplot as plt\nimport numpy as np\nimport pandas as pd\n\n\ndef count_peaks(counts):\n    """양옆 막대보다 높은 막대(봉우리)의 개수. 양 끝 바깥은 0으로 본다."""\n    c = np.r_[0, counts, 0]\n    return int(((c[1:-1] > c[:-2]) & (c[1:-1] > c[2:])).sum())\n\n'

P1 = HEAD + '\nfig1, ax1 = plt.subplots()\ncounts1, edges1, _ = ax1.«hist»(commute["minutes"], bins=«8», range=(0, «80»))\nax1.set_xlabel("minutes")\nax1.set_ylabel("students")\n\nwidest_bin = float(edges1[«counts1.argmax()»])\n'
P2 = HEAD + 'import numpy as np\n\nfig2, ax2 = plt.subplots()\ncounts2, edges2, _ = ax2.hist(commute["minutes"], bins=16, range=(0, 80), «density»=«True»)\nax2.set_ylabel("density")\n\narea = float((counts2 * np.«diff»(edges2)).sum())\n'
P3 = HEAD + 'import numpy as np\n\nbus = commute.loc[commute["mode"] == "bus", "minutes"]\nsubway = commute.loc[commute["mode"] == "subway", "minutes"]\nedges = np.arange(0, 81, 5)\n\nfig3, ax3 = plt.subplots()\nax3.hist(bus, bins=edges, alpha=«0.5», label="bus")\nax3.hist(subway, bins=«edges», alpha=0.5, label="«subway»")\nax3.«legend»()\nax3.set_xlabel("minutes")\n'
P4 = HEAD + '\nmodes = ["walk", "bike", "bus", "subway"]\ngroups = [commute.loc[commute["mode"] == m, "minutes"].to_numpy() for m in modes]\n\nfig4, ax4 = plt.subplots()\nbp = ax4.«boxplot»(groups)\nax4.set_xticks([1, 2, 3, 4], «modes»)\nax4.set_ylabel("minutes")\n\nmedians = [float(line.get_ydata()[0]) for line in bp["«medians»"]]\n'
P5_SOL = PEAKS + 'commute = pd.read_csv("data/commute_times.csv")\n\nfig5, (ax5a, ax5b) = plt.subplots(1, 2, figsize=(10, 3.5))\ncounts_coarse, _, _ = ax5a.hist(commute["minutes"], bins=4, range=(0, 80))\ncounts_fine, _, _ = ax5b.hist(commute["minutes"], bins=16, range=(0, 80))\nax5a.set_title("4 bins")\nax5b.set_title("16 bins")\n\npeaks_coarse = count_peaks(counts_coarse)\npeaks_fine = count_peaks(counts_fine)\n'

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 히스토그램: 구간을 나누고 센다
히스토그램은 값의 범위를 같은 너비의 **구간(bin)**으로 자르고, 구간마다 값이 몇 개 들어가는지(**도수**)를 막대 높이로 그린 그림입니다.

```python
counts, edges, patches = ax.hist(x, bins=5, range=(0, 50))
# edges : [0, 10, 20, 30, 40, 50]  ← 구간 5개, 경계 6개
# counts: 구간마다 센 개수 5개
```
- `bins`: 구간 개수. 경계는 언제나 구간보다 하나 많습니다.
- `range`: 자를 범위. 주지 않으면 **자료의 최솟값~최댓값**을 자르므로 경계가 3.7, 12.06 … 처럼 어중간한 수가 되고, 다른 그림과 구간을 맞춰 비교할 수도 없습니다.
- 각 구간은 왼쪽 끝을 포함하고 오른쪽 끝을 뺍니다(마지막 구간만 양 끝 포함).

`hist`는 그림만 그리는 게 아니라 **센 결과를 돌려줍니다.** 그림을 보고 어림하는 대신 숫자로 확인할 수 있습니다.""",
        "title": "통학 시간 히스토그램",
        "level": "하",
        "prompt": DATA_DESC + "\n- `ax1`에 `minutes`의 히스토그램을 0~80분 범위, 10분 너비 구간으로 그리고 도수와 경계를 `counts1`, `edges1`에 받으시오. (빈칸 3개)\n- 학생이 가장 많은 구간의 **왼쪽 경계**를 `widest_bin`에 저장하시오. (빈칸 1개)",
        **_mk(P1),
        "wrong": _wrong(P1, ", range=(0, 80)", ""),
        "check": 'check("막대 개수", len(ax1.patches), 8)\ncheck("구간 경계", [float(v) for v in edges1], [0.0, 10.0, 20.0, 30.0, 40.0, 50.0, 60.0, 70.0, 80.0])\ncheck("도수", [int(v) for v in counts1], [7, 77, 43, 62, 91, 18, 2, 0])\ncheck("가장 많은 구간의 왼쪽 경계", widest_bin, 40.0)\n',
        "explain": "0~80분을 10분씩 8구간으로 자르면 경계가 0, 10, …, 80으로 깔끔하고, '40분대 학생이 가장 많다'처럼 바로 말로 옮길 수 있습니다. `range`를 빼도 오류 없이 막대 8개가 그려지지만, 경계가 최솟값 7.4분에서 시작하는 어중간한 수가 되어 막대가 어느 '분대'를 뜻하는지 읽기 어렵습니다. `argmax()`는 가장 큰 도수의 위치를 주고, 같은 위치의 `edges1` 값이 그 구간의 왼쪽 끝입니다.",
        "hints": [
            "히스토그램 메서드, 80분을 10분씩 나눈 구간 수, 범위의 오른쪽 끝, 그리고 `counts1`에서 가장 큰 값의 위치를 주는 식입니다.",
            "빈칸은 차례로 `hist`, `8`, `80`, `counts1.argmax()`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 `density=True`: 높이를 '밀도'로
도수 히스토그램은 높이가 개수라서, 학생 수가 다른 두 집단을 비교하면 큰 집단의 막대가 그냥 큽니다. `density=True`를 주면 높이를

> 밀도 = (그 구간의 개수) ÷ (전체 개수 × 구간 너비)

로 바꿉니다. 그러면 **막대 넓이(높이 × 너비)의 합이 1**이 되고, 막대 넓이가 곧 '그 구간에 들어갈 비율'이 됩니다.

```python
counts, edges, _ = ax.hist(x, bins=10, range=(0, 50), density=True)
(counts * np.diff(edges)).sum()      # 1.0
```
`np.diff(edges)`는 이웃한 경계의 차, 곧 구간 너비들입니다. 높이 0.03은 '3%'가 아니라 '1분당 3%'라는 뜻이라, 너비 5분짜리 구간이면 그 구간 비율은 15%입니다.""",
        "title": "넓이가 1인 히스토그램",
        "level": "하",
        "prompt": DATA_DESC + "\n- `ax2`에 0~80분, 16구간 히스토그램을 **밀도**로 그리시오. (빈칸 2개)\n- 막대 넓이(높이 × 구간 너비)의 합을 `area`에 저장하시오. (빈칸 1개)",
        **_mk(P2),
        "wrong": _wrong(P2, "density=True", "density=False"),
        "check": 'check("막대 개수", len(ax2.patches), 16)\ncheck("넓이의 합", round(area, 6), 1.0)\ncheck("가장 높은 막대", round(float(max(counts2)), 4), 0.036)\n',
        "explain": "밀도로 바꾸면 막대 넓이의 합이 정확히 1이라, 넓이를 그대로 비율로 읽을 수 있습니다. `density=False`(기본값)로 두면 그림 모양은 똑같고 세로축 숫자만 달라서 차이를 알아보기 어렵지만, 넓이의 합은 학생 수 × 구간 너비 = 300 × 5 = 1500이 됩니다. 모양이 같으니 '아무거나 써도 된다'고 생각하기 쉬운데, 크기가 다른 두 집단을 겹쳐 비교할 때는 밀도여야 공정합니다.",
        "hints": [
            "높이를 밀도로 바꾸는 `hist`의 인자 이름과 값, 그리고 이웃한 경계의 차를 구하는 numpy 함수입니다.",
            "빈칸은 차례로 `density`, `True`, `diff`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 두 집단 겹쳐 그리기: 같은 구간, 반투명
두 집단의 분포를 한 축에 겹칠 때 지켜야 할 것이 둘 있습니다.

1. **구간을 똑같이** 맞춥니다. `bins`에 숫자 대신 **경계 배열**을 주면 두 히스토그램이 같은 칸을 씁니다. 숫자만 주면 각자 자기 최솟값~최댓값을 잘라 칸이 어긋납니다.
2. `alpha`(0~1, 불투명도)를 낮춰 뒤의 막대가 비쳐 보이게 합니다.

```python
edges = np.arange(0, 61, 5)      # 0, 5, ..., 60
ax.hist(a, bins=edges, alpha=0.5, label="A")
ax.hist(b, bins=edges, alpha=0.5, label="B")
ax.patches[0].get_alpha()        # 0.5
```
막대는 그린 순서대로 `ax.patches`에 쌓입니다. 구간이 12개면 첫 집단이 0~11번, 둘째 집단이 12~23번입니다.""",
        "title": "버스와 지하철 비교",
        "level": "중",
        "prompt": DATA_DESC + "\n- 5분 간격 경계 `edges`(0~80)로 버스(`bus`)와 지하철(`subway`) 통학 시간 히스토그램을 `ax3`에 **이 순서로** 겹쳐 그리시오. 둘 다 불투명도 0.5, 이름은 `\"bus\"`, `\"subway\"`로 한다. (빈칸 3개)\n- 범례를 표시하시오. (빈칸 1개)",
        **_mk(P3),
        "wrong": _wrong(P3, "ax3.hist(subway, bins=edges", "ax3.hist(subway, bins=16"),
        "check": 'check("막대 개수", len(ax3.patches), 32)\ncheck("지하철 첫 막대의 왼쪽 끝", round(float(ax3.patches[16].get_x()), 2), 0.0)\ncheck("지하철 막대 너비", round(float(ax3.patches[16].get_width()), 2), 5.0)\ncheck("불투명도", [ax3.patches[0].get_alpha(), ax3.patches[16].get_alpha()], [0.5, 0.5])\ncheck("범례", [t.get_text() for t in ax3.get_legend().get_texts()], ["bus", "subway"])\n',
        "explain": "같은 경계를 쓰면 두 집단의 막대가 같은 칸에 겹쳐, 지하철이 35~45분에 몰려 있고 버스는 더 넓게 퍼져 있다는 것이 칸 단위로 비교됩니다. 지하철에 `bins=16`처럼 숫자만 주면 막대 수(16개)는 맞아 보이지만 지하철 자료의 최솟값~최댓값을 잘라서 막대 너비와 위치가 버스와 어긋납니다. 겹친 그림에서는 칸이 어긋난 것을 눈으로 알아채기 어려워 위치를 직접 확인했습니다.",
        "hints": [
            "불투명도 숫자, 지하철에도 같은 경계 배열, 둘째 이름표, 범례를 켜는 메서드입니다.",
            "빈칸은 차례로 `0.5`, `edges`, `subway`, `legend`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 상자 그림: 다섯 숫자로 요약
상자 그림(box plot)은 분포를 다섯 숫자로 줄여 보여 줍니다.

- 상자 아래 끝 = 1사분위수(Q1, 하위 25%), 위 끝 = 3사분위수(Q3, 하위 75%)
- 상자 안 가로선 = **중앙값**(하위 50%)
- 수염 = 상자에서 1.5 × (Q3 − Q1) 안에 있는 가장 먼 값까지, 그 밖의 점은 따로 찍힘(이상값 후보)

```python
bp = ax.boxplot([a, b, c])       # 집단마다 상자 하나, x 위치는 1, 2, 3
bp.keys()     # 'boxes', 'medians', 'whiskers', 'caps', 'fliers', ...
bp["medians"][0].get_ydata()     # 첫 상자의 중앙값 선: [m, m]
ax.set_xticks([1, 2, 3], ["a", "b", "c"])
```
`ax.boxplot`은 선 객체들을 사전으로 돌려줍니다. `"boxes"`의 선은 상자 테두리라서 그 y값은 Q1부터 시작합니다. 중앙값은 `"medians"`에 있습니다.

상자 그림은 여러 집단을 **나란히** 비교하기 좋지만, 봉우리가 두 개인 분포도 상자 하나로 보여 줘서 모양은 숨깁니다.""",
        "title": "통학 수단별 상자 그림",
        "level": "중",
        "prompt": DATA_DESC + "\n- 통학 수단별 `minutes`를 모은 `groups`로 `ax4`에 상자 그림을 그리고, 반환값을 `bp`에 받으시오. (빈칸 1개)\n- x축 눈금 1~4에 통학 수단 이름을 다시오. (빈칸 1개)\n- 네 상자의 중앙값을 `bp`에서 꺼내 `medians`에 저장하시오. (빈칸 1개)",
        **_mk(P4),
        "wrong": _wrong(P4, 'bp["medians"]', 'bp["boxes"]'),
        "check": 'check("중앙값 선 개수", len(bp["medians"]), 4)\ncheck("중앙값", [round(m, 2) for m in medians], [14.3, 22.2, 44.7, 39.95])\ncheck("직접 구한 중앙값과 같은가", [round(m, 2) for m in medians] == [round(float(pd.Series(g).median()), 2) for g in groups], True)\ncheck("눈금 이름", [t.get_text() for t in ax4.get_xticklabels()], ["walk", "bike", "bus", "subway"])\n',
        "explain": "`bp[\"medians\"]`의 선은 높이가 일정한 가로선이라 `get_ydata()[0]`이 곧 중앙값이고, `median()`으로 직접 구한 값과 같습니다. `bp[\"boxes\"]`는 '상자'라는 이름 때문에 가운데 값이 들어 있을 것 같지만, 상자 테두리 선이어서 첫 y값은 Q1(하위 25%)입니다. 그림에서는 걷기·자전거가 15~22분, 버스·지하철이 40분대로 두 무리로 나뉘고, 버스의 상자가 가장 길어 통학 시간이 가장 들쭉날쭉합니다.",
        "hints": [
            "상자 그림을 그리는 `ax`의 메서드, 눈금 이름으로 쓸 목록, 그리고 중앙값 선이 들어 있는 사전의 키입니다.",
            "빈칸은 차례로 `boxplot`, `modes`, `medians`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 구간 수가 그림을 바꾼다
같은 자료라도 `bins`를 몇으로 하느냐에 따라 전혀 다른 이야기를 하는 그림이 됩니다.

- 구간이 **너무 적으면** 서로 다른 무리가 한 막대에 합쳐져, 봉우리가 둘인 분포가 하나처럼 보입니다.
- 구간이 **너무 많으면** 막대마다 몇 개씩만 들어가 들쭉날쭉한 잡음이 봉우리처럼 보입니다.

정답인 구간 수는 없습니다. 몇 가지로 바꿔 그려 보고, **어느 구간 수에서도 유지되는 특징**을 자료의 성질로 받아들이는 것이 안전합니다. 아래 `count_peaks`는 '양옆 막대보다 높은 막대'를 세는 간단한 함수입니다.

```python
fig, (axa, axb) = plt.subplots(1, 2)   # 한 종이에 축 두 칸
```""",
        "title": "봉우리는 몇 개인가",
        "level": "상",
        "prompt": DATA_DESC + "\n- 가로 10, 세로 3.5인치 종이에 축 두 칸 `fig5, (ax5a, ax5b)`를 가로로 만드시오.\n- 왼쪽 `ax5a`에는 0~80분을 **4구간**, 오른쪽 `ax5b`에는 같은 범위를 **16구간**으로 나눈 `minutes` 히스토그램을 그리고, 도수를 각각 `counts_coarse`, `counts_fine`에 받으시오.\n- 제목을 각각 `\"4 bins\"`, `\"16 bins\"`로 다시오.\n- `count_peaks`로 두 히스토그램의 봉우리 수를 세어 `peaks_coarse`, `peaks_fine`에 저장하시오.",
        "stub": PEAKS + "# 직접 작성\n",
        "solution": P5_SOL,
        "wrong": P5_SOL.replace('ax5b.hist(commute["minutes"], bins=16', 'ax5b.hist(commute["minutes"], bins=4'),
        "check": 'check("축 개수", len(fig5.axes), 2)\ncheck("왼쪽 도수", [int(v) for v in counts_coarse], [84, 105, 109, 2])\ncheck("오른쪽 막대 개수", len(ax5b.patches), 16)\ncheck("4구간 봉우리 수", peaks_coarse, 1)\ncheck("16구간 봉우리 수", peaks_fine, 2)\ncheck("제목", [ax5a.get_title(), ax5b.get_title()], ["4 bins", "16 bins"])\n',
        "explain": "4구간(20분 너비)에서는 걷기·자전거 무리와 버스·지하철 무리가 이웃 막대에 섞여 봉우리가 하나로 보이지만, 16구간(5분 너비)에서는 10~15분 구간과 40~45분 구간에 봉우리가 둘 있다는 것이 드러납니다. 앞 문제의 상자 그림에서 본 '두 무리'가 전체 분포에서도 보이는 것입니다. 오른쪽 그림을 복사해 쓰면서 `bins=4`를 고치지 않으면 두 그림이 똑같아져 '봉우리 하나'라는 잘못된 결론을 확인하는 셈이 됩니다.",
        "hints": [
            "`plt.subplots(1, 2, figsize=(10, 3.5))`, `counts_coarse, _, _ = ax5a.hist(..., bins=4, range=(0, 80))`, 오른쪽은 `bins=16`, 그리고 `count_peaks(...)` 두 번.",
            "`fig5, (ax5a, ax5b) = plt.subplots(1, 2, figsize=(10, 3.5))`, `counts_coarse, _, _ = ax5a.hist(commute[\"minutes\"], bins=4, range=(0, 80))`, `counts_fine, _, _ = ax5b.hist(commute[\"minutes\"], bins=16, range=(0, 80))`, `ax5a.set_title(\"4 bins\")`, `ax5b.set_title(\"16 bins\")`, `peaks_coarse = count_peaks(counts_coarse)`, `peaks_fine = count_peaks(counts_fine)`",
        ],
    },
]
