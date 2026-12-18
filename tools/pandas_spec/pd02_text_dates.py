"""pandas 트랙 2: 문자열과 날짜 (창작 문제)"""
import re

import numpy as np
import pandas as pd

SLUG = "pd02_text_dates"
TITLE = "2. 문자열과 날짜"
INTRO = """\
**목표:** `.str` 메서드(`strip`·`lower`·`contains`·`replace`·`split`·`extract`)로 지저분한 글자 열을 정리하고, `to_datetime`·`.dt`·`Timedelta`로 요일·기간·날짜 구간을 계산합니다.
**진행 방식:**
1. 개념 설명을 읽고 **Instructions**(소문항)를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 사용자 코딩` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 문제마다 데이터를 새로 읽으므로 순서와 상관없이 풀 수 있습니다.

> 모든 데이터는 직접 만든 **가상 자료**입니다. 제목의 공백·대소문자, `12,000원` 같은 가격 표기는 일부러 지저분하게 넣었습니다. **예상 시간:** 40분"""


def _mk(t):
    return {"solution": re.sub(r"«(.*?)»", r"\1", t), "stub": re.sub(r"«(.*?)»", "____", t)}


def generate(outdir):
    rng = np.random.default_rng(3202)
    n = 250
    books = [
        # (제목, 분류번호, 가격)
        ("Data Science 입문", "004.7", 28000),
        ("파이썬 데이터 분석", "005.13", 32000),
        ("통계의 첫걸음", "310.1", 18000),
        ("Deep Learning 기초", "004.73", 35000),
        ("데이터 시각화 실습", "005.6", 26000),
        ("가상 도시 단편선", "813.7", 14000),
        ("바다 생물 도감", "491.5", 22000),
        ("Big Data와 사회", "331.5", 19000),
        ("밤하늘 별자리 산책", "443.9", 16000),
        ("우리말 시 모음", "811.6", 12000),
    ]
    authors = ["한서진", "윤태오", "배나리", "국하람", "편도경", "여은솔", "탁지안"]
    idx = rng.integers(0, len(books), n)

    def messy(title):
        k = rng.integers(0, 4)
        if k == 1:
            title = title.upper()
        elif k == 2:
            title = title.lower()
        return " " * int(rng.integers(0, 3)) + title + " " * int(rng.integers(0, 3))

    loan = pd.to_datetime("2024-03-01") + pd.to_timedelta(rng.integers(0, 122, n), unit="D")
    back = loan + pd.to_timedelta(rng.integers(2, 31, n), unit="D")
    df = pd.DataFrame(
        {
            "대출번호": [f"L{i:04d}" for i in range(1, n + 1)],
            "제목": [messy(books[i][0]) for i in idx],
            "저자": ["; ".join(rng.choice(authors, int(rng.integers(1, 4)), replace=False)) for _ in range(n)],
            "분류기호": [f"{books[i][1]}-{chr(0xAC00 + int(rng.integers(0, 400)) * 28)}{int(rng.integers(1, 99))}" for i in idx],
            "가격": [f"{books[i][2]:,}원" for i in idx],
            "대출일": loan.strftime("%Y-%m-%d"),
            "반납일": back.strftime("%Y-%m-%d"),
        }
    )
    df.loc[rng.choice(n, 24, replace=False), "반납일"] = np.nan
    df.to_csv(outdir / "loans.csv", index=False, encoding="utf-8")


DATA_DESC = "제공된 데이터(loans.csv)는 가상의 동네 작은도서관 대출 기록 250건이다. `반납일`이 비어 있으면 아직 반납하지 않은 책이다."
HEAD = 'import pandas as pd\n\ndf = pd.read_csv("data/loans.csv")\n'

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 `.str`로 글자 열 한꺼번에 다루기
Series 뒤에 `.str`을 붙이면 파이썬 문자열 메서드를 **모든 행에 한 번에** 적용합니다.

- `.str.strip()` : 앞뒤 공백 제거
- `.str.lower()` / `.str.upper()` : 소문자 / 대문자로
- `.str.contains("abc")` : 그 글자가 들어 있으면 True (대소문자를 **구분**함)

