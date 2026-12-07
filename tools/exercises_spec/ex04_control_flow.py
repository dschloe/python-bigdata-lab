SLUG = "04_control_flow"
TITLE = "4회차. 조건문과 반복문"
INTRO = """\
**목표:** `if`/`elif`/`else`, `for`, `while`, `range`로 흐름을 제어합니다.
**진행 방식 (DataCamp 스타일):**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. 코드 셀의 `____` 빈칸을 채워 완성합니다. (상 난이도는 처음부터 직접 작성)
3. 바로 아래 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 계속 틀리면 힌트가 더 구체적이 됩니다.

**예상 시간:** 40분"""

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 조건문 `if` / `elif` / `else`
위에서부터 차례로 조건을 검사해 **처음으로 참인 갈래 하나만** 실행합니다. 들여쓰기(공백 4칸)가 블록을 결정합니다.

```python
temp = 27
if temp >= 30:
    label = "더움"
elif temp >= 20:
    label = "따뜻함"
else:
    label = "쌀쌀함"      # label == "따뜻함"
```""",
        "title": "점수로 등급 매기기",
        "level": "하",
        "prompt": "- `score = 83`입니다.\n- 90점 이상이면 `\"A\"`, 80점 이상이면 `\"B\"`, 그 외에는 `\"C\"`를 `grade`에 저장하세요. (빈칸 2개: 기준 점수)",
        "stub": 'score = 83\nif score >= ____:\n    grade = "A"\nelif score >= ____:\n    grade = "B"\nelse:\n    grade = "C"\n',
        "solution": 'score = 83\nif score >= 90:\n    grade = "A"\nelif score >= 80:\n    grade = "B"\nelse:\n    grade = "C"\n',
        "check": 'check("grade", grade, "B")\n',
        "explain": "83점은 첫 조건(90 이상)이 거짓이고 둘째 조건(80 이상)이 참이라 `\"B\"`가 됩니다. `elif` 순서가 바뀌면 결과가 달라집니다.",
        "hints": [
            "A의 기준은 90점, B의 기준은 80점입니다. 큰 기준부터 위에 적어야 해요.",
            "빈칸은 차례로 `90`, `80`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 한 줄 조건식과 나머지 연산
`값1 if 조건 else 값2`는 조건에 따라 값을 고르는 한 줄 표현입니다. 짝수·홀수 판별에는 `% 2`(2로 나눈 나머지)를 씁니다.

```python
n = 8
kind = "짝수" if n % 2 == 0 else "홀수"   # '짝수'
```""",
        "title": "짝수·홀수 판별",
        "level": "하",
        "prompt": '- `n = 17`입니다.\n- 짝수면 `"짝수"`, 홀수면 `"홀수"`를 `kind`에 저장하세요. (빈칸 1개: 나누는 수)',
        "stub": 'n = 17\nkind = "짝수" if n % ____ == 0 else "홀수"\n',
        "solution": 'n = 17\nkind = "짝수" if n % 2 == 0 else "홀수"\n',
        "check": 'check("kind", kind, "홀수")\n',
        "explain": "17을 2로 나눈 나머지는 1이라 `== 0`이 거짓이고, 그래서 `\"홀수\"`가 선택됩니다.",
        "hints": [
            "짝수는 어떤 수로 나누었을 때 나머지가 0인 수일까요?",
            "빈칸에는 `2`를 쓰세요.",
        ],
    },
    {
        "concept": """\
---
## 🔹 `for`와 `range`
`for 변수 in 반복대상:`은 대상의 원소를 하나씩 꺼내 블록을 실행합니다. `range(a, b)`는 **a부터 b 직전**까지의 정수입니다.

```python
total = 0
for i in range(1, 4):   # 1, 2, 3
    total += i          # total == 6
```""",
        "title": "1부터 10까지의 합",
        "level": "하",
        "prompt": "- `for`와 `range`로 1부터 10까지 더해 `total`에 저장하세요. (빈칸 1개: `range`의 끝 값)",
        "stub": "total = 0\nfor i in range(1, ____):\n    total += i\n",
        "solution": "total = 0\nfor i in range(1, 11):\n    total += i\n",
        "check": 'check("total", total, 55)\n',
        "explain": "`range(1, 11)`은 1~10입니다. 끝 값은 포함되지 않으므로 11을 써야 10까지 더해집니다.",
        "hints": [
            "`range(시작, 끝)`에서 끝 값은 **포함되지 않습니다.** 10까지 포함하려면 끝 값은?",
            "빈칸에는 `11`을 쓰세요.",
        ],
    },
    {
        "concept": """\
---
## 🔹 반복문 안의 조건문
`for` 안에 `if`를 넣어 조건에 맞는 원소만 골라냅니다. 나머지가 0인지로 배수를 판별합니다.

```python
evens = []
for n in [1, 2, 3, 4]:
    if n % 2 == 0:
        evens.append(n)    # [2, 4]
```""",
        "title": "3의 배수만 골라내기",
        "level": "중",
        "prompt": "- `nums = [4, 9, 12, 5, 18, 7]`입니다.\n- 3의 배수만 순서대로 모아 리스트 `multiples`에 저장하세요. (빈칸 2개)",
        "stub": "nums = [4, 9, 12, 5, 18, 7]\nmultiples = []\nfor n in nums:\n    if n % ____ == 0:\n        multiples.append(____)\n",
        "solution": "nums = [4, 9, 12, 5, 18, 7]\nmultiples = []\nfor n in nums:\n    if n % 3 == 0:\n        multiples.append(n)\n",
        "check": 'check("multiples", multiples, [9, 12, 18])\n',
        "explain": "3으로 나눈 나머지가 0이면 3의 배수입니다. 조건을 통과한 원소 `n`을 리스트에 넣었습니다.",
        "hints": [
            "첫 빈칸은 '무엇으로 나눈 나머지가 0인가'이고, 둘째 빈칸은 리스트에 넣을 값, 즉 지금 꺼낸 원소입니다.",
            "빈칸은 차례로 `3`, `n`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 `while`
조건이 **참인 동안** 계속 반복합니다. 조건을 거짓으로 만드는 변화가 없으면 끝나지 않으니 주의하세요.

```python
x = 1
while x < 10:
    x *= 3     # 1 → 3 → 9 → 27 (27에서 멈춤)
```""",
        "title": "100을 넘을 때까지 두 배",
        "level": "중",
        "prompt": "- `x = 3`에서 시작해, `x`가 100 **이하**인 동안 `x`를 2배로 만들고 횟수를 `count`에 세세요.\n- 반복이 끝났을 때의 `x`와 `count`를 구합니다. (빈칸 3개)",
        "stub": "x = 3\ncount = 0\nwhile x <= ____:\n    x *= ____\n    count += ____\n",
        "solution": "x = 3\ncount = 0\nwhile x <= 100:\n    x *= 2\n    count += 1\n",
        "check": 'check("x", x, 192)\ncheck("count", count, 6)\n',
        "explain": "3 → 6 → 12 → 24 → 48 → 96 → 192, 6번 두 배로 만들면 100을 넘어서 멈춥니다.",
        "hints": [
            "조건은 문제에 적힌 100, 곱하는 수는 '2배'의 2, 횟수는 한 번에 몇 씩 늘까요?",
            "빈칸은 차례로 `100`, `2`, `1`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 구구단 만들기
반복 변수를 식에 그대로 써서 규칙적인 값을 만듭니다.

```python
row = []
for i in range(1, 4):
    row.append(5 * i)     # [5, 10, 15]
```""",
        "title": "3단 만들기",
        "level": "중",
        "prompt": "- 3단(3×1 ~ 3×9)의 결과를 순서대로 리스트 `table`에 담으세요.\n- 빈칸 2개: `range`의 끝 값, 곱할 반복 변수",
        "stub": "table = []\nfor i in range(1, ____):\n    table.append(3 * ____)\n",
        "solution": "table = []\nfor i in range(1, 10):\n    table.append(3 * i)\n",
        "check": 'check("table", table, [3, 6, 9, 12, 15, 18, 21, 24, 27])\n',
        "explain": "`range(1, 10)`은 1~9입니다. 반복 변수 `i`를 곱해 3×1부터 3×9까지 만들었습니다.",
        "hints": [
            "9단까지가 아니라 3단의 1~9번째 값입니다. 끝 값은 포함되지 않아요. 곱하는 쪽은 매번 바뀌는 변수입니다.",
            "빈칸은 차례로 `10`, `i`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 반복 + 조건 + 문자열 조합
여러 개의 `if`/`elif`를 이어 **복수 조건**을 처리할 수 있습니다. 더 좁은(까다로운) 조건을 위에 둬야 합니다. 숫자를 문자열로 바꿀 때는 `str()`을 씁니다.

```python
str(7)    # '7'
```""",
        "title": "FizzBuzz",
        "level": "상",
        "prompt": "- 1부터 15까지 차례로 보면서 결과를 문자열 리스트 `fizzbuzz`에 담으세요. (처음부터 직접 작성)\n- 3의 배수이면서 5의 배수: `\"FizzBuzz\"`\n- 3의 배수: `\"Fizz\"`, 5의 배수: `\"Buzz\"`\n- 그 외: 숫자를 문자열로 (예: `\"7\"`)",
        "stub": "fizzbuzz = None  # 여기에 작성\n",
        "solution": 'fizzbuzz = []\nfor i in range(1, 16):\n    if i % 15 == 0:\n        fizzbuzz.append("FizzBuzz")\n    elif i % 3 == 0:\n        fizzbuzz.append("Fizz")\n    elif i % 5 == 0:\n        fizzbuzz.append("Buzz")\n    else:\n        fizzbuzz.append(str(i))\n',
        "check": 'check("fizzbuzz", fizzbuzz, ["1", "2", "Fizz", "4", "Buzz", "Fizz", "7", "8", "Fizz", "Buzz", "11", "Fizz", "13", "14", "FizzBuzz"])\n',
        "explain": "15의 배수 검사를 가장 먼저 해야 합니다. 3의 배수 검사가 앞서면 15가 `\"Fizz\"`로 처리됩니다.",
        "hints": [
            "`for i in range(1, 16)`으로 돌면서 `if / elif / else`로 네 갈래를 나누세요. 가장 까다로운 조건(3과 5의 배수)을 맨 위에 두어야 합니다.",
            "`i % 15 == 0` → FizzBuzz, `i % 3 == 0` → Fizz, `i % 5 == 0` → Buzz, 아니면 `str(i)`를 `append`하세요.",
        ],
    },
]
