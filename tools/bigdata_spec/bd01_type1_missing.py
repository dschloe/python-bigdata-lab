"""작업형1: 결측치 처리와 기술통계 (창작 문제)"""
import numpy as np
import pandas as pd

SLUG = "t1_01_missing"
TITLE = "작업형1 · 1세트. 결측치 처리와 기술통계"
INTRO = """\
**유형:** 작업형1 (데이터 전처리·집계) · **도구:** pandas  
**진행 방식:**
1. 문제의 **제공된 데이터**를 읽고 **Instructions**(소문항)를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 사용자 코딩` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 실제 시험은 구한 값을 답안 제출 페이지에 입력합니다.

> 모든 데이터는 직접 만든 **가상 자료**이며 실제 시험 문제가 아닙니다.  
> 데이터에는 결측치가 일부러 들어 있습니다. **예상 시간:** 30분"""


def generate(outdir):
    rng = np.random.default_rng(101)
    n = 300
    branch = rng.choice(["강남", "홍대", "판교", "송도"], n, p=[0.3, 0.3, 0.2, 0.2])
    weekday = rng.choice(["월", "화", "수", "목", "금", "토", "일"], n)
    temp = np.round(rng.normal(18, 7, n), 1)
    base = {"강남": 520, "홍대": 480, "판교": 400, "송도": 330}
    visitors = np.array([base[b] for b in branch]) + rng.normal(0, 60, n)
    visitors = np.round(visitors).astype(int)
    sales = (visitors * rng.uniform(4200, 5200, n)).round(-2).astype(int)
    df = pd.DataFrame({"지점": branch, "요일": weekday, "기온": temp, "방문객수": visitors, "매출": sales})
    # 결측: 방문객수 10%(30행), 기온 8%(24행)
    df.loc[rng.choice(n, 30, replace=False), "방문객수"] = np.nan
    df.loc[rng.choice(n, 24, replace=False), "기온"] = np.nan
    df.to_csv(outdir / "store_sales.csv", index=False, encoding="utf-8")


DATA_DESC = "제공된 데이터(store_sales.csv)는 가상의 편의점 4개 지점의 일별 방문객과 매출에 관한 자료이다."

EXP = {}

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 결측치 세기
`isna()`는 결측이면 True인 표를 돌려줍니다. True는 1로 계산되어서 `sum()`은 **개수**, `mean()`은 **비율**이 됩니다.

