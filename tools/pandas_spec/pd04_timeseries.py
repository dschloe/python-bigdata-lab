"""pandas 트랙 4: 시계열 (창작 문제, 가상 자료)"""
import re

import numpy as np
import pandas as pd

SLUG = "pd04_timeseries"
TITLE = "4. 시계열"
INTRO = """\
**목표:** 날짜를 인덱스(`DatetimeIndex`)로 세우고, 기간으로 잘라 보고(`df.loc["2026-03"]`), `resample`로 일·주·월·분기 단위로 다시 묶고, `rolling`·`shift`·`diff`·`pct_change`·`cumsum`으로 흐름을 읽습니다.
**유형:** pandas 트랙 · **도구:** pandas
**진행 방식:**
1. 개념 설명을 읽고 **Instructions**(소문항)를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 직접 작성` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 문제마다 데이터를 새로 읽으므로 순서와 상관없이 풀 수 있습니다.

> 모든 데이터는 직접 만든 **가상 자료**입니다.

**예상 시간:** 40분"""


def _mk(t):
    return {"solution": re.sub(r"«(.*?)»", r"\1", t), "stub": re.sub(r"«(.*?)»", "____", t)}


def generate(outdir):
    rng = np.random.default_rng(3404)
    dates = pd.date_range("2026-01-01", "2026-06-30", freq="D")
    n = len(dates)
    t = np.arange(n)
    weekend = (dates.dayofweek >= 5).astype(int)
    rentals = 120 + 1.2 * t + 45 * weekend + rng.normal(0, 18, n)
    temp = -2 + 0.13 * t + rng.normal(0, 2.5, n)
    pd.DataFrame(
        {
            "날짜": dates.strftime("%Y-%m-%d"),
            "대여수": np.clip(rentals, 0, None).round(0).astype(int),
            "기온": temp.round(1),
        }
    ).to_csv(outdir / "rentals.csv", index=False, encoding="utf-8")

    m = 90
    minutes = np.sort(rng.integers(0, n * 24 * 60, m))
    stamps = pd.Timestamp("2026-01-01") + pd.to_timedelta(minutes, unit="min")
    pd.DataFrame(
        {
            "일시": stamps.strftime("%Y-%m-%d %H:%M"),
            "정비소": rng.choice(["A", "B", "C"], m),
            "비용": rng.integers(5, 41, m) * 1000,
        }
    ).to_csv(outdir / "repairs.csv", index=False, encoding="utf-8")


DATA_DESC = "제공된 데이터(rentals.csv)는 가상의 공공자전거 대여소 한 곳의 2026년 1~6월 일별 `대여수`·`기온`, (repairs.csv)는 같은 기간 자전거 정비 기록 90건(`일시`·`정비소`·`비용`)에 관한 자료이다."
HEAD = 'import pandas as pd\n\ndf = pd.read_csv("data/rentals.csv")\n'
HEAD_TS = 'import pandas as pd\n\ndf = pd.read_csv("data/rentals.csv", parse_dates=["날짜"], index_col="날짜")\n'
HEAD_REP = HEAD_TS + 'rep = pd.read_csv("data/repairs.csv", parse_dates=["일시"], index_col="일시")\n'

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 날짜를 인덱스로: `DatetimeIndex`
CSV에서 읽은 날짜는 처음엔 그냥 **문자열**입니다. `pd.to_datetime`으로 날짜형으로 바꾸고 `set_index`로 인덱스에 올리면, 인덱스가 `DatetimeIndex`가 되어 기간으로 자르기·다시 묶기 같은 시계열 기능을 쓸 수 있습니다.

