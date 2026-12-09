"""pandas 입문 3: 결측·중복·변환·파생변수·문자열 (창작 문제)"""
import re

import numpy as np
import pandas as pd

SLUG = "p0_03_clean_transform"
TITLE = "pandas 입문 · 3. 데이터 정제와 변환"
INTRO = """\
**유형:** pandas 입문(작업형 준비) · **도구:** pandas, numpy
**진행 방식:**
1. 개념 설명을 읽고 **Instructions**(소문항)를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 사용자 코딩` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 문제마다 데이터를 새로 읽으므로 순서와 상관없이 풀 수 있습니다.

> 모든 데이터는 직접 만든 **가상 자료**입니다. 데이터에는 결측치와 중복이 일부러 들어 있습니다. **예상 시간:** 35분"""


def _mk(t):
    return {"solution": re.sub(r"«(.*?)»", r"\1", t), "stub": re.sub(r"«(.*?)»", "____", t)}


def generate(outdir):
    rng = np.random.default_rng(2003)
    n = 150
    depts = ["영업", "개발", "인사", "마케팅"]
    first = ["김", "이", "박", "최", "정"]
    df = pd.DataFrame(
        {
            "사번": [f"E{i:03d}" for i in range(1, n + 1)],
            "이름": [f"{rng.choice(first)}{rng.choice(['민수','지영','현우','서연','도윤','하은'])}" for _ in range(n)],
            "부서": rng.choice(depts, n),
            "나이": rng.integers(24, 60, n).astype(float),
            "연봉": (rng.normal(4800, 900, n)).round(0),
            "입사일": pd.to_datetime("2015-01-01") + pd.to_timedelta(rng.integers(0, 3000, n), unit="D"),
            "이메일": [f"user{i:03d}@{rng.choice(['corp.com','mail.net'])}" for i in range(1, n + 1)],
            "점수": rng.choice(["72", "85", "90", "64", "78", "95"], n),
        }
    )
    df["입사일"] = df["입사일"].dt.strftime("%Y-%m-%d")
    df.loc[rng.choice(n, 15, replace=False), "나이"] = np.nan
    df.loc[rng.choice(n, 12, replace=False), "연봉"] = np.nan
    df.loc[rng.choice(n, 6, replace=False), "부서"] = np.nan
    dup = df.iloc[rng.choice(n, 10, replace=False)]
    df = pd.concat([df, dup], ignore_index=True)
    df.to_csv(outdir / "employees.csv", index=False, encoding="utf-8")


DATA_DESC = "제공된 데이터(employees.csv)는 가상의 회사 직원 정보에 관한 자료이다."
HEAD = 'import numpy as np\nimport pandas as pd\n\ndf = pd.read_csv("data/employees.csv")\n'

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 결측치 확인과 제거
`isna().sum()`은 열별 결측 개수, `dropna()`는 결측이 있는 행을 지웁니다. `subset=[열]`로 특정 열의 결측만 기준 삼을 수 있습니다.

