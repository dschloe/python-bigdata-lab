"""작업형1: 이상치(IQR)·스케일링·날짜 (창작 문제)"""
import numpy as np
import pandas as pd

SLUG = "t1_03_outlier_scale"
TITLE = "작업형1 · 3세트. 이상치와 스케일링"
INTRO = """\
**유형:** 작업형1 (데이터 전처리·집계) · **도구:** pandas  
**진행 방식:**
1. 문제의 **제공된 데이터**를 읽고 **Instructions**(소문항)를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 사용자 코딩` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 실제 시험은 구한 값을 답안 제출 페이지에 입력합니다.

> 모든 데이터는 직접 만든 **가상 자료**이며 실제 시험 문제가 아닙니다.  
> `온도`와 `압력`에는 일부러 이상치를 넣었습니다. **예상 시간:** 35분"""


def generate(outdir):
    rng = np.random.default_rng(303)
    n = 400
    dates = pd.Timestamp("2025-03-01") + pd.to_timedelta(rng.integers(0, 120, n), unit="D")
    temp = np.round(rng.normal(60, 5, n), 1)
    pres = np.round(rng.normal(101, 4, n), 1)
    vib = np.round(rng.gamma(4.0, 0.5, n) + (pd.Series(dates).dt.weekday.values >= 5) * 0.3, 2)
    out_t = rng.choice(n, 20, replace=False)  # 온도 이상치 5%
    temp[out_t[:12]] += rng.uniform(25, 40, 12)
    temp[out_t[12:]] -= rng.uniform(25, 35, 8)
    out_p = rng.choice(n, 16, replace=False)  # 압력 이상치 4%
    pres[out_p] += rng.uniform(25, 45, 16)
    df = pd.DataFrame({
        "장비ID": [f"EQ{int(i):03d}" for i in rng.integers(1, 41, n)],
        "측정일": pd.Series(dates).dt.strftime("%Y-%m-%d"),
        "온도": temp, "압력": pres, "진동": vib,
    })
    df.to_csv(outdir / "sensor_readings.csv", index=False, encoding="utf-8")


DATA_DESC = "제공된 데이터(sensor_readings.csv)는 가상의 제조 설비 센서 측정값 400건에 관한 자료이다."

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 사분위수와 IQR
`quantile(0.25)`는 1사분위수(Q1), `quantile(0.75)`는 3사분위수(Q3)입니다. **IQR = Q3 − Q1**. 보통 `Q1 − 1.5×IQR` 미만, `Q3 + 1.5×IQR` 초과를 이상치로 봅니다.

