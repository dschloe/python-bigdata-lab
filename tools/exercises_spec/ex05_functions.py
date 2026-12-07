SLUG = "05_functions"
TITLE = "5회차. 함수와 람다"
INTRO = """\
**목표:** `def`로 함수를 만들고, 기본값 인자·여러 값 반환·람다·재귀를 익힙니다.
**진행 방식 (DataCamp 스타일):**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. 코드 셀의 `____` 빈칸을 채워 완성합니다. (상 난이도는 처음부터 직접 작성)
3. 바로 아래 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 계속 틀리면 힌트가 더 구체적이 됩니다.

**예상 시간:** 40분"""

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 함수 정의와 `return`
`def 함수이름(매개변수):` 아래 들여쓴 블록이 함수 몸체입니다. `return`으로 결과를 돌려줍니다.

```python
def triple(x):
    return x * 3

triple(4)    # 12
```""",
        "title": "두 수를 더하는 함수",
        "level": "하",
        "prompt": "- 매개변수 `a`, `b`를 더해 돌려주는 함수 `add`를 완성하세요. (빈칸 2개)",
        "stub": "def add(a, b):\n    return ____ + ____\n",
        "solution": "def add(a, b):\n    return a + b\n",
        "check": 'check("add(2, 3)", add(2, 3), 5)\ncheck("add(-1, 1)", add(-1, 1), 0)\n',
        "explain": "함수 안에서 매개변수는 일반 변수처럼 씁니다. `return`한 값이 호출한 곳의 결과가 됩니다.",
        "hints": [
            "빈칸에는 함수가 받는 매개변수의 이름이 들어갑니다.",
            "빈칸은 차례로 `a`, `b`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 기본값 인자
매개변수에 `=값`을 붙이면, 호출할 때 생략했을 때 그 값을 씁니다.

```python
def power(x, n=2):
    return x ** n

power(5)       # 25
power(2, 3)    # 8
```""",
        "title": "인사말 함수 (기본값 인자)",
        "level": "하",
        "prompt": '- `greet(name, greeting)`을 완성하세요. 결과는 `"인사말, 이름님!"` 형태입니다.\n- `greeting`을 생략하면 `"안녕하세요"`를 쓰게 하세요. (빈칸 2개)',
        "stub": 'def greet(name, greeting=____):\n    return f"{____}, {name}님!"\n',
        "solution": 'def greet(name, greeting="안녕하세요"):\n    return f"{greeting}, {name}님!"\n',
        "check": 'check("기본 인사", greet("민수"), "안녕하세요, 민수님!")\ncheck("인사말 지정", greet("지은", "반갑습니다"), "반갑습니다, 지은님!")\n',
        "explain": "`greeting=\"안녕하세요\"`가 기본값이라 인자를 생략하면 그 값이 쓰이고, 직접 넘기면 넘긴 값이 쓰입니다.",
        "hints": [
            "첫 빈칸은 기본으로 쓸 문자열(따옴표 포함), 둘째 빈칸은 f-string 안에 들어갈 변수 이름입니다.",
            "빈칸은 차례로 `\"안녕하세요\"`, `greeting`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 여러 값 반환
`return a, b`처럼 쉼표로 이으면 튜플로 묶여 돌아오고, 호출한 쪽에서 풀어 담을 수 있습니다. `min()`/`max()`는 최솟값/최댓값입니다.

```python
def lo_hi(nums):
    return min(nums), max(nums)

lo, hi = lo_hi([3, 8, 1])    # 1, 8
```""",
        "title": "최솟값과 최댓값 함께 돌려주기",
        "level": "하",
        "prompt": "- 숫자 리스트를 받아 (최솟값, 최댓값)을 돌려주는 `min_max`를 완성하세요. (빈칸 2개)\n- 아래 `lo, hi = ...`는 이미 작성되어 있습니다.",
        "stub": "def min_max(nums):\n    return ____(nums), ____(nums)\n\nlo, hi = min_max([4, 9, 1, 7])\n",
        "solution": "def min_max(nums):\n    return min(nums), max(nums)\n\nlo, hi = min_max([4, 9, 1, 7])\n",
        "check": 'check("lo, hi", (lo, hi), (1, 9))\n',
        "explain": "`return`에 값을 쉼표로 이으면 튜플이 되고, `lo, hi = ...`로 한꺼번에 풀어 담을 수 있습니다.",
        "hints": [
            "첫 번째는 가장 작은 값을, 두 번째는 가장 큰 값을 구하는 내장 함수입니다.",
            "빈칸은 차례로 `min`, `max`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 람다(lambda)
이름 없는 한 줄 함수입니다. `lambda 매개변수: 식`이 곧 `return 식`과 같습니다.

```python
inc = lambda x: x + 1
inc(4)       # 5
```""",
        "title": "람다로 제곱과 두 배",
        "level": "중",
        "prompt": "- 제곱을 돌려주는 `square`를 완성하세요. (빈칸 1개)\n- 두 배를 돌려주는 `double`을 완성하세요. (빈칸 1개)",
        "stub": "square = lambda x: ____ ** 2\ndouble = lambda x: x * ____\n",
        "solution": "square = lambda x: x ** 2\ndouble = lambda x: x * 2\n",
        "check": 'check("square(7)", square(7), 49)\ncheck("double(8)", double(8), 16)\n',
        "explain": "`lambda x: x ** 2`는 `def square(x): return x ** 2`와 같습니다.",
        "hints": [
            "`square`의 빈칸에는 매개변수 이름을, `double`의 빈칸에는 곱할 수를 넣습니다.",
            "빈칸은 차례로 `x`, `2`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 `sorted`의 `key`와 `map`
`sorted(리스트, key=함수)`는 각 원소에 함수를 적용한 값을 기준으로 정렬합니다. `map(함수, 리스트)`는 모든 원소에 함수를 적용합니다. 함수 이름만 쓰고 **괄호는 붙이지 않습니다.**

```python
sorted(["bb", "a", "ccc"], key=len)      # ['a', 'bb', 'ccc']
list(map(str.upper, ["a", "b"]))         # ['A', 'B']
```""",
        "title": "길이순 정렬과 대문자 변환",
        "level": "중",
        "prompt": "- `words`를 글자 수가 적은 순서로 정렬해 `by_len`에 저장하세요. (빈칸 1개)\n- 모든 단어를 대문자로 바꾼 리스트를 `upper`에 저장하세요. (빈칸 1개)",
        "stub": 'words = ["banana", "fig", "apple", "kiwi"]\nby_len = sorted(words, key=____)\nupper = list(map(____, words))\n',
        "solution": 'words = ["banana", "fig", "apple", "kiwi"]\nby_len = sorted(words, key=len)\nupper = list(map(str.upper, words))\n',
        "check": 'check("by_len", by_len, ["fig", "kiwi", "apple", "banana"])\ncheck("upper", upper, ["BANANA", "FIG", "APPLE", "KIWI"])\n',
        "explain": "`key=len`은 각 단어의 길이로 정렬하게 합니다. `str.upper`는 문자열을 대문자로 바꾸는 함수입니다.",
        "hints": [
            "첫 빈칸에는 '길이를 구하는 내장 함수', 둘째 빈칸에는 '문자열을 대문자로 바꾸는 메서드'를 괄호 없이 쓰세요.",
            "빈칸은 차례로 `len`, `str.upper`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 재귀 함수
함수가 **자기 자신을 호출**하는 방식입니다. 반드시 멈추는 조건(기저 조건)이 있어야 합니다.

```python
def countdown_sum(n):
    if n == 0:
        return 0
    return n + countdown_sum(n - 1)

countdown_sum(3)    # 3 + 2 + 1 + 0 = 6
```""",
        "title": "팩토리얼",
        "level": "중",
        "prompt": "- `factorial(n)`은 `n × (n-1) × … × 1`을 돌려줍니다. 0! 과 1!은 1입니다.\n- 재귀 호출 부분의 인자를 완성하세요. (빈칸 1개)",
        "stub": "def factorial(n):\n    if n <= 1:\n        return 1\n    return n * factorial(____)\n",
        "solution": "def factorial(n):\n    if n <= 1:\n        return 1\n    return n * factorial(n - 1)\n",
        "check": 'check("factorial(5)", factorial(5), 120)\ncheck("factorial(6)", factorial(6), 720)\n',
        "explain": "`factorial(5) = 5 × factorial(4)`처럼 문제를 하나 작게 만들며 내려가다 `n <= 1`에서 멈춥니다.",
        "hints": [
            "5!은 5 × (한 단계 작은 수의 팩토리얼)입니다. 인자는 어떻게 줄어들까요?",
            "빈칸에는 `n - 1`을 쓰세요.",
        ],
    },
    {
        "concept": """\
---
## 🔹 함수 + 반복 + 조건 조합
함수 안에서 `for`와 `if`를 쓰면 판별 로직을 재사용할 수 있습니다. 약수 검사는 나머지 연산 `%`로 합니다.

```python
def has_divisor(n):
    for d in range(2, n):
        if n % d == 0:
            return True
    return False
```""",
        "title": "소수 판별 함수",
        "level": "상",
        "prompt": "- 정수 `n`이 소수면 `True`, 아니면 `False`를 돌려주는 `is_prime(n)`을 작성하세요. (처음부터 직접 작성)\n- 1은 소수가 아닙니다.\n- 함수를 완성한 뒤 아래 `primes` 줄을 실행하면 1~20 사이 소수 목록이 만들어집니다. (수정 금지)",
        "stub": "is_prime = None  # 여기에 작성\n\n# 아래는 수정하지 마세요\nprimes = [n for n in range(1, 21) if is_prime(n)]\n",
        "solution": "def is_prime(n):\n    if n < 2:\n        return False\n    for d in range(2, n):\n        if n % d == 0:\n            return False\n    return True\n\nprimes = [n for n in range(1, 21) if is_prime(n)]\n",
        "check": 'check("primes", primes, [2, 3, 5, 7, 11, 13, 17, 19])\n',
        "explain": "2 미만은 바로 `False`, 2부터 `n-1`까지 하나라도 나누어떨어지면 `False`, 끝까지 없으면 `True`입니다.",
        "hints": [
            "`n < 2`이면 먼저 `False`. 그다음 `for d in range(2, n)`으로 `n % d == 0`인 약수가 있는지 확인하세요.",
            "약수를 찾으면 바로 `return False`, 반복이 끝까지 지나가면 마지막 줄에서 `return True`를 하세요.",
        ],
    },
]