```python
s = pd.DataFrame({"d": ["2026-05-01", "2026-05-02"], "v": [3, 5]})
s["d"] = pd.to_datetime(s["d"])
s = s.set_index("d")
s.index.dayofweek      # 월=0, …, 일=6
```
읽을 때 한 번에 할 수도 있습니다: `pd.read_csv(경로, parse_dates=["d"], index_col="d")`. 다음 문제부터는 이 방법으로 읽습니다.""",
        "title": "날짜 인덱스 세우기",
        "level": "하",
        "prompt": DATA_DESC + "\n- `날짜` 열을 날짜형으로 바꾼 뒤 인덱스로 설정하시오. (빈칸 2개)\n- ① 인덱스의 가장 이른 날짜를 `YYYY-MM-DD` 문자열로 구하시오.  \n  ☞ **【제출 형식】** 문자열\n- ② 기간 안에 일요일이 며칠인지 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)",
        **_mk(HEAD + 'df["날짜"] = pd.«to_datetime»(df["날짜"])\ndf = df.«set_index»("날짜")\nans1_first = df.index.min().strftime("%Y-%m-%d")\nans1_sun = int((df.index.«dayofweek» == 6).sum())\n'),
        "check": 'check("인덱스가 DatetimeIndex", isinstance(df.index, pd.DatetimeIndex), True)\ncheck("① 가장 이른 날짜", ans1_first, "2026-01-01")\ncheck("② 일요일 수", ans1_sun, 26)\n',
        "explain": "`to_datetime`으로 문자열을 날짜형으로 바꾸고 `set_index`로 인덱스에 올리면 `DatetimeIndex`가 됩니다. 인덱스가 날짜형이라 `.dayofweek`처럼 `.dt` 없이 바로 날짜 속성을 꺼낼 수 있습니다(열이었다면 `df[\"날짜\"].dt.dayofweek`).",
        "hints": [
            "문자열을 날짜형으로 바꾸는 pandas 함수, 열을 인덱스로 올리는 메서드, 요일 번호(월=0)를 주는 속성 순서입니다.",
            "빈칸은 차례로 `to_datetime`, `set_index`, `dayofweek`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 기간으로 자르기: `df.loc["2026-03"]`
인덱스가 `DatetimeIndex`이면 날짜의 **일부 문자열**만으로 행을 고를 수 있습니다.

```python
df.loc["2026-02"]                       # 2026년 2월 전체
df.loc["2026-02-10":"2026-02-14"]       # 10일부터 14일까지
```
날짜 범위 슬라이싱은 숫자 위치 슬라이싱과 달리 **끝 날짜도 포함**합니다. 그래서 10일~14일은 5일입니다.""",
        "title": "한 달, 열하루 잘라 보기",
        "level": "하",
        "prompt": DATA_DESC + "\n- ① 2026년 3월 행만 골라 `mar`에 저장하고, 행 수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 3월의 `대여수` 합계를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ③ 4월 10일부터 4월 20일까지(양 끝 포함) 행을 골라 행 수와 `대여수` 평균을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 행 수는 정수, 평균은 소수 첫째 자리까지 반올림",
        **_mk(HEAD_TS + 'mar = df.loc["«2026-03»"]\nans2_days = len(mar)\nans2_sum = int(mar["대여수"].sum())\nmid = df.loc["2026-04-10":"«2026-04-20»"]\nans2_mid_days = len(mid)\nans2_mid_mean = round(float(mid["대여수"].mean()), 1)\n'),
        "check": 'check("① 3월 행 수", ans2_days, 31)\ncheck("② 3월 대여수 합계", ans2_sum, 6832)\ncheck("③ 4/10~4/20 행 수", ans2_mid_days, 11)\ncheck("③ 4/10~4/20 대여수 평균", ans2_mid_mean, 264.8)\n',
        "explain": "`df.loc[\"2026-03\"]`은 3월 1일 0시부터 3월 31일 끝까지를 고릅니다. 날짜 범위 `\"2026-04-10\":\"2026-04-20\"`은 끝 날짜를 포함하므로 11일입니다. 10일로 나왔다면 끝 날짜가 빠진다고 착각해 하루 앞 날짜를 넣은 경우입니다.",
        "hints": [
            "첫 빈칸은 `연-월` 문자열 하나, 둘째 빈칸은 범위의 끝 날짜 문자열입니다. 끝 날짜는 포함됩니다.",
            "빈칸은 차례로 `2026-03`, `2026-04-20`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 다시 묶기: `resample`
`resample(규칙)`은 시간 단위로 묶는 `groupby`입니다. 묶은 뒤 `sum()`·`mean()`·`count()` 같은 집계를 붙입니다.

| 규칙 | 뜻 | 결과 인덱스(라벨) |
|---|---|---|
| `"D"` | 하루 | 그날 |
| `"W"` | 한 주(월~일) | 그 주의 **일요일** |
| `"MS"` | 한 달 | 그달 **1일** |
| `"QS"` | 분기 | 분기 첫날(1/1, 4/1, …) |

```python
df["v"].resample("W").sum()     # 주별 합계
df["v"].resample("MS").mean()   # 월별 평균
```
첫 주와 마지막 주는 며칠만 들어 있는 **부분 주**일 수 있다는 점에 주의하세요.""",
        "title": "주별 합계와 월별 평균",
        "level": "중",
        "prompt": DATA_DESC + "\n- ① `대여수`를 주 단위(`\"W\"`)로 합계 낸 `weekly`의 길이를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 주별 합계가 가장 큰 주의 라벨(그 주 일요일)을 `YYYY-MM-DD` 문자열로 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 문자열\n- ③ `기온`의 월별 평균(`\"MS\"`)에서 4월 값을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림",
        **_mk(HEAD_TS + 'weekly = df["대여수"].«resample»("W").sum()\nans3_weeks = len(weekly)\nans3_best = weekly.«idxmax»().strftime("%Y-%m-%d")\nmonthly_temp = df["기온"].resample("«MS»").mean()\nans3_apr = round(float(monthly_temp.loc["2026-04-01"]), 1)\n'),
        "check": 'check("① 주 개수", ans3_weeks, 27)\ncheck("② 최대 주 라벨", ans3_best, "2026-06-21")\ncheck("③ 4월 평균 기온", ans3_apr, 11.1)\n',
        "explain": "2026-01-01은 목요일이라 첫 주는 1일~4일(일)만 담긴 부분 주이고, 마지막 6월 30일(화)이 든 주의 라벨은 7월 5일입니다. 그래서 181일이 26주가 아니라 그보다 많은 칸으로 묶입니다. `idxmax()`는 최댓값의 값이 아니라 **인덱스(라벨)**를 돌려줍니다. 월 시작 규칙 `\"MS\"`의 라벨은 그달 1일이므로 4월은 `\"2026-04-01\"`로 꺼냅니다.",
        "hints": [
            "시간 단위로 묶는 메서드, 최댓값이 있는 인덱스를 주는 메서드, 그리고 '월 시작' 규칙 문자열입니다.",
            "빈칸은 차례로 `resample`, `idxmax`, `MS`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 불규칙한 기록을 하루 단위로: `resample("D").count()`
정비 기록처럼 **사건이 일어난 시각**만 남는 자료는 날짜가 띄엄띄엄합니다. `resample("D")`로 묶으면 기록이 없는 날도 한 칸으로 생기고, `count()`는 그 칸을 **0**으로 채웁니다. 합계 `sum()`도 빈 날은 0입니다.

```python
log = pd.Series([1, 1, 1], index=pd.to_datetime(["2026-05-01 09:00", "2026-05-01 15:30", "2026-05-03 11:00"]))
log.resample("D").count()     # 05-01: 2, 05-02: 0, 05-03: 1
```
결과는 첫 기록이 있는 날부터 마지막 기록이 있는 날까지 하루도 빠짐없이 이어집니다.""",
        "title": "정비 기록을 날짜별로 세기",
        "level": "중",
        "prompt": DATA_DESC + "\n- `rep`의 `비용`을 하루 단위로 묶어 날짜별 정비 건수 `daily_cnt`를 만드시오. (빈칸 2개)\n- ① `daily_cnt`의 길이(첫 기록일~마지막 기록일의 일수)를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 정비가 한 건도 없었던 날 수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ③ 분기 단위(`\"QS\"`)로 `비용`을 합계 냈을 때 2분기(4월 1일 시작) 비용 합계를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)",
        **_mk(HEAD_REP + 'daily_cnt = rep["비용"].«resample»("«D»").count()\nans4_len = len(daily_cnt)\nans4_zero = int((daily_cnt == 0).sum())\nquarter = rep["비용"].resample("«QS»").sum()\nans4_q2 = int(quarter.loc["2026-04-01"])\n'),
        "check": 'check("① daily_cnt 길이", ans4_len, 180)\ncheck("② 정비 없는 날 수", ans4_zero, 106)\ncheck("③ 2분기 비용 합계", ans4_q2, 1075000)\n',
        "explain": "`resample(\"D\")`는 기록이 없는 날도 칸을 만들어 주므로 `count()`가 0인 날을 셀 수 있습니다. `value_counts()`나 `groupby(날짜)`로 세면 기록이 있는 날만 나와서 '0건인 날'은 보이지 않습니다. 분기 시작 규칙 `\"QS\"`의 라벨은 1/1, 4/1, …입니다.",
        "hints": [
            "시간 단위로 묶는 메서드와 '하루' 규칙, 그리고 '분기 시작' 규칙 문자열을 넣으세요.",
            "빈칸은 차례로 `resample`, `D`, `QS`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 이동평균 `rolling`: 들쭉날쭉한 값을 고르게
`s.rolling(7).mean()`은 **오늘을 포함한 최근 7개** 값의 평균입니다. 주말마다 튀는 자료에서 흐름(추세)을 볼 때 씁니다.

- 앞의 6개 행은 값이 7개가 안 되어 `NaN`입니다.
- `min_periods=1`을 주면 값이 1개만 있어도 그만큼으로 평균을 냅니다.
- `NaN`과의 비교(`>`, `<`)는 항상 `False`입니다.

```python
s = pd.Series([2, 4, 6, 8])
s.rolling(3).mean()                 # [NaN, NaN, 4.0, 6.0]
s.rolling(3, min_periods=1).mean()  # [2.0, 3.0, 4.0, 6.0]
```""",
        "title": "7일 추세선과 그 위에 뜬 날",
        "level": "중",
        "prompt": DATA_DESC + "\n- `대여수`의 7일 이동평균을 `추세` 열로 만드시오. (빈칸 1개)\n- ① `추세`의 결측(NaN) 개수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ② `대여수`가 `추세`보다 큰 날 수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ③ `min_periods=1`로 다시 구한 7일 이동평균 `추세2`에서 둘째 날(위치 1)의 값을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림",
        **_mk(HEAD_TS + 'df["추세"] = df["대여수"].«rolling»(7).mean()\nans5_nan = int(df["추세"].isna().sum())\nans5_above = int((df["대여수"] > df["추세"]).sum())\ndf["추세2"] = df["대여수"].rolling(7, «min_periods»=1).mean()\nans5_second = round(float(df["추세2"].iloc[1]), 1)\n'),
        "check": 'check("① 추세 NaN 개수", ans5_nan, 6)\ncheck("② 추세보다 큰 날 수", ans5_above, 92)\ncheck("③ 추세2 둘째 날", ans5_second, 118.5)\n',
        "explain": "창 크기가 7이면 처음 6행은 값이 모자라 `NaN`입니다. 그 6일은 비교가 `False`라 ②에서 자연스럽게 빠집니다. `min_periods=1`이면 둘째 날은 첫째·둘째 날 두 값의 평균입니다. 주말에 대여가 몰리는 자료라 추세선 위로 뜬 날은 주말이 많습니다.",
        "hints": [
            "이동 창을 만드는 메서드 이름과, 최소 몇 개의 값이 있으면 계산할지 정하는 인자 이름입니다.",
            "빈칸은 차례로 `rolling`, `min_periods`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 지난 값과 비교: `shift`, `diff`, `pct_change`
- `s.shift(k)`: 값을 k칸 **뒤로 밀어** 'k칸 전 값'을 같은 행에 놓습니다.
- `s.diff()`: `s - s.shift(1)`, 바로 전 값과의 **차이**
- `s.pct_change()`: `(s - s.shift(1)) / s.shift(1)`, 바로 전 값 대비 **변화율**(100을 곱하면 %)

```python
s = pd.Series([100, 120, 90])
s.shift(1).tolist()       # [nan, 100.0, 120.0]
s.diff().tolist()         # [nan, 20.0, -30.0]
s.pct_change().tolist()   # [nan, 0.2, -0.25]
```
일별 자료에서 `shift(7)`은 '지난주 같은 요일'입니다.""",
        "title": "전월 대비, 지난주 대비",
        "level": "중",
        "prompt": DATA_DESC + "\n- `대여수`의 월별 합계(`\"MS\"`)를 `monthly`로 만들고, 전월 대비 증가율(%)을 `growth`로 구하시오. (빈칸 1개)\n- ① 증가율이 가장 큰 달을 `YYYY-MM` 문자열로 구하시오.  \n  ☞ **【제출 형식】** 문자열\n- ② 그 증가율을 구하시오.  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림(%)\n- ③ 하루 대여수를 지난주 같은 요일 값과 비교해, 늘어난 날 수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)\n- ④ 전날 대비 대여수 변화(`diff`) 중 가장 크게 줄어든 값(최솟값)을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)",
        **_mk(HEAD_TS + 'monthly = df["대여수"].resample("MS").sum()\ngrowth = monthly.«pct_change»() * 100\nans6_month = growth.idxmax().strftime("%Y-%m")\nans6_rate = round(float(growth.max()), 2)\ndf["지난주"] = df["대여수"].«shift»(7)\nans6_up = int((df["대여수"] > df["지난주"]).sum())\nans6_drop = int(df["대여수"].«diff»().min())\n'),
        "check": 'check("① 증가율 최대 달", ans6_month, "2026-03")\ncheck("② 최대 증가율(%)", ans6_rate, 31.69)\ncheck("③ 지난주보다 늘어난 날 수", ans6_up, 107)\ncheck("④ 전날 대비 최대 감소", ans6_drop, -81)\n',
        "explain": "`pct_change()`는 첫 칸이 비교 대상이 없어 `NaN`이고, `idxmax()`·`max()`는 `NaN`을 건너뜁니다. 1월은 31일, 2월은 28일이라 2월 합계는 줄기 쉽습니다. 월 합계 비교는 **날 수 차이**의 영향을 받는다는 점도 함께 기억하세요. `shift(7)`의 처음 7행은 `NaN`이라 비교에서 빠집니다. 일요일→월요일처럼 주말 효과가 빠지는 날에 `diff`가 크게 음수가 됩니다.",
        "hints": [
            "변화율을 구하는 메서드, k칸 밀어 내는 메서드, 바로 전 값과의 차이를 구하는 메서드 순서입니다.",
            "빈칸은 차례로 `pct_change`, `shift`, `diff`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 누적합 `cumsum`과 여러 시계열 맞추기
- `s.cumsum()`은 처음부터의 누적합, `s.groupby(s.index.month).cumsum()`은 **달마다 새로 시작하는** 누적합입니다.
- 두 시계열의 날짜를 맞출 때는 `reindex(기준 인덱스, fill_value=0)`으로 빈 날을 0으로 채웁니다.
- `resample` 결과에도 `rolling`을 이어 붙일 수 있습니다.

```python
cum = s.groupby(s.index.month).cumsum()
first = cum.loc["2026-02"]
first[first >= 100].index[0]       # 2월 누적이 처음 100 이상인 날
other.reindex(s.index, fill_value=0)
```""",
        "title": "달마다 다시 세는 누적, 정비일과 대여",
        "level": "상",
        "prompt": DATA_DESC + "\n- ① 달마다 새로 시작하는 `대여수` 누적합을 만들고, 5월 누적이 처음으로 5,000 이상이 되는 날을 `YYYY-MM-DD` 문자열로 구하시오.  \n  ☞ **【제출 형식】** 문자열\n- ② `rep`로 날짜별 정비 건수를 세어 `df`의 날짜에 맞추고(없는 날은 0), 정비가 1건 이상 있었던 날의 `대여수` 평균에서 정비가 없던 날의 평균을 뺀 값을 구하시오.  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림\n- ③ `대여수`의 주별 합계(`\"W\"`)에 4주 이동평균을 구했을 때 그 최댓값을 구하시오.  \n  ☞ **【제출 형식】** 소수 첫째 자리까지 반올림",
        "stub": HEAD_REP + "\n# 직접 작성\n",
        "solution": HEAD_REP + '\ncum = df["대여수"].groupby(df.index.month).cumsum()\nmay = cum.loc["2026-05"]\nans7_day = may[may >= 5000].index[0].strftime("%Y-%m-%d")\n\ncnt = rep["비용"].resample("D").count().reindex(df.index, fill_value=0)\nwith_rep = df.loc[cnt > 0, "대여수"].mean()\nwithout_rep = df.loc[cnt == 0, "대여수"].mean()\nans7_gap = round(float(with_rep - without_rep), 1)\n\nweekly = df["대여수"].resample("W").sum()\nans7_roll = round(float(weekly.rolling(4).mean().max()), 1)\n',
        "check": 'check("① 5월 누적 5,000 돌파일", ans7_day, "2026-05-18")\ncheck("② 정비일 평균 - 비정비일 평균", ans7_gap, -0.8)\ncheck("③ 주별 합계 4주 이동평균 최댓값", ans7_roll, 2299.8)\n',
        "explain": "① `groupby(df.index.month).cumsum()`은 달이 바뀌면 0부터 다시 쌓습니다. 그냥 `cumsum()`을 쓰면 1월부터 쌓인 값이라 5월 첫날에 이미 5,000을 넘습니다. ② 날짜별 정비 건수는 첫 기록일부터 마지막 기록일까지 180일만 덮으므로 `reindex`로 `df`의 181일에 맞추고 빈 날을 0으로 채운 뒤 불리언 마스크로 두 집단을 나눕니다. 차이가 작다면 '정비가 있는 날 대여가 줄어든다'는 증거는 약한 셈입니다. ③ 마지막 주는 화요일까지만 있는 부분 주라 합계가 작지만, 4주 평균의 최댓값은 그 직전 구간에서 나옵니다.",
        "hints": [
            "① `df[\"대여수\"].groupby(df.index.month).cumsum()`에서 `.loc[\"2026-05\"]`로 5월만 고른 뒤 조건을 만족하는 첫 인덱스. ② `rep[\"비용\"].resample(\"D\").count().reindex(df.index, fill_value=0)`. ③ `resample(\"W\").sum()` 뒤 `rolling(4).mean()`.",
            "① `may = cum.loc[\"2026-05\"]; may[may >= 5000].index[0].strftime(\"%Y-%m-%d\")` ② `df.loc[cnt > 0, \"대여수\"].mean() - df.loc[cnt == 0, \"대여수\"].mean()` ③ `df[\"대여수\"].resample(\"W\").sum().rolling(4).mean().max()`",
        ],
    },
]