```python
s = pd.Series([1, None, 3, None])
s.isna().sum()    # 2
s.isna().mean()   # 0.5
```""",
        "title": "결측치 개수와 비율",
        "level": "하",
        "prompt": DATA_DESC + "\n- ① `방문객수` 컬럼의 결측치 개수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)\n- ② `기온` 컬럼의 결측치 비율(%)을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림",
        "stub": 'import pandas as pd\n\ndf = pd.read_csv("data/store_sales.csv")\nans1_count = int(df["방문객수"].isna().____())\nans1_ratio = round(df["기온"].isna().____() * 100, 1)\n',
        "solution": 'import pandas as pd\n\ndf = pd.read_csv("data/store_sales.csv")\nans1_count = int(df["방문객수"].isna().sum())\nans1_ratio = round(df["기온"].isna().mean() * 100, 1)\n',
        "check": 'check("① 방문객수 결측 개수", ans1_count, {a})\ncheck("② 기온 결측 비율(%)", ans1_ratio, {b})\n',
        "explain": "방문객수는 300행 중 30행(10%), 기온은 24행(8%)에 결측을 심었습니다. `sum`은 개수, `mean`은 비율입니다.",
        "hints": [
            "True를 1로 보고 더하면 개수가 되고, 평균을 내면 비율이 됩니다. 각각 어떤 집계 함수일까요?",
            "첫 번째 빈칸은 `sum`, 두 번째 빈칸은 `mean`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 결측치 채우기 `fillna`
결측을 특정 값으로 채웁니다. 이상치에 덜 민감한 **중앙값**(`median()`)이 자주 쓰입니다. 채운 결과를 **다시 컬럼에 대입**해야 반영됩니다.

```python
df["x"] = df["x"].fillna(df["x"].median())
```""",
        "title": "중앙값으로 채우고 평균 구하기",
        "level": "중",
        "prompt": DATA_DESC + "\n- ① `방문객수`의 결측치를 `방문객수`의 중앙값으로 대체한 뒤, `방문객수`의 평균을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림",
        "stub": 'df = pd.read_csv("data/store_sales.csv")\ndf["방문객수"] = df["방문객수"].fillna(df["방문객수"].____())\nans2_mean = round(df["방문객수"].mean(), 2)\n',
        "solution": 'df = pd.read_csv("data/store_sales.csv")\ndf["방문객수"] = df["방문객수"].fillna(df["방문객수"].median())\nans2_mean = round(df["방문객수"].mean(), 2)\n',
        "check": 'check("① 채운 뒤 방문객수 평균", ans2_mean, {a})\n',
        "explain": "중앙값은 결측을 제외하고 계산됩니다. 채운 뒤 평균은 원래 평균과 조금 달라집니다.",
        "hints": [
            "'평균'이 아니라 '중앙값'으로 채우라고 했습니다. 중앙값을 구하는 pandas 메서드 이름은?",
            "빈칸에는 `median`을 쓰세요.",
        ],
    },
    {
        "concept": """\
---
## 🔹 결측 행 삭제 `dropna`
`dropna(subset=[컬럼])`은 지정한 컬럼이 결측인 **행**을 지웁니다. `shape[0]`은 행 수입니다.

```python
clean = df.dropna(subset=["x"])
clean.shape[0]    # 남은 행 수
```""",
        "title": "결측 행 삭제 후 통계",
        "level": "중",
        "prompt": DATA_DESC + "\n- ① `기온`이 결측인 행을 삭제한 뒤 남은 행의 개수를 구하시오. (빈칸 2개)  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 삭제 후 `기온`의 평균을 구하시오.  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림",
        "stub": 'df = pd.read_csv("data/store_sales.csv")\nclean = df.dropna(subset=["____"])\nans3_rows = clean.shape[____]\nans3_mean = round(clean["기온"].mean(), 2)\n',
        "solution": 'df = pd.read_csv("data/store_sales.csv")\nclean = df.dropna(subset=["기온"])\nans3_rows = clean.shape[0]\nans3_mean = round(clean["기온"].mean(), 2)\n',
        "check": 'check("① 삭제 후 행 수", ans3_rows, {a})\ncheck("② 삭제 후 기온 평균", ans3_mean, {b})\n',
        "explain": "기온 결측 24행을 지우면 276행이 남습니다. `shape[0]`이 행 수, `shape[1]`이 열 수입니다.",
        "hints": [
            "첫 빈칸은 결측을 기준으로 삼을 컬럼 이름, 둘째 빈칸은 `shape`에서 '행'을 가리키는 위치(0부터)입니다.",
            "첫 번째 빈칸은 `기온`, 두 번째 빈칸은 `0`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 그룹별로 결측 채우기
`groupby(...)[...].transform("mean")`은 그룹별 평균을 **원래 행 개수에 맞춰** 돌려줍니다. `fillna`에 그대로 넣으면 지점별 평균으로 채울 수 있습니다.

```python
df["x"] = df["x"].fillna(df.groupby("g")["x"].transform("mean"))
```""",
        "title": "지점별 평균으로 채우기",
        "level": "상",
        "prompt": DATA_DESC + "\n- ① `방문객수`의 결측치를 **같은 지점의 방문객수 평균**으로 대체한 뒤, `방문객수`의 전체 평균을 구하시오.  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림\n- ② `기온`의 결측치를 `기온`의 전체 평균으로 대체한 뒤, `기온`의 표준편차(표본표준편차)를 구하시오.  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림",
        "stub": 'df = pd.read_csv("data/store_sales.csv")\n# 사용자 코딩\nans4_mean = None  # ① 여기에 작성\nans4_std = None   # ② 여기에 작성\n',
        "solution": 'df = pd.read_csv("data/store_sales.csv")\ndf["방문객수"] = df["방문객수"].fillna(df.groupby("지점")["방문객수"].transform("mean"))\nans4_mean = round(df["방문객수"].mean(), 2)\ndf["기온"] = df["기온"].fillna(df["기온"].mean())\nans4_std = round(df["기온"].std(), 2)\n',
        "check": 'check("① 지점별 평균으로 채운 뒤 방문객수 평균", ans4_mean, {a})\ncheck("② 평균으로 채운 뒤 기온 표준편차", ans4_std, {b})\n',
        "explain": "평균으로 채우면 평균은 거의 변하지 않지만 표준편차는 작아집니다(값이 평균에 몰리기 때문). pandas의 `std()`는 표본표준편차(ddof=1)입니다.",
        "hints": [
            "① `groupby('지점')['방문객수'].transform('mean')`을 `fillna`에 넣어 보세요. ② 기온은 전체 평균(`mean()`)으로 채웁니다.",
            "`df['방문객수'] = df['방문객수'].fillna(df.groupby('지점')['방문객수'].transform('mean'))` 다음 `round(df['방문객수'].mean(), 2)`. 기온은 `fillna(df['기온'].mean())` 후 `round(df['기온'].std(), 2)`.",
        ],
    },
]

# <EXP> (tools 스크립트가 정답 코드를 실행해 자동으로 채우는 기대값)
_EXP = [
    {'a': 30, 'b': 8.0},
    {'a': 443.36},
    {'a': 276, 'b': 17.92},
    {'a': 442.77, 'b': 6.82},
]
# </EXP>
for _p, _e in zip(PROBLEMS, _EXP):
    _p["check"] = _p["check"].format(**{k: repr(v) for k, v in _e.items()})
