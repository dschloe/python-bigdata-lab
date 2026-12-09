"""pandas 입문 1: Series·DataFrame 기초 (창작 문제)"""
import re

import numpy as np
import pandas as pd

SLUG = "p0_01_series_dataframe"
TITLE = "pandas 입문 · 1. Series와 DataFrame 기초"
INTRO = """\
**유형:** pandas 입문(작업형 준비) · **도구:** pandas
**진행 방식:**
1. 개념 설명을 읽고 **Instructions**(소문항)를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 사용자 코딩` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 문제마다 데이터를 새로 읽으므로 순서와 상관없이 풀 수 있습니다.

> 모든 데이터는 직접 만든 **가상 자료**입니다. **예상 시간:** 30분"""


def _mk(t):
    """«정답» 표시가 있는 템플릿에서 정답 코드와 빈칸(____) 코드를 함께 만든다."""
    return {"solution": re.sub(r"«(.*?)»", r"\1", t), "stub": re.sub(r"«(.*?)»", "____", t)}


def generate(outdir):
    rng = np.random.default_rng(2001)
    n = 120
    df = pd.DataFrame(
        {
            "학생ID": [f"S{i:03d}" for i in range(1, n + 1)],
            "반": rng.choice(list("ABCD"), n),
            "성별": rng.choice(["남", "여"], n),
            "국어": np.clip(np.round(rng.normal(76, 12, n)), 0, 100).astype(int),
            "영어": np.clip(np.round(rng.normal(72, 14, n)), 0, 100).astype(int),
            "수학": np.clip(np.round(rng.normal(70, 18, n)), 0, 100).astype(int),
            "과학": np.clip(np.round(rng.normal(74, 15, n)), 0, 100).astype(int),
        }
    )
    df.to_csv(outdir / "exam_results.csv", index=False, encoding="utf-8")


DATA_DESC = "제공된 데이터(exam_results.csv)는 가상의 학교 학생 120명의 4과목 시험 성적에 관한 자료이다."
HEAD = 'import pandas as pd\n\ndf = pd.read_csv("data/exam_results.csv")\n'

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 DataFrame의 크기 `shape`
`df.shape`는 `(행 수, 열 수)` 튜플입니다. 인덱스 `[0]`은 행, `[1]`은 열입니다.

