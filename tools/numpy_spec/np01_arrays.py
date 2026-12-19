SLUG = "np01_arrays"
TITLE = "1. 배열 만들기와 모양"
INTRO = """\
**목표:** `np.array`·`arange`·`linspace`·`zeros`/`ones`로 배열을 만들고, `dtype`·`shape`·`ndim`·`size`로 배열을 읽고, `reshape`로 모양을 바꿉니다.
**진행 방식 (DataCamp 스타일):**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. 코드 셀의 `____` 빈칸을 채워 완성합니다. (상 난이도는 처음부터 직접 작성)
3. 바로 아래 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 계속 틀리면 힌트가 더 구체적이 됩니다.

**예상 시간:** 35분"""

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 리스트에서 배열로: `np.array`와 배열의 세 가지 크기
numpy 배열은 **같은 자료형의 값이 격자 모양으로 놓인 표**라고 생각하면 됩니다. 리스트를 `np.array`에 넣으면 배열이 되고, 리스트 안에 리스트를 넣으면 2차원(행과 열) 배열이 됩니다.

- `shape`: 각 축의 길이를 담은 튜플 (행 수, 열 수)
- `ndim`: 축의 개수 (1차원이면 1, 행렬이면 2)
- `size`: 원소의 총 개수 (= shape 값들의 곱)