```python
df.isna().sum()
df.dropna(subset=["x"]).shape[0]
```""",
        "title": "결측치 세기와 제거",
        "level": "하",
        "prompt": DATA_DESC + "\n- ① `나이` 컬럼의 결측치 개수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)\n- ② `연봉`에 결측치가 있는 행을 제거했을 때의 행 수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)",
        **_mk(HEAD + 'ans1_na = int(df["나이"].isna().«sum»())\nans1_rows = len(df.«dropna»(subset=["연봉"]))\n'),
        "check": 'check("① 나이 결측 개수", ans1_na, {a})\ncheck("② 연봉 결측 제거 후 행 수", ans1_rows, {b})\n',
        "explain": "`isna().sum()`으로 개수를, `dropna(subset=[...])`로 해당 열 결측 행만 제거합니다.",
        "hints": [
            "첫 빈칸은 True 개수를 세는 집계, 둘째 빈칸은 결측 행을 지우는 메서드입니다.",
            "첫 번째 빈칸은 `sum`, 두 번째 빈칸은 `dropna`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 결측치 채우기 `fillna`
평균 `mean()` 또는 중앙값 `median()`으로 채울 수 있습니다. 결과를 열에 **다시 대입**해야 합니다.

```python
df["x"] = df["x"].fillna(df["x"].mean())
```""",
        "title": "평균·중앙값으로 채우기",
        "level": "하",
        "prompt": DATA_DESC + "\n- ① `나이`의 결측치를 `나이`의 평균으로 채운 뒤, `나이`의 표준편차를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림\n- ② `연봉`의 결측치를 `연봉`의 중앙값으로 채운 뒤, `연봉`의 평균을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림",
        **_mk(HEAD + 'df["나이"] = df["나이"].fillna(df["나이"].«mean»())\nans2_std = round(df["나이"].std(), 2)\ndf["연봉"] = df["연봉"].fillna(df["연봉"].«median»())\nans2_mean = round(df["연봉"].mean(), 1)\n'),
        "check": 'check("① 평균 대체 후 나이 표준편차", ans2_std, {a})\ncheck("② 중앙값 대체 후 연봉 평균", ans2_mean, {b})\n',
        "explain": "채울 값의 계산(`mean()`, `median()`)은 결측을 제외하고 이뤄집니다.",
        "hints": [
            "첫 빈칸은 평균, 둘째 빈칸은 가운데 값을 구하는 메서드입니다.",
            "첫 번째 빈칸은 `mean`, 두 번째 빈칸은 `median`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 중복 행
`duplicated()`는 앞에 같은 행이 이미 있으면 True, `drop_duplicates()`는 중복을 제거해 첫 행만 남깁니다.

```python
df.duplicated().sum()          # 중복 행 개수
df.drop_duplicates().shape[0]  # 중복 제거 후 행 수
```""",
        "title": "중복 행 처리",
        "level": "중",
        "prompt": DATA_DESC + "\n- ① 완전히 같은 중복 행의 개수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 중복을 제거한 뒤 `부서`가 '개발'인 직원 수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)",
        **_mk(HEAD + 'ans3_dup = int(df.«duplicated»().sum())\nnodup = df.«drop_duplicates»()\nans3_dev = int((nodup["부서"] == "개발").sum())\n'),
        "check": 'check("① 중복 행 개수", ans3_dup, {a})\ncheck("② 중복 제거 후 개발 직원 수", ans3_dev, {b})\n',
        "explain": "`duplicated().sum()`이 중복 개수, `drop_duplicates()`가 제거 결과입니다.",
        "hints": [
            "중복인지 판단하는 메서드와 중복을 제거하는 메서드의 이름은 서로 비슷합니다.",
            "첫 번째 빈칸은 `duplicated`, 두 번째 빈칸은 `drop_duplicates`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 자료형 변환과 날짜
- `astype(int)`: 정수로 변환, `pd.to_numeric(s)`: 숫자로 변환
- `pd.to_datetime(s)`로 날짜형을 만들면 `.dt.year`, `.dt.month`, `.dt.dayofweek`(월=0)을 쓸 수 있습니다.

```python
df["n"] = df["n"].astype(int)
d = pd.to_datetime(df["date"])
d.dt.year.max()
```""",
        "title": "형 변환과 날짜 다루기",
        "level": "중",
        "prompt": DATA_DESC + "\n- `점수` 컬럼은 문자열로 저장되어 있다. 정수로 변환한 뒤:\n- ① `점수`의 평균을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림\n- `입사일`을 날짜형으로 바꾼 뒤:\n- ② 2020년 이후(2020년 포함)에 입사한 행의 수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)",
        **_mk(HEAD + 'df["점수"] = df["점수"].«astype»(int)\nans4_score = round(df["점수"].mean(), 2)\ndf["입사일"] = pd.«to_datetime»(df["입사일"])\nans4_recent = int((df["입사일"].dt.«year» >= 2020).sum())\n'),
        "check": 'check("① 점수 평균", ans4_score, {a})\ncheck("② 2020년 이후 입사 수", ans4_recent, {b})\n',
        "explain": "문자열 숫자는 `astype(int)`, 날짜 문자열은 `to_datetime` 후 `.dt.year` 등으로 꺼냅니다.",
        "hints": [
            "정수로 바꾸는 메서드, 날짜형으로 바꾸는 pandas 함수, 연도를 꺼내는 `.dt` 속성을 차례로 떠올려보세요.",
            "빈칸 순서대로 `astype`, `to_datetime`, `year`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 파생변수: `np.where`와 `apply`
- `np.where(조건, 참일 때, 거짓일 때)`는 벡터 연산으로 새 열을 만듭니다.
- `apply(함수)`는 값 하나씩 함수를 적용합니다.
- 구간 나누기는 `pd.cut(s, bins=[...], labels=[...], right=False)`입니다.

```python
df["g"] = np.where(df["x"] >= 50, "high", "low")
df["y"] = df["x"].apply(lambda v: v * 2)
```""",
        "title": "파생변수 만들기",
        "level": "중",
        "prompt": DATA_DESC + "\n- `나이` 결측치를 중앙값으로 채우시오.\n- `연봉` 결측치는 0으로 채우시오.\n- ① `나이`가 40 이상이면 '시니어', 아니면 '주니어'인 `직급군` 열을 만들고, '시니어' 직원 수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)\n- ② `연봉`을 12로 나눈 `월급` 열을 `apply`와 lambda로 만들고, `월급`의 평균을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림",
        **_mk(HEAD + 'df["나이"] = df["나이"].fillna(df["나이"].median())\ndf["연봉"] = df["연봉"].fillna(0)\ndf["직급군"] = np.«where»(df["나이"] >= 40, "시니어", "주니어")\nans5_senior = int((df["직급군"] == "시니어").sum())\ndf["월급"] = df["연봉"].«apply»(lambda v: v / 12)\nans5_month = round(df["월급"].mean(), 1)\n'),
        "check": 'check("① 시니어 직원 수", ans5_senior, {a})\ncheck("② 월급 평균", ans5_month, {b})\n',
        "explain": "`np.where`는 조건 분기, `apply`는 각 값에 함수 적용입니다.",
        "hints": [
            "조건에 따라 두 값 중 하나를 고르는 numpy 함수와, 값마다 함수를 적용하는 Series 메서드입니다.",
            "첫 번째 빈칸은 `where`, 두 번째 빈칸은 `apply`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 문자열 메서드 `str.*`
Series에 `.str`을 붙이면 문자열 메서드를 한꺼번에 적용합니다: `str.contains("a")`, `str.startswith("a")`, `str.split("@")`, `str.len()`, `str.replace(a, b)`. 이 메서드들은 **결측에 NaN**을 돌려주므로 결측이 없는지 확인하세요.

```python
df["mail"].str.split("@").str[1]      # 도메인
df["name"].str.startswith("김").sum() # 김씨 수
```""",
        "title": "문자열 다루기",
        "level": "상",
        "prompt": DATA_DESC + "\n- ① `이메일`의 도메인이 'corp.com'인 행의 수를 구하시오. (중복 제거 전 전체 데이터 기준)  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 중복을 제거한 뒤 `이름`이 '김'으로 시작하는 직원 수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ③ 중복을 제거한 뒤, `부서` 결측치를 '미정'으로 채우고 '미정'인 직원 수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)",
        "stub": HEAD + "\n# 사용자 코딩\n",
        "solution": HEAD + '\ndomain = df["이메일"].str.split("@").str[1]\nans6_corp = int((domain == "corp.com").sum())\n\nnodup = df.drop_duplicates().copy()\nans6_kim = int(nodup["이름"].str.startswith("김").sum())\n\nnodup["부서"] = nodup["부서"].fillna("미정")\nans6_tbd = int((nodup["부서"] == "미정").sum())\n',
        "check": 'check("① corp.com 이메일 수", ans6_corp, {a})\ncheck("② 김씨 직원 수", ans6_kim, {b})\ncheck("③ 부서 미정 직원 수", ans6_tbd, {c})\n',
        "explain": "`str.split(\"@\").str[1]`은 도메인, `str.startswith`는 시작 문자 판별입니다. 중복 제거는 `drop_duplicates()`입니다.",
        "hints": [
            "① `@`로 쪼개고 `.str[1]`로 뒷부분을 꺼냅니다. ② 먼저 `drop_duplicates()`, 그다음 `str.startswith(\"김\")`. ③ `fillna(\"미정\")` 후 개수를 셉니다.",
            "① `df[\"이메일\"].str.split(\"@\").str[1] == \"corp.com\"`의 합, ② `nodup[\"이름\"].str.startswith(\"김\").sum()`, ③ `nodup[\"부서\"].fillna(\"미정\") == \"미정\"`의 합",
        ],
    },
]

# <EXP> (정답 코드를 실행해 자동으로 채우는 기대값)
_EXP = [
    {'a': 17, 'b': 147},
    {'a': 9.54, 'b': 4694.0},
    {'a': 10, 'b': 34},
    {'a': 80.33, 'b': 67},
    {'a': 67, 'b': 359.1},
    {'a': 83, 'b': 26, 'c': 6},
]
# </EXP>
for _p, _e in zip(PROBLEMS, _EXP):
    _p["check"] = _p["check"].format(**{k: repr(v) for k, v in _e.items()})
