"""pandas 입문 0단계: numpy 기초 (창작 문제)"""
import numpy as np
import pandas as pd

SLUG = "p0_00_numpy_basics"
TITLE = "0단계 · numpy 기초: 배열, 인덱싱, 브로드캐스팅, 통계"
INTRO = """\
**유형:** pandas 입문 준비 · **도구:** numpy
**진행 방식:**
1. 문제의 **제공된 데이터**를 읽고 **Instructions**(소문항)를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 사용자 코딩` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다.

> pandas는 내부적으로 numpy 배열 위에서 움직입니다. 배열 연산을 알면 pandas가 훨씬 쉬워집니다.
> 모든 데이터는 직접 만든 **가상 자료**입니다. **예상 시간:** 25분"""


def generate(outdir):
    rng = np.random.default_rng(1300)
    days = np.arange(30)
    season = 3.0 * np.sin(days / 30 * np.pi)          # 한 달 동안 서서히 올랐다 내려가는 흐름
    common = rng.normal(0, 1.5, 30)                      # 세 도시가 함께 받는 날씨 변동
    seoul = 23 + season + common + rng.normal(0, 1.0, 30)
    busan = 22 + 0.6 * season + 0.8 * common + rng.normal(0, 1.0, 30)
    jeju = 24 + 0.4 * season + 0.5 * common + rng.normal(0, 1.2, 30)
    df = pd.DataFrame({"서울": seoul, "부산": busan, "제주": jeju}).round(1)
    df.to_csv(outdir / "daily_temp.csv", index=False, encoding="utf-8")


DATA_DESC = "제공된 데이터(daily_temp.csv)는 가상의 30일 동안 서울·부산·제주의 낮 최고기온(℃)을 기록한 자료이다. 열 순서는 서울, 부산, 제주이다."
LOAD = 'temps = np.loadtxt("data/daily_temp.csv", delimiter=",", skiprows=1, encoding="utf-8")   # 30행 × 3열\n'

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 배열 만들기와 모양 바꾸기
`np.arange(시작, 끝)`은 끝을 **포함하지 않는** 연속 숫자 배열을 만들고, `reshape(행, 열)`로 모양을 바꿉니다. `.sum()`은 전체 합, `a[:, 2]`는 모든 행의 3번째 열입니다. 인덱스는 0부터이고 `-1`은 마지막입니다.

