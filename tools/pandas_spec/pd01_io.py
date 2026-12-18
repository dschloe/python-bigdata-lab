"""pandas 트랙 1: 데이터 읽고 쓰기 (창작 문제)"""
import re

import numpy as np
import pandas as pd

SLUG = "pd01_io"
TITLE = "1. 데이터 읽고 쓰기"
INTRO = """\
**목표:** `read_csv`의 옵션(`sep`, `usecols`, `dtype`, `parse_dates`, `na_values`, `encoding`)으로 파일을 **처음부터 제대로** 읽고, `to_csv`로 저장한 뒤 다시 읽어 확인하며, 문자열로 된 CSV·JSON도 `StringIO`로 읽습니다.
**진행 방식:**
1. 개념 설명을 읽고 **Instructions**(소문항)를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 사용자 코딩` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 문제마다 데이터를 새로 읽으므로 순서와 상관없이 풀 수 있습니다.

> 모든 데이터는 직접 만든 **가상 자료**입니다. `branch_visits.csv`는 일부러 세미콜론(`;`)으로 구분하고, 빈 값을 `-`·`없음`으로 적어 두었습니다. **예상 시간:** 35분"""


def _mk(t):
    return {"solution": re.sub(r"«(.*?)»", r"\1", t), "stub": re.sub(r"«(.*?)»", "____", t)}


def generate(outdir):
    rng = np.random.default_rng(3101)

    # 1) 회원 명부: 평범한 쉼표 구분 CSV
    n = 200
    members = pd.DataFrame(
        {
            "회원ID": [f"C{i:04d}" for i in range(1, n + 1)],
            "가입일": (pd.to_datetime("2022-01-01") + pd.to_timedelta(rng.integers(0, 900, n), unit="D")).strftime("%Y-%m-%d"),
            "나이": rng.integers(17, 66, n),
            "등급": rng.choice(["일반", "실버", "골드"], n, p=[0.6, 0.3, 0.1]),
            "지역": rng.choice(["서울", "경기", "부산", "대전", "광주"], n),
            "포인트": (rng.integers(0, 500, n) * 10).astype(float),
        }
    )
    members.loc[rng.choice(n, 14, replace=False), "포인트"] = np.nan
    members.to_csv(outdir / "members.csv", index=False, encoding="utf-8")

    # 2) 지점 방문 기록: 세미콜론 구분, 앞자리 0이 있는 코드, '-'/'없음' 결측 표기
    m = 120
    codes = ["003", "007", "012", "045"]
    names = {"003": "강남", "007": "홍대", "012": "판교", "045": "해운대"}
    code = rng.choice(codes, m)
    visits = pd.DataFrame(
        {
            "날짜": (pd.to_datetime("2024-01-01") + pd.to_timedelta(np.sort(rng.integers(0, 91, m)), unit="D")).strftime("%Y-%m-%d"),
            "지점코드": code,
            "지점명": [names[c] for c in code],
            "방문자": rng.integers(40, 400, m).astype(str),
            "매출": (rng.integers(30, 900, m) * 1000).astype(str),
            "비고": rng.choice(["", "행사", "우천", ""], m),
        }
    )
    visits.loc[rng.choice(m, 7, replace=False), "방문자"] = "없음"
    visits.loc[rng.choice(m, 9, replace=False), "매출"] = "-"
    visits.to_csv(outdir / "branch_visits.csv", index=False, sep=";", encoding="utf-8")


DATA_DESC = "제공된 데이터 중 (members.csv)는 가상의 멤버십 회원 200명의 명부(쉼표 구분), (branch_visits.csv)는 가상의 매장 4곳의 1~3월 일별 방문 기록 120건(세미콜론 구분)이다."
HEAD = "import pandas as pd\n\n"

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 읽자마자 확인하는 습관: `head`, `shape`, `info`
파일을 읽은 뒤에는 곧바로 계산하지 말고 **모양부터 봅니다.**

