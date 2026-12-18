SLUG = "np05_random_stats"
TITLE = "5. 난수와 기술통계"
INTRO = """\
**목표:** `np.random.default_rng(seed)`로 재현 가능한 난수를 만들고(정수·균등·정규), 평균·표준편차·중앙값·백분위수와 `argmax`·`argsort`로 데이터를 요약한 뒤, 간단한 확률 시뮬레이션을 해 봅니다.
**진행 방식 (DataCamp 스타일):**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. 코드 셀의 `____` 빈칸을 채워 완성합니다. (상 난이도는 처음부터 직접 작성)
3. 바로 아래 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 계속 틀리면 힌트가 더 구체적이 됩니다.

> 난수 문제는 특정 숫자 대신 **모양·범위·재현성·대략적인 크기**를 채점합니다. 그래서 seed가 같으면 언제 어디서 실행해도 통과합니다.

**예상 시간:** 45분"""

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 난수 생성기와 seed: `np.random.default_rng`
컴퓨터의 난수는 정해진 규칙으로 만든 **유사 난수**입니다. 시작값(seed)이 같으면 언제나 같은 수열이 나오므로, 실험을 다른 사람이 똑같이 **재현**할 수 있습니다. 요즘 numpy에서는 생성기 객체를 먼저 만들고 그 메서드를 씁니다.