```python
s = pd.Series(["  Apple pie", "apple JUICE ", "Banana"])
s.str.contains("apple").sum()                       # 1  ('Apple'은 못 찾음)
s.str.strip().str.lower().str.contains("apple").sum()  # 2
```
메서드는 앞에서부터 차례로 이어 붙여(체이닝) 씁니다.""",
        "title": "제목 정리하고 단어 찾기",
        "level": "하",
        "prompt": DATA_DESC + "\n- `제목`의 앞뒤 공백을 지우고 모두 소문자로 바꾼 `title`을 만드시오. (빈칸 1개)\n- ① `title`에 영어 단어 `data`가 들어 있는 대출 건수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 정리하지 않은 원래 `제목`에서 소문자 `data`가 들어 있는 대출 건수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)",
        **_mk(HEAD + 'title = df["제목"].str.«strip»().str.lower()\nans1_data = int(title.str.«contains»("data").sum())\nans1_raw = int(df["제목"].str.contains("data").sum())\n'),
        "check": 'check("① 정리 후 data 포함 건수", ans1_data, {a})\ncheck("② 원래 제목 data 포함 건수", ans1_raw, {b})\n',
        "explain": "`contains`는 대소문자를 구분하므로 'Data'·'DATA'를 놓칩니다. 소문자로 통일한 뒤 찾으면 ①처럼 빠짐없이 셉니다. (`contains(\"data\", case=False)`도 같은 결과를 줍니다.)",
        "hints": [
            "첫 빈칸은 '앞뒤 공백 제거' 메서드, 두 번째 빈칸은 '글자가 들어 있는지' 확인하는 메서드입니다.",
            "빈칸 순서대로 `strip`, `contains`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 `.str.replace`로 숫자만 남기기
`"12,000원"`처럼 쉼표와 단위가 붙은 값은 글자입니다. 필요 없는 글자를 빈 문자열 `""`로 바꾼 뒤 `astype(int)`로 숫자로 바꿉니다.

```python
s = pd.Series(["3,500원", "12,000원"])
won = s.str.replace(",", "").str.replace("원", "").astype(int)
won.sum()   # 15500
```
바꾸기 전에 `head()`로 어떤 글자가 섞였는지 먼저 확인하세요.""",
        "title": "가격 글자를 숫자로",
        "level": "하",
        "prompt": DATA_DESC + "\n- `가격`에서 쉼표와 `원`을 지우고 정수로 바꾼 `price` 열을 만드시오. (빈칸 2개)\n- ① 대출된 책 가격의 합계를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 가격이 30,000원 이상인 대출 건수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)",
        **_mk(HEAD + 'df["price"] = df["가격"].str.«replace»(",", "").str.replace(«"원"», "").astype(int)\nans2_sum = int(df["price"].sum())\nans2_over = int((df["price"] >= 30000).sum())\n'),
        "check": 'check("① 가격 합계", ans2_sum, {a})\ncheck("② 3만원 이상 건수", ans2_over, {b})\n',
        "explain": "쉼표와 '원'을 모두 지워야 `astype(int)`가 됩니다. 하나라도 남아 있으면 `ValueError`가 납니다.",
        "hints": [
            "글자를 다른 글자로 바꾸는 `.str` 메서드 이름, 그리고 지울 단위 글자(따옴표 포함)입니다.",
            "빈칸 순서대로 `replace`, `\"원\"`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 `.str.split`으로 쪼개기, `.str[0]`·`.str.len()`
`split(";")`은 각 칸을 **리스트**로 바꿉니다. 리스트가 된 열에도 `.str`을 쓸 수 있습니다.

- `.str[0]` : 각 리스트의 첫 원소
- `.str.len()` : 각 리스트의 길이

```python
s = pd.Series(["a; b", "c", "d; e; f"])
parts = s.str.split(";")
parts.str.len().tolist()            # [2, 1, 3]
parts.str[0].str.strip().tolist()   # ['a', 'c', 'd']
```
구분자 뒤에 공백이 있으면 쪼갠 조각에 공백이 남으니 `strip()`을 한 번 더 합니다.""",
        "title": "공동 저자 세기",
        "level": "중",
        "prompt": DATA_DESC + "\n- `저자`에는 여러 사람이 `; `로 이어져 있다. `저자`를 `;`로 쪼갠 `parts`를 만드시오. (빈칸 1개)\n- ① 저자가 2명 이상인 대출 건수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 첫 번째 저자(앞뒤 공백 제거)가 '배나리'인 대출 건수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)",
        **_mk(HEAD + 'parts = df["저자"].str.«split»(";")\nans3_multi = int((parts.str.«len»() >= 2).sum())\nfirst = parts.str[«0»].str.strip()\nans3_first = int((first == "배나리").sum())\n'),
        "check": 'check("① 저자 2명 이상", ans3_multi, {a})\ncheck("② 첫 저자 배나리", ans3_first, {b})\n',
        "explain": "`split` 결과는 리스트 열이라 `.str.len()`으로 저자 수를, `.str[0]`으로 첫 저자를 꺼냅니다. `\"배나리\"`가 두 번째 이후에 나오는 행은 ②에 들어가지 않습니다.",
        "hints": [
            "글자를 기준 문자로 쪼개는 메서드, 리스트 길이를 재는 메서드, 첫 원소의 위치 번호입니다.",
            "빈칸 순서대로 `split`, `len`, `0`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 정규식으로 뽑기 `.str.extract`
`extract(r"패턴")`은 정규식의 **괄호 ( ) 부분**을 뽑아 DataFrame으로 돌려줍니다. 괄호가 하나면 열 이름은 `0`입니다.

```python
s = pd.Series(["A-301호", "B-12호"])
num = s.str.extract(r"-(\\d+)")[0].astype(int)   # [301, 12]
```
- `^` : 문자열의 시작, `\\d` : 숫자 한 글자, `{3}` : 정확히 3번
- 뽑은 값은 글자이므로 계산하려면 `astype(int)`로 바꿉니다.""",
        "title": "분류기호에서 번호 뽑기",
        "level": "중",
        "prompt": DATA_DESC + "\n- `분류기호`는 `813.7-가12`처럼 '세 자리 번호.소수-저자기호' 꼴이다. 맨 앞의 세 자리 숫자를 뽑아 정수로 바꾼 `cls`를 만드시오. (빈칸 2개)\n- ① `cls`가 800번대(800 이상 899 이하, 문학)인 대출 건수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 백의 자리로 나눈 대분류(`cls // 100 * 100`, 예: 813 → 800)의 종류 수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)",
        **_mk(HEAD + 'cls = df["분류기호"].str.«extract»(r"^(\\d{3})")[«0»].astype(int)\nans4_lit = int(cls.between(800, 899).sum())\nans4_kinds = int((cls // 100 * 100).nunique())\n'),
        "check": 'check("① 800번대 건수", ans4_lit, {a})\ncheck("② 대분류 종류 수", ans4_kinds, {b})\n',
        "explain": "`^(\\d{3})`는 맨 앞 숫자 세 개를 괄호로 잡습니다. `004`처럼 0으로 시작해도 `astype(int)`로 4가 되고, 대분류는 0(총류)이 됩니다.",
        "hints": [
            "정규식 괄호 부분을 뽑는 `.str` 메서드, 그리고 뽑힌 표에서 첫 번째(괄호 1개) 열의 이름입니다.",
            "빈칸 순서대로 `extract`, `0`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 날짜형으로 바꾸고 구간·요일로 거르기
`pd.to_datetime`으로 바꾼 열은 크기 비교와 `.dt` 속성을 쓸 수 있습니다.

- 구간: `s.between(pd.Timestamp("2024-05-01"), pd.Timestamp("2024-05-07"))` (양 끝 포함)
- 요일: `.dt.dayofweek` → 월요일 0, 화 1, …, 금 4, 토 5, 일 6

```python
d = pd.to_datetime(df["일자"])
mask = d.between(pd.Timestamp("2024-05-01"), pd.Timestamp("2024-05-07"))
(d.dt.dayofweek == 0).sum()   # 월요일 건수
```
`.dt.day_name()`은 'Friday'처럼 영어 이름을 돌려주므로 철자를 정확히 써야 합니다. 숫자인 `dayofweek`로 비교하는 편이 간단합니다.""",
        "title": "기간 안의 대출과 요일",
        "level": "중",
        "prompt": DATA_DESC + "\n- `대출일`을 날짜형으로 바꾸시오. (빈칸 1개)\n- ① 대출일이 2024-04-01부터 2024-04-15까지(양 끝 포함)인 대출 건수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 금요일에 빌린 대출 건수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)",
        **_mk(HEAD + 'df["대출일"] = pd.«to_datetime»(df["대출일"])\nmask = df["대출일"].«between»(pd.Timestamp("2024-04-01"), pd.Timestamp("2024-04-15"))\nans5_range = int(mask.sum())\nans5_fri = int((df["대출일"].dt.«dayofweek» == 4).sum())\n'),
        "check": 'check("① 4/1~4/15 대출 건수", ans5_range, {a})\ncheck("② 금요일 대출 건수", ans5_fri, {b})\n',
        "explain": "날짜형끼리는 크기 비교가 되므로 `between`으로 구간을 거릅니다. 금요일은 `dayofweek` 4입니다(월요일이 0부터 시작).",
        "hints": [
            "글자를 날짜형으로 바꾸는 함수, 양 끝을 포함한 구간 메서드, 요일 번호를 주는 `.dt` 속성입니다.",
            "빈칸 순서대로 `to_datetime`, `between`, `dayofweek`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 날짜 빼기와 `Timedelta`
날짜형끼리 빼면 **기간(Timedelta)**이 나옵니다. `.dt.days`로 일 수만 꺼내고, 날짜에 `pd.Timedelta(days=n)`을 더하면 n일 뒤 날짜가 됩니다.

```python
start = pd.to_datetime(df["시작"])
end = pd.to_datetime(df["종료"])
days = (end - start).dt.days          # 정수 일 수 (한쪽이 비면 NaN)
due = start + pd.Timedelta(days=7)    # 7일 뒤
(end > due).sum()                     # 7일을 넘긴 건수
```
비어 있는 날짜(`NaT`)와의 크기 비교(`>`, `<`)와 `==`는 False라서, 세기 전에 빠진 값이 있는지 확인하세요.""",
        "title": "대출 기간과 연체",
        "level": "중",
        "prompt": DATA_DESC + "\n- `대출일`, `반납일`을 날짜형으로 바꾸시오.\n- ① 반납된 대출의 평균 대출 기간(반납일 − 대출일, 일)을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림\n- 반납 예정일은 대출일로부터 14일 뒤이다.\n- ② 반납일이 반납 예정일보다 늦은(연체) 건수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)\n- ③ 아직 반납하지 않은 건수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)",
        **_mk(HEAD + 'df["대출일"] = pd.to_datetime(df["대출일"])\ndf["반납일"] = pd.to_datetime(df["반납일"])\nperiod = (df["반납일"] - df["대출일"]).dt.«days»\nans6_mean = round(float(period.mean()), 2)\ndue = df["대출일"] + pd.«Timedelta»(days=14)\nans6_late = int((df["반납일"] > due).sum())\nans6_open = int(df["반납일"].isna().sum())\n'),
        "check": 'check("① 평균 대출 기간", ans6_mean, {a})\ncheck("② 연체 건수", ans6_late, {b})\ncheck("③ 미반납 건수", ans6_open, {c})\n',
        "explain": "`(반납일 − 대출일).dt.days`는 미반납 행에서 NaN이 되고, `mean()`은 NaN을 빼고 평균을 냅니다. 미반납 행은 `반납일 > due` 비교도 False라서 연체로 세지 않습니다.",
        "hints": [
            "기간에서 일 수만 꺼내는 `.dt` 속성, 그리고 '며칠'을 나타내는 pandas 객체 이름입니다.",
            "빈칸 순서대로 `days`, `Timedelta`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 글자 정리 + 날짜 계산을 엮기
기준일을 정해 두고 경과 일수를 계산하거나, 정리한 글자로 묶어 기간을 비교하는 일이 흔합니다. 기준일은 `pd.Timestamp("YYYY-MM-DD")`로 **직접 적어** 두면 언제 실행해도 결과가 같습니다.

```python
base = pd.Timestamp("2024-12-31")
elapsed = (base - df["시작"]).dt.days
key = df["이름"].str.strip().str.lower()
df.assign(key=key, d=elapsed).groupby("key")["d"].mean()
```""",
        "title": "미반납 경과일과 제목별 대출 기간",
        "level": "상",
        "prompt": DATA_DESC + "\n- 기준일은 2024-07-31이다.\n- ① 아직 반납하지 않은 대출에 대해, 기준일까지 지난 일수(기준일 − 대출일)의 평균을 구하시오.  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림\n- ② `제목`을 앞뒤 공백 제거 + 소문자로 정리한 뒤, 반납된 대출만으로 제목별 평균 대출 기간(일)을 구하시오. 평균이 가장 긴 제목(정리된 글자)을 구하시오.  \n  ☞ **【제출 형식】** 문자열(str)\n- ③ 저자 중에 '탁지안'이 들어 있는 대출의 가격 합계를 구하시오. (가격은 쉼표와 '원'을 지운 정수)  \n  ☞ **【제출 형식】** 정수(integer)",
        "stub": HEAD + "\n# 사용자 코딩\n",
        "solution": HEAD + '\ndf["대출일"] = pd.to_datetime(df["대출일"])\ndf["반납일"] = pd.to_datetime(df["반납일"])\nbase = pd.Timestamp("2024-07-31")\nopen_ = df[df["반납일"].isna()]\nans7_elapsed = round(float((base - open_["대출일"]).dt.days.mean()), 1)\n\ndone = df.dropna(subset=["반납일"]).copy()\ndone["title"] = done["제목"].str.strip().str.lower()\ndone["기간"] = (done["반납일"] - done["대출일"]).dt.days\nby_title = done.groupby("title")["기간"].mean().sort_values(ascending=False, kind="stable")\nans7_title = str(by_title.index[0])\n\nprice = df["가격"].str.replace(",", "").str.replace("원", "").astype(int)\nans7_price = int(price[df["저자"].str.contains("탁지안")].sum())\n',
        "check": 'check("① 미반납 평균 경과일", ans7_elapsed, {a})\ncheck("② 평균 대출 기간 최장 제목", ans7_title, {b})\ncheck("③ 탁지안 포함 가격 합계", ans7_price, {c})\n',
        "explain": "①은 미반납 행만 골라 `(기준일 − 대출일).dt.days`의 평균, ②는 정리한 제목으로 `groupby` 후 평균을 내림차순 정렬해 첫 인덱스, ③은 `contains`로 공동 저자까지 포함해 거른 뒤 숫자로 바꾼 가격을 더합니다.",
        "hints": [
            "① `df[\"반납일\"].isna()`로 미반납 행을 고르고 `pd.Timestamp(\"2024-07-31\")`에서 대출일을 빼세요. ② 반납된 행에 정리한 제목·기간 열을 만들어 `groupby`, ③ `str.contains(\"탁지안\")`으로 거릅니다.",
            "① `round(float((base - open_[\"대출일\"]).dt.days.mean()), 1)` ② `done.groupby(\"title\")[\"기간\"].mean().sort_values(ascending=False).index[0]` ③ `price[df[\"저자\"].str.contains(\"탁지안\")].sum()`",
        ],
    },
]

# <EXP> (정답 코드를 실행해 자동으로 채우는 기대값)
_EXP = [
    {'a': 38, 'b': 11},
    {'a': 5507000, 'b': 51},
    {'a': 168, 'b': 37},
    {'a': 50, 'b': 4},
    {'a': 35, 'b': 30},
    {'a': 15.85, 'b': 121, 'c': 24},
    {'a': 89.2, 'b': 'data science 입문', 'c': 1186000},
]
# </EXP>
for _p, _e in zip(PROBLEMS, _EXP):
    _p["check"] = _p["check"].format(**{k: repr(v) for k, v in _e.items()})