```python
import numpy as np

v = np.array([[1, 2], [3, 4], [5, 6]])
v.shape    # (3, 2)
v.ndim     # 2
v.size     # 6
```""",
        "title": "중첩 리스트로 2차원 배열 만들기",
        "level": "하",
        "prompt": "- 세 학생의 국어·영어·수학 점수가 담긴 중첩 리스트를 배열 `grades`로 만드세요. (빈칸 1개)\n- `grades`의 모양, 차원 수, 원소 개수를 각각 `g_shape`, `g_ndim`, `g_size`에 저장하세요. (빈칸 3개)",
        "stub": "import numpy as np\n\ngrades = np.____([[78, 92, 85], [64, 70, 88], [95, 81, 73]])\ng_shape = grades.____\ng_ndim = grades.____\ng_size = grades.____\n",
        "solution": "import numpy as np\n\ngrades = np.array([[78, 92, 85], [64, 70, 88], [95, 81, 73]])\ng_shape = grades.shape\ng_ndim = grades.ndim\ng_size = grades.size\n",
        "check": 'check("grades", grades.tolist(), [[78, 92, 85], [64, 70, 88], [95, 81, 73]])\ncheck("g_shape", g_shape, (3, 3))\ncheck("g_ndim", g_ndim, 2)\ncheck("g_size", g_size, 9)\n',
        "explain": "바깥 리스트의 원소 3개가 행, 안쪽 리스트의 원소 3개가 열이 되어 `shape`는 `(3, 3)`입니다. 축이 행과 열 두 개라 `ndim`은 2, 원소는 3×3 = 9개입니다. 셋 다 괄호 없이 쓰는 **속성**이라는 점도 기억해 두세요.",
        "hints": [
            "리스트를 배열로 바꾸는 함수 이름은 `np.____`이고, 나머지 셋은 모양·차원 수·원소 개수를 뜻하는 속성 이름입니다(괄호 없음).",
            "빈칸은 차례로 `array`, `shape`, `ndim`, `size`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 간격을 정해 만들기: `np.arange(시작, 끝, 간격)`
파이썬의 `range`처럼 **끝값은 포함하지 않습니다.** 셋째 인자로 간격을 줄 수 있고, 간격이 음수이면 거꾸로 셉니다.

```python
np.arange(5)            # [0 1 2 3 4]
np.arange(3, 15, 4)     # [ 3  7 11]
np.arange(10, 0, -3)    # [10  7  4  1]
```""",
        "title": "간격이 있는 수열",
        "level": "하",
        "prompt": "- 5부터 50까지(50 포함) 5씩 커지는 배열 `fives`를 만드세요. (빈칸 2개)\n- 20에서 시작해 4씩 줄어 0보다 큰 값까지만 담은 배열 `down`을 만드세요. (빈칸 1개)",
        "stub": "fives = np.arange(5, ____, ____)\ndown = np.arange(20, 0, ____)\n",
        "solution": "fives = np.arange(5, 51, 5)\ndown = np.arange(20, 0, -4)\n",
        "check": 'check("fives", fives.tolist(), [5, 10, 15, 20, 25, 30, 35, 40, 45, 50])\ncheck("down", down.tolist(), [20, 16, 12, 8, 4])\n',
        "explain": "끝값은 포함되지 않으므로 50을 넣으려면 끝값을 50보다 크고 55 이하인 수(예: 51)로 둡니다. 거꾸로 셀 때는 간격을 음수 `-4`로 주고, 끝값 0은 포함되지 않아 4에서 멈춥니다.",
        "hints": [
            "`arange`의 끝값은 결과에 들어가지 않습니다. 50까지 담으려면 끝값을 50보다 조금 크게 두세요. 줄어드는 수열은 간격이 음수입니다.",
            "빈칸은 차례로 `51`, `5`, `-4`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 개수를 정해 만들기: `np.linspace(시작, 끝, 개수)`
구간을 **같은 간격으로 나눈 점들**을 만듭니다. `arange`와 달리 셋째 인자는 간격이 아니라 **점의 개수**이고, 기본으로 **끝값을 포함**합니다. 그래프의 x축 눈금을 만들 때 자주 씁니다.

```python
np.linspace(0, 10, 3)    # [ 0.  5. 10.]
np.linspace(1, 2, 5)     # [1.   1.25 1.5  1.75 2.  ]
```
점이 n개이면 칸은 n − 1개입니다. 그래서 0~10을 3개의 점으로 나누면 간격이 5입니다.""",
        "title": "구간을 같은 간격으로 나누기",
        "level": "하",
        "prompt": "- 0부터 2까지를 점 9개로 나눈 배열 `ticks`를 만드세요. (빈칸 1개)\n- `ticks`에서 이웃한 두 점의 간격을 `step`에 저장하세요. 둘째 원소에서 첫째 원소를 빼면 됩니다. (빈칸 1개)",
        "stub": "ticks = np.linspace(0, 2, ____)\nstep = ticks[1] - ticks[____]\n",
        "solution": "ticks = np.linspace(0, 2, 9)\nstep = ticks[1] - ticks[0]\n",
        "check": 'check("ticks", ticks.tolist(), [0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0])\ncheck("step", round(float(step), 4), 0.25)\n',
        "explain": "점이 9개면 칸이 8개라 간격은 (2 − 0) / 8 = 0.25입니다. `arange(0, 2, 0.25)`로도 비슷하게 만들 수 있지만 끝값 2가 빠지고, 실수 간격에서는 반올림 오차로 개수가 하나 늘거나 줄 수 있습니다. 개수가 중요할 때는 `linspace`가 안전합니다.",
        "hints": [
            "셋째 인자는 간격이 아니라 만들 점의 개수입니다. 첫째 원소의 인덱스는 무엇일까요?",
            "빈칸은 차례로 `9`, `0`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 채워진 배열: `np.zeros`, `np.ones`, `np.full`
값을 나중에 채울 그릇이 필요할 때 씁니다. 모양은 **튜플**로 넘깁니다. 기본 자료형은 실수(`float64`)이고, `dtype=int`처럼 바꿀 수 있습니다.

```python
np.zeros((2, 3))           # 0.0으로 채운 2행 3열
np.ones(4, dtype=int)      # [1 1 1 1]
np.full((2, 2), 9)         # [[9 9] [9 9]]
```""",
        "title": "빈 좌석표와 기본 점수표",
        "level": "중",
        "prompt": "- 0으로 채운 4행 5열 정수 배열 `seats`를 만드세요. 모양 튜플과 자료형을 채웁니다. (빈칸 2개)\n- 1.0으로 채운 길이 6의 실수 배열 `weights`를 만드세요. (빈칸 1개)\n- 모든 값이 50인 2행 3열 배열 `base`를 만드세요. (빈칸 1개)",
        "stub": "seats = np.zeros(____, dtype=____)\nweights = np.____(6)\nbase = np.full((2, 3), ____)\n",
        "solution": "seats = np.zeros((4, 5), dtype=int)\nweights = np.ones(6)\nbase = np.full((2, 3), 50)\n",
        "check": 'check("seats 모양", seats.shape, (4, 5))\ncheck("seats 정수형", (seats.dtype.kind, int(seats.sum())), ("i", 0))\ncheck("weights", weights.tolist(), [1.0, 1.0, 1.0, 1.0, 1.0, 1.0])\ncheck("weights 실수형", weights.dtype.kind, "f")\ncheck("base", base.tolist(), [[50, 50, 50], [50, 50, 50]])\n',
        "explain": "`np.zeros((4, 5))`처럼 모양은 괄호를 한 겹 더 씌운 튜플로 줍니다. `np.zeros(4, 5)`라고 쓰면 5가 자료형 자리로 들어가 오류가 납니다. `dtype=int`를 주면 0.0이 아닌 정수 0으로 채워집니다.",
        "hints": [
            "2차원 모양은 `(행, 열)` 튜플로 넘기고, 정수형은 `dtype=int`입니다. 1로 채우는 함수 이름은 zeros의 짝입니다.",
            "빈칸은 차례로 `(4, 5)`, `int`, `ones`, `50`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 자료형 `dtype`과 `astype`
배열의 모든 원소는 같은 자료형을 가집니다. 정수와 실수를 섞어 만들면 **더 넓은 쪽(실수)으로 맞춰집니다.** `astype`으로 자료형을 바꾼 **새 배열**을 만들 수 있는데, 실수를 정수로 바꾸면 반올림이 아니라 **소수점 아래를 버립니다.**

```python
a = np.array([1, 2.5])
a.dtype                          # float64
np.array([3.9, -3.9]).astype(int)    # [ 3 -3]
```
`dtype.kind`는 종류를 한 글자로 알려 줍니다. 정수는 `'i'`, 실수는 `'f'`, 참·거짓은 `'b'`입니다.""",
        "title": "섞인 자료형과 형 변환",
        "level": "중",
        "prompt": "- 정수와 실수가 섞인 `mixed`의 자료형 종류(한 글자)를 `mixed_kind`에 저장하세요. (빈칸 1개)\n- `mixed`를 정수형으로 바꾼 배열을 `as_int`에 저장하세요. (빈칸 2개)\n- 결과를 예상한 뒤 채점해 보세요. 2.7과 -1.8이 각각 어떻게 바뀔까요?",
        "stub": "mixed = np.array([4, 2.7, -1.8, 10])\nmixed_kind = mixed.dtype.____\nas_int = mixed.____(____)\n",
        "solution": "mixed = np.array([4, 2.7, -1.8, 10])\nmixed_kind = mixed.dtype.kind\nas_int = mixed.astype(int)\n",
        "check": 'check("mixed_kind", mixed_kind, "f")\ncheck("as_int", as_int.tolist(), [4, 2, -1, 10])\n',
        "explain": "정수 4, 10과 실수 2.7, -1.8을 함께 넣으면 모두 실수로 저장되어 `kind`가 `'f'`입니다. `astype(int)`는 0 쪽으로 잘라 내므로 2.7은 2, -1.8은 -1이 됩니다(-2가 아님). 반올림이 필요하면 `np.round`를 먼저 하고 바꾸세요.",
        "hints": [
            "종류를 한 글자로 알려 주는 속성은 `dtype.____`이고, 자료형을 바꾸는 메서드는 `astype`입니다.",
            "빈칸은 차례로 `kind`, `astype`, `int`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 모양 바꾸기: `reshape`와 `-1`, 다시 펴기: `ravel`
`reshape`는 원소의 순서(행 우선)는 그대로 두고 모양만 바꿉니다. 원소 개수가 맞아야 하며, 한 축에 `-1`을 쓰면 **나머지에 맞게 numpy가 계산**합니다. `ravel()`은 다시 1차원으로 폅니다.

```python
a = np.arange(8)
a.reshape(2, -1).shape    # (2, 4)
a.reshape(-1, 2).shape    # (4, 2)
a.reshape(2, 4).ravel()   # [0 1 2 3 4 5 6 7]
```""",
        "title": "`-1`로 모양 맞추기",
        "level": "중",
        "prompt": "- 0부터 17까지 정수를 담은 `seq`를 열이 3개인 2차원 배열 `tall`로 바꾸세요. 행 수는 `-1`로 맡깁니다. (빈칸 2개)\n- `tall`을 다시 1차원으로 편 배열을 `flat`에 저장하세요. (빈칸 1개)",
        "stub": "seq = np.arange(18)\ntall = seq.reshape(____, ____)\nflat = tall.____()\n",
        "solution": "seq = np.arange(18)\ntall = seq.reshape(-1, 3)\nflat = tall.ravel()\n",
        "check": 'check("tall 모양", tall.shape, (6, 3))\ncheck("tall 둘째 행", tall[1].tolist(), [3, 4, 5])\ncheck("flat", flat.tolist(), list(range(18)))\n',
        "explain": "18개를 열 3개로 나누면 행은 18 ÷ 3 = 6이므로 `-1`이 6으로 계산됩니다. `reshape(3, -1)`이라고 쓰면 행이 3, 열이 6이 되니 순서에 주의하세요. 원소 개수가 나누어떨어지지 않으면(예: `reshape(-1, 4)`) 오류가 납니다.",
        "hints": [
            "`reshape(행, 열)` 순서입니다. 열을 3으로 고정하고 행 자리에 `-1`을 두세요. 다시 펴는 메서드는 `ravel`입니다.",
            "빈칸은 차례로 `-1`, `3`, `ravel`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 종합: 3차원 배열
`reshape`에 숫자를 세 개 주면 3차원 배열이 됩니다. `(2, 2, 3)`은 "2행 3열 표가 2장"이라고 읽으면 편합니다. `c[1, 0]`은 둘째 장의 첫째 행입니다.

```python
c = np.arange(12).reshape(2, 2, 3)
c.ndim       # 3
c[1, 0]      # [6 7 8]
```""",
        "title": "홀수 배열을 2장짜리 표로",
        "level": "상",
        "prompt": "- 1부터 시작하는 홀수 12개(1, 3, …, 23)를 `arange`로 만들어 3행 4열 배열 `odd`에 저장하세요.\n- `odd`를 모양 `(2, 2, 3)`인 배열 `cube`로 바꾸세요.\n- `cube`의 차원 수를 `cube_ndim`에, 둘째 장 첫째 행을 `cube_row`에 저장하세요. (처음부터 직접 작성)",
        "stub": "# 직접 작성\nodd = None\ncube = None\ncube_ndim = None\ncube_row = None\n",
        "solution": "odd = np.arange(1, 24, 2).reshape(3, 4)\ncube = odd.reshape(2, 2, 3)\ncube_ndim = cube.ndim\ncube_row = cube[1, 0]\n",
        "check": 'check("odd", odd.tolist(), [[1, 3, 5, 7], [9, 11, 13, 15], [17, 19, 21, 23]])\ncheck("cube 모양", cube.shape, (2, 2, 3))\ncheck("cube_ndim", cube_ndim, 3)\ncheck("cube_row", cube_row.tolist(), [13, 15, 17])\n',
        "explain": "홀수는 `np.arange(1, 24, 2)`(끝값 24는 미포함, 마지막이 23)로 12개를 만듭니다. 원소 12개는 3×4로도, 2×2×3으로도 바꿀 수 있습니다. 행 우선 순서로 채우므로 둘째 장은 7번째 원소부터 시작하고, 그 첫째 행은 13, 15, 17입니다.",
        "hints": [
            "홀수는 1에서 시작해 간격 2인 `arange`입니다. 끝값은 23보다 크고 25 이하로 두세요. 3차원으로 바꿀 때는 `reshape(2, 2, 3)`입니다.",
            "`odd = np.arange(1, 24, 2).reshape(3, 4)`, `cube = odd.reshape(2, 2, 3)`, `cube_ndim = cube.ndim`, `cube_row = cube[1, 0]`",
        ],
    },
]