```python
import numpy as np

rng = np.random.default_rng(0)
rng.integers(1, 7, size=3)     # 1 이상 7 미만 정수 3개 (주사위)
```
`integers(low, high)`는 `arange`처럼 **high를 포함하지 않습니다.**""",
        "title": "seed를 고정한 주사위",
        "level": "하",
        "prompt": "- seed 7로 생성기 `rng`를 만드세요. (빈칸 1개)\n- 주사위(1~6)를 20번 던진 결과 `rolls`를 만드세요. (빈칸 2개)\n- 같은 seed로 새 생성기를 만들어 다시 던진 `again`이 `rolls`와 같은지 확인합니다. (작성되어 있음)",
        "stub": "import numpy as np\n\nrng = np.random.default_rng(____)\nrolls = rng.integers(1, ____, size=____)\n\nagain = np.random.default_rng(7).integers(1, 7, size=20)\n",
        "solution": "import numpy as np\n\nrng = np.random.default_rng(7)\nrolls = rng.integers(1, 7, size=20)\n\nagain = np.random.default_rng(7).integers(1, 7, size=20)\n",
        "check": 'check("rolls 모양", rolls.shape, (20,))\ncheck("rolls 범위 1~6", bool(rolls.min() >= 1 and rolls.max() <= 6), True)\ncheck("같은 seed면 같은 결과 (rolls == again)", bool(np.array_equal(rolls, again)), True)\n',
        "explain": "`integers(1, 7)`은 1~6을 고릅니다. high에 6을 쓰면 6이 절대 나오지 않는 주사위가 되니 주의하세요. seed 7로 만든 두 생성기는 똑같은 수열을 내므로 `rolls`와 `again`이 같고, 그래서 이 문제의 채점이 언제나 같은 결과를 냅니다.",
        "hints": [
            "seed는 문제에 적힌 수입니다. `integers`의 high는 포함되지 않으니 6까지 나오게 하려면? 던진 횟수가 size입니다.",
            "빈칸은 차례로 `7`, `7`, `20`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 균등분포 난수: `rng.random`, `rng.uniform`
- `rng.random(size)`: 0 이상 1 **미만**의 실수를 고르게 뽑습니다. size에 튜플을 주면 그 모양의 배열이 됩니다.
- `rng.uniform(low, high, size)`: low 이상 high 미만으로 범위를 바꿉니다.

```python
rng = np.random.default_rng(1)
rng.random((2, 3)).shape        # (2, 3)
rng.uniform(-1, 1, size=5)      # -1 이상 1 미만 실수 5개
```""",
        "title": "0~1 표와 5~10 사이 실수",
        "level": "하",
        "prompt": "- seed 42로 만든 `gen`으로 0~1 사이 실수를 3행 4열로 뽑아 `grid01`에 저장하세요. (빈칸 1개)\n- 같은 `gen`으로 5 이상 10 미만 실수 1000개를 뽑아 `waits`에 저장하세요. (빈칸 3개)",
        "stub": "gen = np.random.default_rng(42)\ngrid01 = gen.random(____)\nwaits = gen.uniform(____, ____, size=____)\n",
        "solution": "gen = np.random.default_rng(42)\ngrid01 = gen.random((3, 4))\nwaits = gen.uniform(5, 10, size=1000)\n",
        "check": 'check("grid01 모양", grid01.shape, (3, 4))\ncheck("grid01 값 (seed 42)", bool(np.allclose(grid01, np.random.default_rng(42).random((3, 4)))), True)\ncheck("waits 개수", waits.size, 1000)\ncheck("waits 값 (같은 gen으로 이어서)", bool(np.allclose(waits, np.random.default_rng(42).uniform(5, 10, size=1012)[12:])), True)\n',
        "explain": "`random((3, 4))`처럼 모양은 튜플로 줍니다. `uniform(5, 10, size=1000)`의 평균은 대략 범위의 가운데인 7.5 근처가 됩니다. seed 42로 만든 생성기는 언제 실행해도 같은 수를 내므로, 채점은 같은 seed로 새로 만든 생성기의 값과 비교합니다. `grid01`의 12개를 먼저 뽑고 **이어서** `waits`를 뽑으므로, 순서를 바꾸거나 범위를 다르게 주면 값이 달라집니다.",
        "hints": [
            "3행 4열은 튜플 `(3, 4)`로 넘깁니다. `uniform`은 (최솟값, 최댓값, size=개수) 순서입니다.",
            "빈칸은 차례로 `(3, 4)`, `5`, `10`, `1000`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 정규분포 난수: `rng.normal(평균, 표준편차, size)`
키나 측정 오차처럼 평균 근처에 많이 모이고 멀어질수록 드문 값은 정규분포로 흉내 냅니다. 정규분포에서는 값의 약 68%가 평균 ± 1 표준편차 안에 들어갑니다.

```python
rng = np.random.default_rng(3)
x = rng.normal(0, 1, size=5)   # 표준정규분포에서 5개
```
표본이 많을수록 표본 평균·표준편차가 지정한 값에 가까워집니다. 그래서 채점은 "정확히 같다"가 아니라 "충분히 가깝다"로 합니다.""",
        "title": "가상의 키 1만 명",
        "level": "중",
        "prompt": "- seed 2024로 평균 170, 표준편차 6인 정규분포에서 10000개를 뽑아 `heights`에 저장하세요. (빈칸 3개)\n- 평균 ± 1 표준편차(164~176) 안에 든 비율을 `within1`에 저장하세요. 마스크의 평균이 곧 비율입니다. (빈칸 1개)",
        "stub": "rng_h = np.random.default_rng(2024)\nheights = rng_h.normal(____, ____, size=____)\nwithin1 = ((heights >= 164) & (heights <= 176)).____()\n",
        "solution": "rng_h = np.random.default_rng(2024)\nheights = rng_h.normal(170, 6, size=10000)\nwithin1 = ((heights >= 164) & (heights <= 176)).mean()\n",
        "check": 'check("heights 개수", heights.size, 10000)\ncheck("표본 평균이 170 근처", bool(abs(heights.mean() - 170) < 0.2), True)\ncheck("표본 표준편차가 6 근처", bool(abs(heights.std() - 6) < 0.1), True)\ncheck("±1σ 비율이 약 68%", bool(abs(float(within1) - 0.6827) < 0.02), True)\n',
        "explain": "`normal(170, 6, size=10000)`은 순서대로 평균·표준편차·개수입니다. True/False 마스크의 `mean()`은 True의 비율이므로 ±1σ 안에 든 사람의 비율이 되고, 이론값 약 0.6827에 가깝게 나옵니다. 개수를 100으로 줄여 보면 비율이 훨씬 크게 흔들리는 것도 확인해 보세요.",
        "hints": [
            "`normal`의 인자는 (평균, 표준편차, size=개수) 순서입니다. True의 비율은 마스크의 평균입니다.",
            "빈칸은 차례로 `170`, `6`, `10000`, `mean`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 중심과 퍼짐: 평균·중앙값·사분위수·표본 표준편차
- `np.median(x)`: 정렬했을 때 가운데 값. 극단값 하나에 잘 흔들리지 않습니다.
- `np.percentile(x, [25, 75])`: 1사분위수(Q1)와 3사분위수(Q3). 그 차이 Q3 − Q1이 **사분위범위(IQR)** 입니다.
- `x.std(ddof=1)`: 표본 표준편차. 표본으로 모집단의 퍼짐을 추정할 때는 n이 아니라 n − 1로 나눕니다.

```python
x = np.array([1, 2, 3, 4, 100])
x.mean(), np.median(x)    # 22.0, 3.0  ← 평균은 100에 끌려감
```""",
        "title": "대기 시간 요약하기",
        "level": "중",
        "prompt": "- `wait`는 손님 10명의 대기 시간(분)이고, 마지막 손님만 유난히 오래 기다렸습니다.\n- 평균과 중앙값을 `w_mean`, `w_median`에 저장하세요. (빈칸 1개)\n- 1·3사분위수 `q1`, `q3`와 사분위범위 `iqr`을 구하세요. (빈칸 2개)\n- 표본 표준편차를 `w_sd`에 저장하세요. (빈칸 1개)",
        "stub": "wait = np.array([3, 7, 2, 9, 4, 12, 5, 8, 6, 30])\nw_mean = wait.mean()\nw_median = np.____(wait)\nq1, q3 = np.percentile(wait, [____, 75])\niqr = q3 - ____\nw_sd = wait.std(ddof=____)\n",
        "solution": "wait = np.array([3, 7, 2, 9, 4, 12, 5, 8, 6, 30])\nw_mean = wait.mean()\nw_median = np.median(wait)\nq1, q3 = np.percentile(wait, [25, 75])\niqr = q3 - q1\nw_sd = wait.std(ddof=1)\n",
        "check": 'check("w_mean", round(float(w_mean), 4), 8.6)\ncheck("w_median", round(float(w_median), 4), 6.5)\ncheck("q1, q3", (round(float(q1), 4), round(float(q3), 4)), (4.25, 8.75))\ncheck("iqr", round(float(iqr), 4), 4.5)\ncheck("w_sd", round(float(w_sd), 4), 8.0857)\n',
        "explain": "30분짜리 한 명 때문에 평균(8.6)이 중앙값(6.5)보다 크게 끌려 올라갔습니다. 이렇게 한쪽으로 치우친 자료에서는 중앙값과 IQR이 '보통의 손님'을 더 잘 설명합니다. numpy의 `percentile`은 기본으로 정렬된 값 사이를 선형 보간하므로 Q1이 4.25처럼 자료에 없는 값이 될 수 있습니다.",
        "hints": [
            "중앙값 함수는 `np.median`, 1사분위수는 25번째 백분위수입니다. IQR은 Q3 − Q1이고, 표본 표준편차는 `ddof=1`입니다.",
            "빈칸은 차례로 `median`, `25`, `q1`, `1`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 값이 아니라 위치: `argmax`, `argmin`
`max()`는 가장 큰 **값**을, `argmax()`는 가장 큰 값이 있는 **인덱스**를 돌려줍니다. 인덱스를 알면 같은 순서로 놓인 다른 배열(이름표 등)에서 해당 항목을 꺼낼 수 있습니다.

```python
temp = np.array([21.5, 24.0, 19.8])
place = np.array(["A동", "B동", "C동"])
place[temp.argmax()]     # 'B동'
```""",
        "title": "가장 따뜻한 도시와 가장 추운 도시",
        "level": "중",
        "prompt": "- `cities`와 `avg_temp`는 같은 순서로 놓인 도시 이름과 연평균 기온입니다. (연습용으로 지어낸 값)\n- 가장 따뜻한 도시의 인덱스를 `hot_idx`에, 그 이름을 `hottest`에 저장하세요. (빈칸 2개)\n- 가장 추운 도시의 이름을 `coldest`에 저장하세요. (빈칸 1개)",
        "stub": "cities = np.array([\"서울\", \"부산\", \"대구\", \"광주\", \"대전\"])\navg_temp = np.array([12.5, 15.1, 13.8, 14.2, 13.0])\nhot_idx = avg_temp.____()\nhottest = cities[____]\ncoldest = cities[avg_temp.____()]\n",
        "solution": "cities = np.array([\"서울\", \"부산\", \"대구\", \"광주\", \"대전\"])\navg_temp = np.array([12.5, 15.1, 13.8, 14.2, 13.0])\nhot_idx = avg_temp.argmax()\nhottest = cities[hot_idx]\ncoldest = cities[avg_temp.argmin()]\n",
        "check": 'check("hot_idx", int(hot_idx), 1)\ncheck("hottest", str(hottest), "부산")\ncheck("coldest", str(coldest), "서울")\n',
        "explain": "`avg_temp.argmax()`는 15.1이 있는 인덱스 1이고, 같은 순서로 놓인 `cities[1]`이 부산입니다. 값(`max`)만 알면 어느 도시인지 다시 찾아야 하지만, 위치(`argmax`)를 알면 이름·날짜 같은 다른 정보를 바로 꺼낼 수 있습니다.",
        "hints": [
            "가장 큰 값의 위치는 `argmax`, 가장 작은 값의 위치는 `argmin`입니다. 이름은 방금 구한 인덱스로 꺼냅니다.",
            "빈칸은 차례로 `argmax`, `hot_idx`, `argmin`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 정렬 순서: `np.sort`와 `argsort`
- `np.sort(x)`: 값을 오름차순으로 정렬한 **새 배열**
- `x.argsort()`: 오름차순으로 정렬했을 때 **원래 몇 번째 원소가 오는지**를 담은 인덱스 배열

내림차순 상위 k개는 `x.argsort()[::-1][:k]`로 구합니다(오름차순 순서를 뒤집은 뒤 앞에서 k개).

```python
x = np.array([30, 10, 20])
x.argsort()          # [1 2 0]
x[x.argsort()]       # [10 20 30]  (= np.sort(x))
```""",
        "title": "상위 3명 뽑기",
        "level": "중",
        "prompt": "- `players`와 `points`는 같은 순서로 놓인 선수 이름과 점수입니다.\n- 점수를 오름차순으로 정렬한 배열을 `sorted_pts`에 저장하세요. (빈칸 1개)\n- 점수가 높은 순서로 상위 3명의 인덱스를 `top3_idx`에 저장하세요. (빈칸 2개)\n- 그 선수들의 이름을 `top3_names`에 저장하세요. (작성되어 있음)",
        "stub": "players = np.array([\"가온\", \"나래\", \"다솜\", \"라온\", \"마루\", \"바다\"])\npoints = np.array([72, 95, 64, 88, 79, 91])\nsorted_pts = np.____(points)\ntop3_idx = points.argsort()[::____][:____]\ntop3_names = players[top3_idx]\n",
        "solution": "players = np.array([\"가온\", \"나래\", \"다솜\", \"라온\", \"마루\", \"바다\"])\npoints = np.array([72, 95, 64, 88, 79, 91])\nsorted_pts = np.sort(points)\ntop3_idx = points.argsort()[::-1][:3]\ntop3_names = players[top3_idx]\n",
        "check": 'check("sorted_pts", sorted_pts.tolist(), [64, 72, 79, 88, 91, 95])\ncheck("top3_idx", top3_idx.tolist(), [1, 5, 3])\ncheck("top3_names", top3_names.tolist(), ["나래", "바다", "라온"])\n',
        "explain": "`argsort()`는 오름차순 인덱스 [2, 0, 4, 3, 5, 1]이고, `[::-1]`로 뒤집으면 큰 점수부터 [1, 5, 3, …]이 됩니다. 앞의 3개를 이름 배열에 넣으면 팬시 인덱싱(numpy 2. 인덱싱과 슬라이싱)으로 상위 3명의 이름이 나옵니다. `np.sort`만 쓰면 점수는 알지만 누구의 점수인지는 잃어버립니다.",
        "hints": [
            "정렬된 값은 `np.sort`. 오름차순 인덱스를 뒤집는 간격은 `-1`, 앞에서 몇 개를 자르나요?",
            "빈칸은 차례로 `sort`, `-1`, `3`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 종합: 몬테카를로 시뮬레이션
확률을 공식으로 구하기 어려울 때는 **실험을 아주 많이 반복**해 비율로 추정합니다. 이를 몬테카를로 방법이라 합니다. 주사위 두 개를 던져 합이 7일 확률은 이론적으로 6/36 = 1/6 ≈ 0.1667입니다. 10만 번 던지면 시뮬레이션 비율도 이 값에 매우 가까워집니다(큰 수의 법칙).

```python
rng = np.random.default_rng(0)
coins = rng.integers(0, 2, size=1000)    # 0 또는 1
(coins == 1).mean()                      # 앞면 비율 ≈ 0.5
```
`integers`에 `size=(행, 열)`을 주면 여러 개를 한 번에 던진 결과를 표로 얻을 수 있습니다.""",
        "title": "주사위 두 개, 합이 7일 확률",
        "level": "상",
        "prompt": "- seed 2026으로 생성기 `rng_sim`을 만드세요. (처음부터 직접 작성)\n- ① 주사위 두 개를 100000번 던진 결과를 모양 `(100000, 2)`인 `dice`로 만드세요.\n- ② 매번의 두 눈의 합 `sums`(모양 `(100000,)`)를 구하세요.\n- ③ 합이 7인 비율 `p7`과 합의 평균 `mean_sum`을 구하세요.",
        "stub": "# 직접 작성\nrng_sim = None\ndice = None\nsums = None\np7 = None\nmean_sum = None\n",
        "solution": "rng_sim = np.random.default_rng(2026)\ndice = rng_sim.integers(1, 7, size=(100000, 2))\nsums = dice.sum(axis=1)\np7 = (sums == 7).mean()\nmean_sum = sums.mean()\n",
        "check": 'check("① dice 모양", dice.shape, (100000, 2))\ncheck("① seed 2026 결과", bool(np.array_equal(dice, np.random.default_rng(2026).integers(1, 7, size=(100000, 2)))), True)\ncheck("② sums 범위 2~12", (sums.shape, int(sums.min()), int(sums.max())), ((100000,), 2, 12))\ncheck("③ p7 ≈ 1/6", bool(abs(float(p7) - 1 / 6) < 0.01), True)\ncheck("③ mean_sum ≈ 7", bool(abs(float(mean_sum) - 7) < 0.05), True)\n',
        "explain": "`integers(1, 7, size=(100000, 2))`로 두 주사위를 한 번에 던지고, 행마다 더하려면 `axis=1`입니다(numpy 3. 벡터 연산과 브로드캐스팅). 마스크 `sums == 7`의 평균이 합이 7인 비율이며 1/6 ≈ 0.1667 근처가 나옵니다. 합의 기댓값은 3.5 + 3.5 = 7이라 평균도 7 가까이 나옵니다. seed 2026이 같으면 던진 결과도 똑같으므로, 채점은 같은 seed로 새로 던진 결과와 비교합니다. 던지는 횟수를 100으로 줄여 결과가 얼마나 흔들리는지 비교해 보세요.",
        "hints": [
            "`rng_sim.integers(1, 7, size=(100000, 2))`로 던지고, 두 열을 더하려면 `sum(axis=1)`입니다. 비율은 마스크의 `mean()`입니다.",
            "`rng_sim = np.random.default_rng(2026)`, `dice = rng_sim.integers(1, 7, size=(100000, 2))`, `sums = dice.sum(axis=1)`, `p7 = (sums == 7).mean()`, `mean_sum = sums.mean()`",
        ],
    },
]