```python
df = pd.DataFrame({"a": [1, 2, 3], "b": [4, 5, 6]})
df.shape       # (3, 2)
df.shape[0]    # 3
```""",
        "title": "행과 열의 개수",
        "level": "하",
        "prompt": DATA_DESC + "\n- ① 데이터의 행(학생) 수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 데이터의 열(컬럼) 수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)",
        **_mk(HEAD.replace("«", "") + "ans1_rows = df.shape[«0»]\nans1_cols = df.shape[«1»]\n"),
        "check": 'check("① 행 개수", ans1_rows, {a})\ncheck("② 열 개수", ans1_cols, {b})\n',
        "explain": "학생 120명, 컬럼 7개(학생ID, 반, 성별, 국어, 영어, 수학, 과학)입니다.",
        "hints": [
            "`shape`는 (행 수, 열 수) 순서입니다. 행은 몇 번째 위치, 열은 몇 번째 위치일까요?",
            "첫 번째 빈칸은 `0`, 두 번째 빈칸은 `1`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 열 하나는 Series
`df["열이름"]`으로 꺼낸 한 열은 **Series**입니다. `mean()`, `max()`, `min()`, `sum()` 같은 집계 메서드를 바로 쓸 수 있습니다.

```python
s = df["a"]
s.mean()   # 평균
s.max()    # 최댓값
```""",
        "title": "한 열의 평균과 최댓값",
        "level": "하",
        "prompt": DATA_DESC + "\n- ① `수학` 점수의 평균을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림\n- ② `수학` 점수의 최댓값을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)",
        **_mk(HEAD + 's = df["수학"]\nans2_mean = round(s.«mean»(), 1)\nans2_max = int(s.«max»())\n'),
        "check": 'check("① 수학 평균", ans2_mean, {a})\ncheck("② 수학 최댓값", ans2_max, {b})\n',
        "explain": "`df[\"수학\"]`은 Series이고, `mean()`과 `max()`로 바로 집계합니다.",
        "hints": [
            "평균과 최댓값을 구하는 Series 메서드 이름은 영어 그대로입니다.",
            "첫 번째 빈칸은 `mean`, 두 번째 빈칸은 `max`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 기초통계 `describe`
`describe()`는 개수·평균·표준편차·최솟값·사분위수·최댓값을 한 번에 표로 돌려줍니다. 결과의 인덱스는 `count`, `mean`, `std`, `min`, `25%`, `50%`, `75%`, `max`입니다.

```python
d = df[["a", "b"]].describe()
d.loc["std", "a"]    # a의 표준편차
d.loc["75%", "b"]    # b의 3사분위수
```""",
        "title": "describe로 표준편차와 3사분위수",
        "level": "하",
        "prompt": DATA_DESC + "\n- ① `국어`의 표준편차를 구하시오. (빈칸 2개)  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림\n- ② `영어`의 3사분위수(75%)를 구하시오.  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림",
        **_mk(HEAD + 'desc = df[["국어", "영어", "수학"]].«describe»()\nans3_std = round(desc.loc["«std»", "국어"], 2)\nans3_q3 = round(desc.loc["75%", "영어"], 1)\n'),
        "check": 'check("① 국어 표준편차", ans3_std, {a})\ncheck("② 영어 3사분위수", ans3_q3, {b})\n',
        "explain": "`describe()` 결과의 행 이름(`std`, `75%`)으로 `loc`를 써서 원하는 통계량을 꺼냅니다.",
        "hints": [
            "첫 번째 빈칸은 기초통계를 한 번에 요약하는 메서드, 두 번째 빈칸은 표준편차의 약자입니다.",
            "첫 번째 빈칸은 `describe`, 두 번째 빈칸은 `std`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 자료형으로 열 고르기 `select_dtypes`
`select_dtypes(include=...)`는 지정한 자료형의 열만, `exclude=...`는 그 자료형을 뺀 열만 남깁니다. 숫자 열은 `"number"`로 지정합니다. `df.dtypes`로 각 열의 자료형을 볼 수 있습니다.

```python
df.dtypes                                   # 열별 자료형
df.select_dtypes(include="number").shape[1] # 숫자 열 개수
```""",
        "title": "숫자 열과 나머지 열의 개수",
        "level": "중",
        "prompt": DATA_DESC + "\n- ① 숫자형 컬럼의 개수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 숫자형이 아닌 컬럼의 개수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)",
        **_mk(HEAD + 'ans4_num = df.select_dtypes(include="«number»").shape[1]\nans4_other = df.select_dtypes(exclude="«number»").shape[1]\n'),
        "check": 'check("① 숫자형 컬럼 수", ans4_num, {a})\ncheck("② 숫자형 아닌 컬럼 수", ans4_other, {b})\n',
        "explain": "국어·영어·수학·과학 4개가 숫자형이고, 학생ID·반·성별 3개가 숫자가 아닙니다.",
        "hints": [
            "숫자형을 가리키는 자료형 이름은 영어 `number`입니다. 따옴표로 감싸서 쓰세요.",
            "두 빈칸 모두 `number`입니다. 위쪽은 `include`, 아래쪽은 `exclude`로 사용됩니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 여러 열 선택과 새 열 만들기
열 여러 개는 **이중 대괄호** `df[["a", "b"]]`로 고릅니다. 행 방향(가로) 합계는 `sum(axis=1)`, 열 방향(세로)은 `axis=0`(기본)입니다. 새 열은 `df["새열"] = ...`로 만듭니다.

```python
df["합"] = df[["a", "b"]].sum(axis=1)
df["합"].max()
```""",
        "title": "총점 열 만들기",
        "level": "중",
        "prompt": DATA_DESC + "\n- 네 과목 점수를 더한 `합계` 열을 만드시오. (빈칸 1개)\n- ① `합계`의 최댓값을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)\n- ② `합계`의 평균을 구하시오.  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림",
        **_mk(HEAD + 'df["합계"] = df[["국어", "영어", "수학", "과학"]].sum(axis=«1»)\nans5_max = int(df["합계"].«max»())\nans5_mean = round(df["합계"].mean(), 2)\n'),
        "check": 'check("① 합계 최댓값", ans5_max, {a})\ncheck("② 합계 평균", ans5_mean, {b})\n',
        "explain": "`sum(axis=1)`은 각 행(학생)마다 선택한 열을 가로로 더합니다.",
        "hints": [
            "학생마다(가로 방향) 더하려면 axis에 어떤 값을 줘야 할까요? 최댓값을 구하는 메서드는?",
            "첫 번째 빈칸은 `1`, 두 번째 빈칸은 `max`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 열 전체에 집계하면 Series가 된다
`df[[...]].mean()`은 **열마다** 평균을 구해 열 이름을 인덱스로 가진 Series를 돌려줍니다. 이 Series에 다시 `max()`, `min()`을 쓸 수 있습니다.

```python
means = df[["a", "b", "c"]].mean()
means.max() - means.min()   # 가장 큰 평균과 작은 평균의 차
```""",
        "title": "과목별 평균의 최고와 격차",
        "level": "중",
        "prompt": DATA_DESC + "\n- 네 과목의 평균을 과목별로 구하시오.\n- ① 과목별 평균 중 가장 높은 값을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림\n- ② 가장 높은 평균과 가장 낮은 평균의 차이를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림",
        **_mk(HEAD + 'means = df[["국어", "영어", "수학", "과학"]].mean()\nans6_best = round(means.«max»(), 2)\nans6_gap = round(means.max() - means.«min»(), 2)\n'),
        "check": 'check("① 최고 과목 평균", ans6_best, {a})\ncheck("② 최고-최저 격차", ans6_gap, {b})\n',
        "explain": "과목별 평균 Series에서 최댓값과 최솟값을 뽑아 차이를 구합니다.",
        "hints": [
            "첫 빈칸은 가장 큰 값, 둘째 빈칸은 가장 작은 값을 돌려주는 메서드입니다.",
            "첫 번째 빈칸은 `max`, 두 번째 빈칸은 `min`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 불리언으로 세기
비교 결과(`>=`)는 True/False Series입니다. `sum()`은 True의 개수, 이중 DataFrame에서는 `sum().sum()`으로 전체 True 개수를 셉니다.

```python
(df["a"] >= 80).sum()                 # 80 이상인 행 수
(df[["a", "b"]] == 100).sum().sum()   # 두 열 전체에서 100의 개수
```""",
        "title": "우수 학생 수와 만점 횟수",
        "level": "상",
        "prompt": DATA_DESC + "\n- ① 국어·영어·수학 **세 과목 평균**이 80점 이상인 학생 수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 네 과목 전체에서 100점(만점)을 받은 횟수의 합계를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)",
        "stub": HEAD + "\n# 사용자 코딩\n",
        "solution": HEAD + '\navg3 = df[["국어", "영어", "수학"]].mean(axis=1)\nans7_count = int((avg3 >= 80).sum())\nans7_perfect = int((df[["국어", "영어", "수학", "과학"]] == 100).sum().sum())\n',
        "check": 'check("① 세 과목 평균 80 이상", ans7_count, {a})\ncheck("② 만점 횟수", ans7_perfect, {b})\n',
        "explain": "행 방향 평균(`mean(axis=1)`)을 기준값과 비교해 True를 세고, 표 전체의 `== 100` 결과는 `sum().sum()`으로 셉니다.",
        "hints": [
            "학생마다 세 과목 평균을 먼저 구하세요(`axis=1`). 그 Series를 80과 비교해 True 개수를 세면 됩니다.",
            "① `avg3 = df[[...]].mean(axis=1)` 뒤 `int((avg3 >= 80).sum())`, ② `(df[[네 과목]] == 100).sum().sum()`",
        ],
    },
]

# <EXP> (tools 스크립트가 정답 코드를 실행해 자동으로 채우는 기대값)
_EXP = [
    {'a': 120, 'b': 7},
    {'a': 70.2, 'b': 100},
    {'a': 10.84, 'b': 78.2},
    {'a': 4, 'b': 3},
    {'a': 354, 'b': 286.09},
    {'a': 75.2, 'b': 6.33},
    {'a': 24, 'b': 14},
]
# </EXP>
for _p, _e in zip(PROBLEMS, _EXP):
    _p["check"] = _p["check"].format(**{k: repr(v) for k, v in _e.items()})