```python
a = np.arange(1, 7).reshape(2, 3)   # [[1 2 3] [4 5 6]]
a.sum()        # 21
a[:, -1]       # [3 6]  마지막 열
a[0]           # [1 2 3]  첫 행
```""",
        "title": "배열 만들기와 열 합",
        "level": "하",
        "prompt": "- 1부터 24까지의 정수를 4행 6열 배열 `a`로 만드시오. (빈칸 2개)\n- ① 배열 `a` 전체 합을 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 마지막 열의 합을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)",
        "stub": 'import numpy as np\n\na = np.arange(1, ____).reshape(4, ____)\nans1_total = int(a.sum())\nans1_lastcol = int(a[:, ____].sum())\n',
        "solution": 'import numpy as np\n\na = np.arange(1, 25).reshape(4, 6)\nans1_total = int(a.sum())\nans1_lastcol = int(a[:, -1].sum())\n',
        "check": 'check("① 전체 합", ans1_total, {a})\ncheck("② 마지막 열 합", ans1_lastcol, {b})\n',
        "explain": "`np.arange(1, 25)`는 1~24입니다(끝값 25는 포함되지 않음). 24개를 4행 6열로 바꾸면 마지막 열은 6, 12, 18, 24이고 합은 60입니다. 1~24의 합은 24×25/2 = 300입니다.",
        "hints": [
            "`arange`의 끝값은 포함되지 않습니다. 24까지 담으려면 끝값은? 4행이면 열은 24÷4입니다. 마지막 열은 음수 인덱스로 가리킵니다.",
            "빈칸은 순서대로 `25`, `6`, `-1`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 슬라이싱과 불리언 마스크
`a[:7]`은 앞 7개, `a[3:10]`은 3번째부터 9번째까지입니다. 조건식 `a > 25`는 True/False 배열(마스크)이고, 이를 `sum()`하면 True의 개수가 됩니다.

```python
x = np.array([20, 26, 31, 24, 28])
x[:3]              # [20 26 31]
(x > 25).sum()     # 3
x[x > 25]          # [26 31 28]
```""",
        "title": "서울 기온 슬라이싱과 조건 세기",
        "level": "하",
        "prompt": DATA_DESC + "\n- `temps`의 첫 번째 열을 서울 기온 `seoul`로 둡니다.\n- ① 처음 7일(1~7일)의 평균 기온을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림\n- ② 기온이 25℃를 넘는 날의 수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)",
        "stub": "import numpy as np\n\n" + LOAD + 'seoul = temps[:, 0]\nans2_first7 = round(seoul[:____].mean(), 2)\nans2_hot = int((seoul > ____).sum())\n',
        "solution": "import numpy as np\n\n" + LOAD + 'seoul = temps[:, 0]\nans2_first7 = round(seoul[:7].mean(), 2)\nans2_hot = int((seoul > 25).sum())\n',
        "check": 'check("① 처음 7일 평균", ans2_first7, {a})\ncheck("② 25℃ 초과 일수", ans2_hot, {b})\n',
        "explain": "`temps[:, 0]`은 모든 행의 첫 번째 열(서울)입니다. `seoul[:7]`은 인덱스 0~6, 즉 7일치입니다. `seoul > 25`는 True/False 배열이고 True를 1로 세어 `sum()`하면 일수가 됩니다.",
        "hints": [
            "슬라이스 `[:n]`은 앞에서 n개를 가져옵니다. 처음 7일이면 n은? 두 번째는 문제에 적힌 기준값을 넣습니다.",
            "빈칸은 순서대로 `7`, `25`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 브로드캐스팅 (모양이 다른 배열끼리 계산)
배열에 숫자 하나를 더하거나 곱하면 모든 원소에 적용됩니다. 또 `(30, 3)` 배열에서 열별 평균 `(3,)`을 빼면, 각 열에서 자기 열 평균이 빠집니다.

```python
a = np.array([[1, 2], [3, 4]])
a * 10                     # 모든 원소 ×10
a - a.mean(axis=0)         # 열별 평균(2, 3)을 뺌 → [[-1 -1] [1 1]]
```
`axis=0`은 **행 방향으로 접어서 열별** 결과를, `axis=1`은 행별 결과를 줍니다.""",
        "title": "섭씨→화씨 변환과 도시별 평균 빼기",
        "level": "중",
        "prompt": DATA_DESC + "\n- ① 모든 기온을 화씨로 바꿔(화씨 = 섭씨×9/5+32) `fahr`를 만들고, 부산(두 번째 열)의 화씨 평균을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림\n- ② 각 열(도시)에서 자기 열의 평균을 뺀 `centered`를 만들고, 제주(세 번째 열)의 `centered` 최댓값을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림",
        "stub": "import numpy as np\n\n" + LOAD + 'fahr = temps * ____ / 5 + 32\nans3_busan_f = round(fahr[:, 1].mean(), 2)\ncentered = temps - temps.mean(axis=____)\nans3_jeju_max = round(centered[:, 2].max(), 2)\n',
        "solution": "import numpy as np\n\n" + LOAD + 'fahr = temps * 9 / 5 + 32\nans3_busan_f = round(fahr[:, 1].mean(), 2)\ncentered = temps - temps.mean(axis=0)\nans3_jeju_max = round(centered[:, 2].max(), 2)\n',
        "check": 'check("① 부산 화씨 평균", ans3_busan_f, {a})\ncheck("② 제주 centered 최댓값", ans3_jeju_max, {b})\n',
        "explain": "`temps * 9 / 5 + 32`는 모든 원소에 적용됩니다(브로드캐스팅). 열별 평균은 `axis=0`이며 모양 `(3,)`이 `(30, 3)`에 맞춰 늘어나 각 열에서 자기 평균이 빠집니다.",
        "hints": [
            "화씨 식은 섭씨×9/5+32입니다. 열(도시)마다 하나씩 평균을 내려면 행 방향으로 접습니다. `axis`를 0으로 할까요, 1로 할까요? `axis=1`이면 날짜별 평균이 됩니다.",
            "빈칸은 순서대로 `9`, `0`입니다. `temps.mean(axis=0)`은 길이 3의 도시별 평균입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 통계 함수: `mean`, `std`, `percentile`, `argmax`
- `a.std()`는 기본이 **모집단 표준편차(ddof=0)** 입니다. pandas `Series.std()`는 표본 표준편차(ddof=1)이니 헷갈리지 마세요.
- `np.percentile(a, 90)`은 90번째 백분위수입니다.
- `argmax()`는 최댓값이 있는 **위치(인덱스)** 를 줍니다.

```python
x = np.array([1, 2, 3, 4, 100])
x.std()                   # 39.0...
np.percentile(x, 50)      # 3.0 (중앙값)
x.argmax()                # 4
```""",
        "title": "표준편차, 90% 백분위수, 가장 더운 도시",
        "level": "중",
        "prompt": DATA_DESC + "\n- `seoul`은 첫 번째 열입니다.\n- ① 서울 기온의 표준편차를 numpy 기본값으로 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림\n- ② 서울 기온의 90번째 백분위수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림\n- ③ 도시별 평균 기온이 가장 높은 도시의 열 번호(0, 1, 2)를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 정수(integer)",
        "stub": "import numpy as np\n\n" + LOAD + 'seoul = temps[:, 0]\nans4_std = round(seoul.____(), 2)\nans4_p90 = round(np.percentile(seoul, ____), 2)\nans4_city = int(temps.mean(axis=____).argmax())\n',
        "solution": "import numpy as np\n\n" + LOAD + 'seoul = temps[:, 0]\nans4_std = round(seoul.std(), 2)\nans4_p90 = round(np.percentile(seoul, 90), 2)\nans4_city = int(temps.mean(axis=0).argmax())\n',
        "check": 'check("① 서울 표준편차", ans4_std, {a})\ncheck("② 서울 90% 백분위수", ans4_p90, {b})\ncheck("③ 가장 더운 도시 열 번호", ans4_city, {c})\n',
        "explain": "`seoul.std()`는 ddof=0입니다. 같은 값을 `pd.Series(seoul).std()`로 구하면 ddof=1이라 조금 더 큽니다. 도시별 평균은 `axis=0`으로 구해 길이 3 배열이 되고 `argmax()`가 그 위치를 줍니다.",
        "hints": [
            "① 표준편차 메서드 이름은 `std`입니다. ② 백분위수는 0~100 사이 숫자를 받습니다. ③ 도시별(열별) 평균을 내려면 `axis`는 어느 방향일까요?",
            "빈칸은 순서대로 `std`, `90`, `0`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 조건에 따라 값 고르기 `np.where`
`np.where(조건, 참일 때 값, 거짓일 때 값)`은 원소마다 조건을 따져 값을 고릅니다. 여러 조건은 `np.where`를 안에 한 번 더 씁니다.

```python
x = np.array([10, 25, 31])
np.where(x >= 30, 2, np.where(x >= 20, 1, 0))   # [0 1 2]
```""",
        "title": "더위 등급 매기기",
        "level": "중",
        "prompt": DATA_DESC + "\n- `seoul`은 첫 번째 열입니다.\n- 서울 기온이 28℃ 이상이면 2(매우 더움), 22℃ 이상이면 1(더움), 그 미만은 0(보통)으로 `grade`를 만드시오. (빈칸 2개)\n- ① 등급이 2인 날의 수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 등급이 1인 날의 수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ③ 등급 값의 총합을 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)",
        "stub": "import numpy as np\n\n" + LOAD + 'seoul = temps[:, 0]\ngrade = np.where(seoul >= ____, 2, np.where(seoul >= ____, 1, 0))\nans5_level2 = int((grade == 2).sum())\nans5_level1 = int((grade == 1).sum())\nans5_sum = int(grade.sum())\n',
        "solution": "import numpy as np\n\n" + LOAD + 'seoul = temps[:, 0]\ngrade = np.where(seoul >= 28, 2, np.where(seoul >= 22, 1, 0))\nans5_level2 = int((grade == 2).sum())\nans5_level1 = int((grade == 1).sum())\nans5_sum = int(grade.sum())\n',
        "check": 'check("① 등급 2인 날", ans5_level2, {a})\ncheck("② 등급 1인 날", ans5_level1, {b})\ncheck("③ 등급 합", ans5_sum, {c})\n',
        "explain": "바깥 `np.where`가 먼저 28℃ 이상을 2로 정하고, 나머지에 대해 안쪽 `np.where`가 22℃ 이상이면 1, 아니면 0을 정합니다. 큰 기준부터 쓰는 것이 중요합니다.",
        "hints": [
            "바깥 조건이 더 높은 기준(2등급)입니다. 문제에 적힌 두 기준값을 큰 값부터 넣으세요.",
            "빈칸은 순서대로 `28`, `22`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 여러 배열 연산 조합
- `np.diff(a)`는 이웃한 값의 차이(뒤 − 앞)로 길이가 1 줄어듭니다.
- `np.corrcoef(x, y)[0, 1]`은 두 배열의 피어슨 상관계수입니다.
- `a.argmax() + 1`처럼 인덱스를 일차(1부터)로 바꿀 수 있습니다.

```python
x = np.array([3, 5, 4, 8])
np.diff(x)                   # [ 2 -1  4]
(np.diff(x) > 0).sum()       # 2
```""",
        "title": "종합: 최고 기온일, 증가한 날, 도시 간 상관",
        "level": "상",
        "prompt": DATA_DESC + "\n- ① 서울 기온이 가장 높았던 날은 며칠째인지 구하시오. (1일째부터 센다. 최댓값이 여러 개면 가장 이른 날)  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 세 도시의 일별 평균 기온(행별 평균)이 **전날보다 오른 날**의 수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ③ 서울과 부산 기온의 피어슨 상관계수를 구하시오.  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림",
        "stub": "import numpy as np\n\n" + LOAD + '# 사용자 코딩\nans6_peak_day = None   # ① 여기에 작성\nans6_rise_days = None  # ② 여기에 작성\nans6_corr = None       # ③ 여기에 작성\n',
        "solution": "import numpy as np\n\n" + LOAD + 'ans6_peak_day = int(temps[:, 0].argmax()) + 1\ndaily_mean = temps.mean(axis=1)\nans6_rise_days = int((np.diff(daily_mean) > 0).sum())\nans6_corr = round(np.corrcoef(temps[:, 0], temps[:, 1])[0, 1], 3)\n',
        "check": 'check("① 서울 최고 기온일(일째)", ans6_peak_day, {a})\ncheck("② 평균 기온이 오른 날 수", ans6_rise_days, {b})\ncheck("③ 서울·부산 상관계수", ans6_corr, {c})\n',
        "explain": "① `argmax()`는 0부터 센 위치이므로 +1을 해서 일차로 바꿉니다. ② 일별 평균은 `axis=1`(행별 평균)이고 `np.diff`가 뒤−앞이라 양수가 '오른 날'입니다. ③ `np.corrcoef`는 2×2 행렬을 돌려주므로 `[0, 1]`에서 값을 꺼냅니다.",
        "hints": [
            "① `argmax()`에 1을 더합니다. ② 날짜별 평균은 `temps.mean(axis=1)`, 그 차이는 `np.diff`, 0보다 큰 값을 셉니다. ③ `np.corrcoef(x, y)`는 2×2 행렬입니다.",
            "`int(temps[:, 0].argmax()) + 1`, `int((np.diff(temps.mean(axis=1)) > 0).sum())`, `round(np.corrcoef(temps[:, 0], temps[:, 1])[0, 1], 3)`",
        ],
    },
]

# <EXP> (tools 스크립트가 정답 코드를 실행해 자동으로 채우는 기대값)
_EXP = [
    {'a': 300, 'b': 60},
    {'a': 23.04, 'b': 14},
    {'a': 74.07, 'b': 2.43},
    {'a': 2.13, 'b': 27.74, 'c': 2},
    {'a': 3, 'b': 23, 'c': 29},
    {'a': 9, 'b': 16, 'c': 0.708},
]
# </EXP>
for _p, _e in zip(PROBLEMS, _EXP):
    _p["check"] = _p["check"].format(**{k: repr(v) for k, v in _e.items()})