```python
q1 = s.quantile(0.25)
q3 = s.quantile(0.75)
iqr = q3 - q1
```""",
        "title": "IQR 구하기",
        "level": "하",
        "prompt": DATA_DESC + "\n- ① `온도`의 IQR(Q3 − Q1)을 구하시오. (빈칸 2개)  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림",
        "stub": 'import pandas as pd\n\ndf = pd.read_csv("data/sensor_readings.csv")\nq1 = df["온도"].quantile(____)\nq3 = df["온도"].quantile(____)\nans1_iqr = round(q3 - q1, 2)\n',
        "solution": 'import pandas as pd\n\ndf = pd.read_csv("data/sensor_readings.csv")\nq1 = df["온도"].quantile(0.25)\nq3 = df["온도"].quantile(0.75)\nans1_iqr = round(q3 - q1, 2)\n',
        "check": 'check("① 온도 IQR", ans1_iqr, {a})\n',
        "explain": "1사분위수는 하위 25% 지점(0.25), 3사분위수는 하위 75% 지점(0.75)입니다.",
        "hints": [
            "`quantile`에는 0~1 사이의 비율을 넣습니다. Q1과 Q3는 각각 몇 %일까요?",
            "첫 번째 빈칸은 `0.25`, 두 번째 빈칸은 `0.75`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 이상치 개수 세기
조건식을 `|`(또는)로 묶으면 True/False 마스크가 되고, `sum()`이 True 개수입니다. 조건마다 **괄호**를 칩니다.

```python
mask = (s < low) | (s > high)
mask.sum()
```""",
        "title": "IQR 기준 이상치 개수",
        "level": "중",
        "prompt": DATA_DESC + "\n- ① `온도`에서 `Q1 − 1.5×IQR` 미만이거나 `Q3 + 1.5×IQR` 초과인 값을 이상치로 볼 때, 이상치의 개수를 구하시오. (빈칸 2개)  \n  ☞ **【제출 형식】** 정수(integer)",
        "stub": 'df = pd.read_csv("data/sensor_readings.csv")\nq1 = df["온도"].quantile(0.25)\nq3 = df["온도"].quantile(0.75)\niqr = q3 - q1\nlow = q1 - ____ * iqr\nhigh = q3 + ____ * iqr\nans2_outliers = int(((df["온도"] < low) | (df["온도"] > high)).sum())\n',
        "solution": 'df = pd.read_csv("data/sensor_readings.csv")\nq1 = df["온도"].quantile(0.25)\nq3 = df["온도"].quantile(0.75)\niqr = q3 - q1\nlow = q1 - 1.5 * iqr\nhigh = q3 + 1.5 * iqr\nans2_outliers = int(((df["온도"] < low) | (df["온도"] > high)).sum())\n',
        "check": 'check("① 온도 이상치 개수", ans2_outliers, {a})\n',
        "explain": "온도에는 5%(20개)의 이상치를 심었는데, IQR 기준으로는 정상 범위 가장자리의 값이 더해지거나 빠질 수 있어 정확히 20과 같지 않을 수 있습니다.",
        "hints": [
            "IQR 이상치 기준의 배수는 문제에 적혀 있습니다.",
            "두 빈칸 모두 `1.5`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 Min-Max 스케일링
값을 0~1 범위로 맞춥니다. `(x − min) / (max − min)`.

```python
scaled = (s - s.min()) / (s.max() - s.min())
```""",
        "title": "Min-Max 스케일링 후 평균",
        "level": "중",
        "prompt": DATA_DESC + "\n- ① `압력`을 Min-Max 스케일링(`(x − 최솟값) / (최댓값 − 최솟값)`)한 뒤, 스케일링된 값의 평균을 구하시오. (빈칸 2개)  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림",
        "stub": 'df = pd.read_csv("data/sensor_readings.csv")\nscaled = (df["압력"] - df["압력"].____()) / (df["압력"].____() - df["압력"].min())\nans3_mean = round(scaled.mean(), 3)\n',
        "solution": 'df = pd.read_csv("data/sensor_readings.csv")\nscaled = (df["압력"] - df["압력"].min()) / (df["압력"].max() - df["압력"].min())\nans3_mean = round(scaled.mean(), 3)\n',
        "check": 'check("① 스케일링한 압력의 평균", ans3_mean, {a})\n',
        "explain": "압력의 이상치(큰 값 방향)가 최댓값을 크게 만들어서 대부분의 값이 0~1 사이 아래쪽에 몰립니다. Min-Max 스케일링이 이상치에 민감한 이유입니다.",
        "hints": [
            "분자에는 최솟값을, 분모에는 (최댓값 − 최솟값)을 씁니다. 각각 어떤 메서드일까요?",
            "첫 번째 빈칸은 `min`, 두 번째 빈칸은 `max`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 날짜 요일과 표준화(z-score)
`pd.to_datetime(...).dt.weekday`는 월=0 … 일=6입니다. z-score는 `(x − 평균) / 표준편차`이고, `std(ddof=0)`은 **모표준편차**입니다.

```python
wd = pd.to_datetime(df["날짜"]).dt.weekday
z = (s - s.mean()) / s.std(ddof=0)
```""",
        "title": "주말 진동 차이와 z-score",
        "level": "상",
        "prompt": DATA_DESC + "\n- ① `측정일`의 요일을 구해 평일(월~금)과 주말(토·일)로 나눈 뒤, `진동`의 평균이 **주말 − 평일**로 얼마 차이 나는지 구하시오.  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림\n- ② `온도`를 z-score(모표준편차, `ddof=0`)로 표준화했을 때 가장 큰 값을 구하시오.  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림",
        "stub": 'df = pd.read_csv("data/sensor_readings.csv")\n# 사용자 코딩\nans4_diff = None  # ① 여기에 작성\nans4_zmax = None  # ② 여기에 작성\n',
        "solution": 'df = pd.read_csv("data/sensor_readings.csv")\ndf["요일"] = pd.to_datetime(df["측정일"]).dt.weekday\nweekend = df.loc[df["요일"] >= 5, "진동"].mean()\nweekday = df.loc[df["요일"] < 5, "진동"].mean()\nans4_diff = round(weekend - weekday, 3)\nz = (df["온도"] - df["온도"].mean()) / df["온도"].std(ddof=0)\nans4_zmax = round(z.max(), 2)\n',
        "check": 'check("① 주말 − 평일 진동 평균", ans4_diff, {a})\ncheck("② 온도 z-score 최댓값", ans4_zmax, {b})\n',
        "explain": "주말 진동이 평균 0.3 정도 크도록 만들었습니다. z-score 최댓값이 큰 것은 온도의 큰 이상치 때문입니다.",
        "hints": [
            "`dt.weekday >= 5`가 주말입니다. `df.loc[조건, '진동'].mean()`으로 두 평균을 구해 빼세요. z-score는 `(x − 평균) / std(ddof=0)`.",
            "`weekend − weekday`의 순서에 주의하세요. 마지막에 `round(..., 3)`, z-score 최댓값은 `round(z.max(), 2)`.",
        ],
    },
]

# <EXP> (tools 스크립트가 정답 코드를 실행해 자동으로 채우는 기대값)
_EXP = [
    {'a': 6.42},
    {'a': 23},
    {'a': 0.211},
    {'a': 0.395, 'b': 5.64},
]
# </EXP>
for _p, _e in zip(PROBLEMS, _EXP):
    _p["check"] = _p["check"].format(**{k: repr(v) for k, v in _e.items()})