- `df.head()` : 앞 5행. 열 이름과 값이 제대로 나뉘었는지 눈으로 확인
- `df.shape` : (행 수, 열 수) 튜플
- `df.info()` : 열마다 **결측이 아닌 값의 개수**(Non-Null Count)와 자료형
- `df["열"].count()` : 그 열에서 결측이 아닌 값의 개수 (`info`에 나오는 숫자와 같습니다)

```python
df = pd.read_csv("data/sample.csv", encoding="utf-8")
df.head()
df.shape          # (120, 6)
df["점수"].count()  # 결측을 뺀 개수
```
`encoding`은 파일의 글자 저장 방식입니다. 요즘 파일은 대부분 `"utf-8"`이고, 오래된 한글 윈도우 엑셀에서 저장한 CSV는 `"cp949"`로 읽어야 글자가 깨지지 않습니다.""",
        "title": "읽고 모양부터 보기",
        "level": "하",
        "prompt": DATA_DESC + "\n- `members.csv`를 `encoding=\"utf-8\"`로 읽어 `mem`에 담으시오. (빈칸 1개)\n- ① `mem`의 (행 수, 열 수)를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 튜플 `(행, 열)`\n- ② `포인트` 열에서 결측이 아닌 값의 개수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)",
        **_mk(HEAD + 'mem = pd.«read_csv»("data/members.csv", encoding="utf-8")\nmem.info()\nans1_shape = mem.«shape»\nans1_points = int(mem["포인트"].«count»())\n'),
        "check": 'check("① (행, 열)", ans1_shape, {a})\ncheck("② 포인트 결측 아닌 개수", ans1_points, {b})\n',
        "explain": "`shape`는 괄호 없이 쓰는 속성이고 `(행, 열)` 튜플입니다. `info()`의 Non-Null Count와 `count()`는 같은 숫자를 보여 줍니다. 전체 200행 중 `포인트`가 그보다 적다면 결측이 있다는 뜻입니다.",
        "hints": [
            "CSV를 읽는 함수, 모양을 담은 속성, 결측이 아닌 값을 세는 메서드를 차례로 넣으세요.",
            "빈칸 순서대로 `read_csv`, `shape`, `count`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 구분자 `sep`
CSV는 보통 쉼표로 값을 나누지만, 세미콜론(`;`)이나 탭(`\\t`)으로 나눈 파일도 많습니다. 구분자가 다른데 그냥 읽으면 **한 줄 전체가 열 하나**로 들어갑니다.

```python
bad = pd.read_csv("data/semi.csv")            # 열이 1개뿐!
good = pd.read_csv("data/semi.csv", sep=";")  # 제대로 나뉨
bad.shape[1], good.shape[1]
```
`head()`를 찍었을 때 열 이름에 `;`가 보이면 `sep`를 의심하세요.""",
        "title": "세미콜론으로 나뉜 파일",
        "level": "하",
        "prompt": DATA_DESC + "\n- `branch_visits.csv`를 옵션 없이 읽은 `raw`와, 구분자를 지정해 읽은 `vis`를 만드시오. (빈칸 1개)\n- ① `raw`의 열 수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ② `vis`의 열 이름 목록을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 리스트(list)",
        **_mk(HEAD + 'raw = pd.read_csv("data/branch_visits.csv")\nvis = pd.read_csv("data/branch_visits.csv", sep=«";"»)\nans2_raw_cols = raw.shape[1]\nans2_cols = list(vis.«columns»)\n'),
        "check": 'check("① 옵션 없이 읽은 열 수", ans2_raw_cols, {a})\ncheck("② 열 이름 목록", ans2_cols, {b})\n',
        "explain": "쉼표가 없는 파일을 기본값으로 읽으면 각 줄이 통째로 한 칸이 되어 열이 1개입니다. `sep=\";\"`를 주면 6개 열로 나뉩니다.",
        "hints": [
            "이 파일은 쉼표 대신 어떤 기호로 값을 나눴나요? 따옴표로 감싼 문자열로 넣으세요. 열 이름은 DataFrame의 `columns` 속성에 있습니다.",
            "빈칸 순서대로 `\";\"`, `columns`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 필요한 열만 `usecols`, 자료형 고정 `dtype`
- `usecols=["a", "b"]` : 지정한 열만 읽습니다. 큰 파일에서 메모리를 아낍니다.
- `dtype={"코드": str}` : 그 열을 **문자열로** 읽습니다. `"007"` 같은 코드는 숫자로 읽히면 앞의 0이 사라져 `7`이 됩니다.

```python
a = pd.read_csv("data/codes.csv")                       # 우편번호 "01234" → 1234
b = pd.read_csv("data/codes.csv", dtype={"우편번호": str})  # "01234" 그대로
```
코드·전화번호·우편번호처럼 **계산하지 않는 숫자**는 문자열로 읽는 것이 안전합니다.""",
        "title": "앞자리 0을 지키는 dtype",
        "level": "중",
        "prompt": DATA_DESC + "\n- `branch_visits.csv`에서 `날짜`, `지점코드`, `매출` 세 열만 읽되, `지점코드`는 문자열로 읽어 `vis`에 담으시오. (빈칸 2개)\n- 비교용으로 `dtype` 없이 같은 세 열을 읽은 `plain`도 만드시오.\n- ① `vis`의 열 이름 목록을 구하시오.  \n  ☞ **【제출 형식】** 리스트(list)\n- ② `vis`에서 `지점코드`가 '007'인 행의 수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ③ `plain`에서 `지점코드`가 '007'(문자열)인 행의 수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)",
        **_mk(HEAD + 'cols = ["날짜", "지점코드", "매출"]\nvis = pd.read_csv("data/branch_visits.csv", sep=";", «usecols»=cols, dtype={"지점코드": «str»})\nplain = pd.read_csv("data/branch_visits.csv", sep=";", usecols=cols)\nans3_cols = list(vis.columns)\nans3_007 = int((vis["지점코드"] == "007").sum())\nans3_plain = int((plain["지점코드"] == "007").sum())\n'),
        "check": 'check("① 읽은 열 목록", ans3_cols, {a})\ncheck("② dtype=str일 때 007 행 수", ans3_007, {b})\ncheck("③ dtype 없을 때 007 행 수", ans3_plain, {c})\n',
        "explain": "`dtype` 없이 읽으면 `지점코드`가 숫자 7이 되어 문자열 '007'과 하나도 같지 않습니다(0건). 숫자 모양 코드는 읽을 때부터 `str`로 고정하세요.",
        "hints": [
            "첫 빈칸은 '읽을 열'을 지정하는 옵션 이름, 두 번째 빈칸은 파이썬의 문자열 자료형 이름입니다.",
            "빈칸 순서대로 `usecols`, `str`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 결측 표기 `na_values`, 날짜 열 `parse_dates`
- 빈칸 대신 `-`, `없음`, `N/A` 같은 글자로 결측을 적은 파일이 많습니다. `na_values=["-", "없음"]`을 주면 그 글자를 결측(NaN)으로 읽고, 열이 **숫자형**이 됩니다.
- `parse_dates=["날짜"]`는 그 열을 읽으면서 바로 날짜형으로 바꿉니다. `pd.to_datetime`을 따로 쓰지 않아도 됩니다.

```python
df = pd.read_csv("data/log.csv", na_values=["-"], parse_dates=["일자"])
df["금액"].isna().sum()   # '-' 였던 칸의 개수
df["일자"].min()           # Timestamp('2024-01-02 00:00:00')
```
`na_values` 없이 읽으면 `-`가 섞인 열은 글자 열이 되어 평균을 낼 수 없습니다.""",
        "title": "읽으면서 결측 표기와 날짜 처리하기",
        "level": "중",
        "prompt": DATA_DESC + "\n- `branch_visits.csv`를 읽으면서 `-`와 `없음`을 결측으로, `날짜`를 날짜형으로 처리하여 `vis`에 담으시오. (빈칸 2개)\n- ① `매출`의 결측 개수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ② `방문자`의 평균을 구하시오. (결측 제외)  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림\n- ③ 가장 늦은 `날짜`를 `'YYYY-MM-DD'` 문자열로 구하시오.  \n  ☞ **【제출 형식】** 문자열(str)",
        **_mk(HEAD + 'vis = pd.read_csv("data/branch_visits.csv", sep=";", dtype={"지점코드": str},\n                  «na_values»=["-", "없음"], «parse_dates»=["날짜"])\nans4_na = int(vis["매출"].isna().sum())\nans4_mean = round(float(vis["방문자"].mean()), 1)\nans4_last = vis["날짜"].max().strftime("%Y-%m-%d")\n'),
        "check": 'check("① 매출 결측 수", ans4_na, {a})\ncheck("② 방문자 평균", ans4_mean, {b})\ncheck("③ 마지막 날짜", ans4_last, {c})\n',
        "explain": "`na_values`로 `-`·`없음`이 NaN이 되면서 `방문자`·`매출`이 숫자형으로 읽힙니다. `parse_dates`로 읽은 날짜는 `max()`와 `strftime`을 바로 쓸 수 있습니다.",
        "hints": [
            "결측으로 볼 글자 목록을 받는 옵션과, 날짜로 읽을 열 목록을 받는 옵션입니다. 둘 다 이름이 그대로 뜻을 말해 줍니다.",
            "빈칸 순서대로 `na_values`, `parse_dates`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 `to_csv`로 저장하고 다시 읽기
`df.to_csv("파일.csv", index=False)`로 저장합니다. `index=False`를 빼먹으면 행 번호(인덱스)가 이름 없는 열로 함께 저장되어, 다시 읽을 때 `Unnamed: 0`이라는 열이 생깁니다.

```python
summary.to_csv("out.csv", index=False)
back = pd.read_csv("out.csv")
list(back.columns)   # 저장한 열 그대로
```
저장한 뒤 **다시 읽어서 확인**하는 것까지가 한 세트입니다.""",
        "title": "지점별 요약 저장하기",
        "level": "중",
        "prompt": DATA_DESC + "\n- `branch_visits.csv`를 `-`·`없음`을 결측으로 읽은 뒤, `지점명`별 `방문자` 합계 표 `summary`(열: `지점명`, `방문자`)를 만드시오.\n- `summary`를 `visit_summary.csv`(인덱스 없이)와 `visit_summary_idx.csv`(인덱스 포함) 두 가지로 저장하고 각각 다시 읽으시오. (빈칸 2개)\n- ① 인덱스 없이 저장한 파일을 다시 읽은 표의 열 이름 목록을 구하시오.  \n  ☞ **【제출 형식】** 리스트(list)\n- ② 인덱스를 포함해 저장한 파일을 다시 읽은 표의 열 이름 목록을 구하시오.  \n  ☞ **【제출 형식】** 리스트(list)\n- ③ 다시 읽은 표에서 `방문자` 합계가 가장 큰 지점명을 구하시오.  \n  ☞ **【제출 형식】** 문자열(str)",
        **_mk(HEAD + 'vis = pd.read_csv("data/branch_visits.csv", sep=";", na_values=["-", "없음"])\nsummary = vis.groupby("지점명")["방문자"].sum().reset_index()\nsummary.«to_csv»("visit_summary.csv", index=«False»)\nsummary.to_csv("visit_summary_idx.csv")\nback = pd.read_csv("visit_summary.csv")\nback_idx = pd.read_csv("visit_summary_idx.csv")\nans5_cols = list(back.columns)\nans5_cols_idx = list(back_idx.columns)\nans5_top = back.sort_values("방문자", ascending=False).iloc[0]["지점명"]\n'),
        "check": 'check("① index=False 열 목록", ans5_cols, {a})\ncheck("② 인덱스 포함 열 목록", ans5_cols_idx, {b})\ncheck("③ 방문자 최다 지점", ans5_top, {c})\n',
        "explain": "인덱스까지 저장하면 다시 읽을 때 `Unnamed: 0` 열이 맨 앞에 붙습니다. 분석 결과를 파일로 넘길 때는 거의 항상 `index=False`를 씁니다.",
        "hints": [
            "DataFrame을 CSV 파일로 저장하는 메서드, 그리고 인덱스를 저장하지 않게 하는 값입니다.",
            "빈칸 순서대로 `to_csv`, `False`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 문자열을 파일처럼: `StringIO`
웹 API 응답이나 복사해 온 표처럼 **이미 문자열로 가진 데이터**는 `io.StringIO`로 감싸면 파일처럼 읽을 수 있습니다. JSON도 같은 방법으로 `pd.read_json`에 넘깁니다.

```python
from io import StringIO

text = "과목,시간\\n통계,3\\n코딩,4\\n"
t = pd.read_csv(StringIO(text))

js = '[{"이름": "가", "키": 170}, {"이름": "나", "키": 165}]'
j = pd.read_json(StringIO(js))   # 딕셔너리 하나가 한 행
```
JSON 문자열을 `read_json`에 그대로 넣는 방식은 pandas 2.x에서는 경고(FutureWarning)가 나고 3.0부터는 파일 경로로 여겨 오류가 나므로 `StringIO`로 감싸는 습관을 들이세요.""",
        "title": "문자열 CSV와 JSON 읽기",
        "level": "중",
        "prompt": "가상의 동아리 회비 기록이 아래 코드의 문자열 `csv_text`(CSV)와 `json_text`(JSON)로 주어진다.\n- 두 문자열을 각각 DataFrame `fee`, `extra`로 읽으시오. (빈칸 2개)\n- ① `fee`의 `회비` 합계를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ② `extra`의 (행 수, 열 수)를 구하시오.  \n  ☞ **【제출 형식】** 튜플 `(행, 열)`\n- ③ 두 표를 위아래로 이어 붙인 `all_fee`에서 `회비`의 평균을 구하시오.  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림",
        **_mk(HEAD + 'from io import StringIO\n\ncsv_text = """이름,학년,회비\n도윤,1,15000\n서아,2,20000\n하준,1,15000\n지유,3,10000\n"""\njson_text = \'[{"이름": "은우", "학년": 2, "회비": 20000}, {"이름": "수아", "학년": 4, "회비": 5000}, {"이름": "시우", "학년": 1, "회비": 15000}]\'\n\nfee = pd.read_csv(«StringIO»(csv_text))\nextra = pd.«read_json»(StringIO(json_text))\nall_fee = pd.concat([fee, extra], ignore_index=True)\nans6_sum = int(fee["회비"].sum())\nans6_shape = extra.shape\nans6_mean = round(float(all_fee["회비"].mean()), 1)\n'),
        "check": 'check("① CSV 회비 합계", ans6_sum, {a})\ncheck("② JSON 표 (행, 열)", ans6_shape, {b})\ncheck("③ 합친 회비 평균", ans6_mean, {c})\n',
        "explain": "`StringIO`는 문자열을 '열린 파일'처럼 보이게 해 줍니다. JSON의 딕셔너리 목록은 딕셔너리 하나가 한 행, 키가 열 이름이 됩니다.",
        "hints": [
            "첫 빈칸은 문자열을 파일처럼 감싸는 도구(이미 import 되어 있음), 두 번째 빈칸은 JSON을 읽는 pandas 함수입니다.",
            "빈칸 순서대로 `StringIO`, `read_json`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 옵션을 한 번에: 읽기 → 정리 → 저장 → 확인
실무에서는 옵션 여러 개를 함께 써서 **한 번에 제대로** 읽습니다.

```python
df = pd.read_csv(
    "data/raw.csv", sep="\\t", usecols=["일자", "코드", "값"],
    dtype={"코드": str}, na_values=["?"], parse_dates=["일자"],
)
df = df.dropna(subset=["값"])
df.to_csv("clean.csv", index=False)
```
저장된 CSV에는 자료형 정보가 없습니다. 다시 읽을 때도 `dtype`·`parse_dates`를 다시 줘야 같은 모양이 됩니다.""",
        "title": "깨끗한 사본 만들기",
        "level": "상",
        "prompt": DATA_DESC + "\n- `branch_visits.csv`에서 `날짜`, `지점코드`, `매출` 세 열만, `지점코드`는 문자열로, `-`·`없음`은 결측으로, `날짜`는 날짜형으로 읽어 `vis`에 담으시오.\n- ① 지점코드 '012'의 `매출` 평균을 구하시오. (결측 제외)  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림\n- `매출`이 결측인 행을 지운 표를 `clean_visits.csv`로 인덱스 없이 저장하시오.\n- ② 저장한 파일을 `지점코드`를 문자열로 지정해 다시 읽었을 때의 (행 수, 열 수)를 구하시오.  \n  ☞ **【제출 형식】** 튜플 `(행, 열)`\n- ③ 저장한 파일을 **옵션 없이** 다시 읽었을 때, `지점코드` 열 값의 고유값을 작은 것부터 정렬한 목록을 구하시오.  \n  ☞ **【제출 형식】** 정수 리스트(list)",
        "stub": HEAD + "# 사용자 코딩\n",
        "solution": HEAD + 'vis = pd.read_csv(\n    "data/branch_visits.csv", sep=";", usecols=["날짜", "지점코드", "매출"],\n    dtype={"지점코드": str}, na_values=["-", "없음"], parse_dates=["날짜"],\n)\nans7_012 = round(float(vis.loc[vis["지점코드"] == "012", "매출"].mean()), 1)\n\nclean = vis.dropna(subset=["매출"])\nclean.to_csv("clean_visits.csv", index=False)\nback = pd.read_csv("clean_visits.csv", dtype={"지점코드": str})\nans7_shape = back.shape\n\nplain = pd.read_csv("clean_visits.csv")\nans7_codes = sorted(int(c) for c in plain["지점코드"].unique())\n',
        "check": 'check("① 012 매출 평균", ans7_012, {a})\ncheck("② 다시 읽은 (행, 열)", ans7_shape, {b})\ncheck("③ 옵션 없이 읽은 지점코드", ans7_codes, {c})\n',
        "explain": "결측 행을 지운 만큼 행 수가 줄고, 열은 고른 3개 그대로입니다. 옵션 없이 다시 읽으면 '003'·'007'·'012'·'045'가 3·7·12·45로 바뀝니다. CSV는 글자만 저장하므로 자료형은 읽을 때마다 다시 지정해야 합니다.",
        "hints": [
            "`read_csv`에 `sep`, `usecols`, `dtype`, `na_values`, `parse_dates`를 모두 주세요. ②는 `dropna(subset=[\"매출\"])` → `to_csv(..., index=False)` → `read_csv(..., dtype=...)`, ③은 옵션 없이 읽은 열의 `unique()`를 정렬합니다.",
            "`vis = pd.read_csv(\"data/branch_visits.csv\", sep=\";\", usecols=[\"날짜\", \"지점코드\", \"매출\"], dtype={\"지점코드\": str}, na_values=[\"-\", \"없음\"], parse_dates=[\"날짜\"])`, ① `round(float(vis.loc[vis[\"지점코드\"] == \"012\", \"매출\"].mean()), 1)`, ③ `sorted(int(c) for c in pd.read_csv(\"clean_visits.csv\")[\"지점코드\"].unique())`",
        ],
    },
]

# <EXP> (정답 코드를 실행해 자동으로 채우는 기대값)
_EXP = [
    {'a': (200, 6), 'b': 186},
    {'a': 1, 'b': ['날짜', '지점코드', '지점명', '방문자', '매출', '비고']},
    {'a': ['날짜', '지점코드', '매출'], 'b': 28, 'c': 0},
    {'a': 9, 'b': 226.8, 'c': '2024-03-31'},
    {'a': ['지점명', '방문자'], 'b': ['Unnamed: 0', '지점명', '방문자'], 'c': '강남'},
    {'a': 60000, 'b': (3, 3), 'c': 14285.7},
    {'a': 427333.3, 'b': (111, 3), 'c': [3, 7, 12, 45]},
]
# </EXP>
for _p, _e in zip(PROBLEMS, _EXP):
    _p["check"] = _p["check"].format(**{k: repr(v) for k, v in _e.items()})
