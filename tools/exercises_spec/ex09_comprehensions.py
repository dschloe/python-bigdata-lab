SLUG = "09_comprehensions"
TITLE = "9회차. 컴프리헨션"
INTRO = """\
**목표:** 리스트·딕셔너리·집합 컴프리헨션으로 반복문 몇 줄을 한 줄로 줄이고, 조건 필터·중첩·`enumerate`·`zip`과 함께 쓰는 법을 익힙니다.
**진행 방식 (DataCamp 스타일):**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. 코드 셀의 `____` 빈칸을 채워 완성합니다. (상 난이도는 처음부터 직접 작성)
3. 바로 아래 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 계속 틀리면 힌트가 더 구체적이 됩니다.

**예상 시간:** 40분"""

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 리스트 컴프리헨션
`[식 for 변수 in 반복가능]`은 "반복하면서 식의 결과를 모아 새 리스트를 만든다"는 뜻입니다. 빈 리스트를 만들고 `append`하던 세 줄이 한 줄이 됩니다.

```python
prices = [1000, 2500, 4000]
with_tax = [p * 1.1 for p in prices]    # [1100.0, 2750.0, 4400.0]
```""",
        "title": "모든 점수에 5점 더하기",
        "level": "하",
        "prompt": "- `scores`의 모든 점수에 5점을 더한 새 리스트를 `bonus`에 저장하세요. (빈칸 2개)\n- 원래 `scores`는 바꾸지 않습니다.",
        "stub": "scores = [70, 85, 90, 64, 58]\nbonus = [____ + 5 for s in ____]\n",
        "solution": "scores = [70, 85, 90, 64, 58]\nbonus = [s + 5 for s in scores]\n",
        "check": 'check("bonus", bonus, [75, 90, 95, 69, 63])\ncheck("scores 그대로", scores, [70, 85, 90, 64, 58])\n',
        "explain": "`for s in scores`가 점수를 하나씩 `s`에 담고, 앞의 식 `s + 5`가 그때마다 계산되어 새 리스트에 쌓입니다. 원래 리스트는 건드리지 않습니다.",
        "hints": [
            "앞 빈칸에는 반복 변수 이름이, 뒤 빈칸에는 꺼내 올 리스트 이름이 들어갑니다.",
            "빈칸은 차례로 `s`, `scores`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 조건으로 거르기
`[식 for 변수 in 반복가능 if 조건]`처럼 끝에 `if`를 붙이면 조건이 참인 원소만 남습니다. 이때 `if`는 **거르는 역할**만 하고 `else`를 붙이지 않습니다.

```python
nums = [3, 8, 11, 20]
evens = [n for n in nums if n % 2 == 0]    # [8, 20]
```""",
        "title": "70점 이상만 남기기",
        "level": "하",
        "prompt": "- 1번의 `scores` 중 70점 이상인 점수만 모아 `passed`에 저장하세요. (빈칸 1개: 조건식)",
        "stub": "scores = [70, 85, 90, 64, 58]\npassed = [s for s in scores if ____]\n",
        "solution": "scores = [70, 85, 90, 64, 58]\npassed = [s for s in scores if s >= 70]\n",
        "check": 'check("passed", passed, [70, 85, 90])\n',
        "explain": "`if s >= 70`이 참인 70, 85, 90만 남습니다. 70점은 '이상'에 들어가므로 남고, `s > 70`으로 쓰면 빠집니다. 순서는 원래 리스트 순서를 그대로 따릅니다.",
        "hints": [
            "'70 이상'은 70도 포함합니다. 비교 연산자를 무엇으로 써야 할까요?",
            "빈칸에는 `s >= 70`을 쓰세요.",
        ],
    },
    {
        "concept": """\
---
## 🔹 값을 바꾸는 조건식 (`A if 조건 else B`)
원소를 **거르지 않고 모두 남기되**, 조건에 따라 다른 값으로 바꾸고 싶을 때는 조건식을 `for` **앞**에 씁니다. 위치가 다르면 뜻이 다릅니다.

```python
temps = [18, 25, 31]
feel = ["더움" if t >= 30 else "보통" for t in temps]    # ['보통', '보통', '더움']
```

| 위치 | 뜻 | `else` |
|---|---|---|
| `for` 뒤의 `if` | 거르기 (개수가 줄어듦) | 못 씀 |
| `for` 앞의 `A if … else B` | 바꾸기 (개수 그대로) | 꼭 써야 함 |""",
        "title": "합격·재시험 표시",
        "level": "중",
        "prompt": '- `scores`의 각 점수를 70점 이상이면 `"합격"`, 아니면 `"재시험"`으로 바꾼 리스트를 `labels`에 저장하세요. (빈칸 2개: 조건, 조건이 거짓일 때의 값)',
        "stub": 'scores = [70, 85, 90, 64, 58]\nlabels = ["합격" if ____ else ____ for s in scores]\n',
        "solution": 'scores = [70, 85, 90, 64, 58]\nlabels = ["합격" if s >= 70 else "재시험" for s in scores]\n',
        "check": 'check("labels", labels, ["합격", "합격", "합격", "재시험", "재시험"])\ncheck("개수 그대로", len(labels), 5)\n',
        "explain": "`\"합격\" if s >= 70 else \"재시험\"`은 하나의 값을 고르는 식이라 `for` 앞에 옵니다. 70점도 '이상'에 들어가 `\"합격\"`입니다. 거르지 않으므로 결과의 개수는 원래와 같은 5개입니다.",
        "hints": [
            "`A if 조건 else B` 꼴입니다. 첫 빈칸은 70점 이상인지 묻는 비교식, 둘째 빈칸은 조건이 거짓일 때 쓸 문자열(따옴표 포함)입니다.",
            "빈칸은 차례로 `s >= 70`, `\"재시험\"`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 딕셔너리 컴프리헨션과 `zip`
`{키식: 값식 for …}`는 딕셔너리를 만듭니다. 두 리스트를 나란히 묶을 때는 `zip`을 쓰면 `(a, b)` 쌍이 차례로 나옵니다.

```python
fruits = ["사과", "배"]
stock = [12, 7]
{f: n for f, n in zip(fruits, stock)}    # {'사과': 12, '배': 7}
```""",
        "title": "이름과 점수로 성적표 만들기",
        "level": "중",
        "prompt": "- `names`와 `points`를 짝지어 `{이름: 점수}` 딕셔너리 `report`를 만드세요. (빈칸 2개)",
        "stub": 'names = ["하린", "도윤", "서아"]\npoints = [88, 73, 95]\nreport = {____: p for name, p in ____(names, points)}\n',
        "solution": 'names = ["하린", "도윤", "서아"]\npoints = [88, 73, 95]\nreport = {name: p for name, p in zip(names, points)}\n',
        "check": 'check("report", report, {"하린": 88, "도윤": 73, "서아": 95})\n',
        "explain": "`zip(names, points)`가 `(\"하린\", 88)`, `(\"도윤\", 73)`, … 쌍을 내놓고, `name, p`로 풀어 `name: p`로 담습니다. 같은 일을 `dict(zip(names, points))`로도 할 수 있습니다.",
        "hints": [
            "콜론 왼쪽은 딕셔너리의 키가 될 변수, 뒤 빈칸은 두 리스트를 나란히 묶는 내장 함수입니다.",
            "빈칸은 차례로 `name`, `zip`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 집합 컴프리헨션
중괄호에 `키: 값` 없이 식만 쓰면 **집합**이 됩니다. 집합은 중복을 없애므로 "어떤 종류가 있는지"를 볼 때 편합니다. 집합에는 순서가 없어 출력 순서가 그때그때 다를 수 있습니다. 순서가 필요하면 `sorted`로 정렬된 리스트를 만드세요.

```python
words = ["dog", "deer", "cat"]
{len(w) for w in words}    # {3, 4}
```""",
        "title": "문장에 쓰인 첫 글자 종류",
        "level": "중",
        "prompt": "- `sentence`를 단어로 나눈 뒤, 각 단어의 **첫 글자**만 모은 집합을 `initials`에 저장하세요. (빈칸 2개)\n- `ordered`는 그 집합을 정렬한 리스트입니다. (이미 작성됨)",
        "stub": 'sentence = "slow rivers carve deep canyons over long seasons"\ninitials = {w[____] for w in sentence.____()}\nordered = sorted(initials)\n',
        "solution": 'sentence = "slow rivers carve deep canyons over long seasons"\ninitials = {w[0] for w in sentence.split()}\nordered = sorted(initials)\n',
        "check": 'check("initials", initials, {"s", "r", "c", "d", "o", "l"})\ncheck("ordered", ordered, ["c", "d", "l", "o", "r", "s"])\n',
        "explain": "`split()`으로 나눈 8개 단어의 첫 글자는 s, r, c, d, c, o, l, s입니다. 집합이라 겹치는 s와 c는 한 번만 남아 6종류가 됩니다.",
        "hints": [
            "문자열의 첫 글자는 몇 번 인덱스일까요? 공백으로 단어를 나누는 문자열 메서드도 떠올려 보세요.",
            "빈칸은 차례로 `0`, `split`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 중첩 컴프리헨션
`for`를 두 번 쓰면 **바깥 반복이 먼저, 안쪽 반복이 나중**입니다. 읽는 순서는 일반 `for`문을 위에서 아래로 쓴 순서와 같습니다.

```python
pairs = [(a, b) for a in "AB" for b in [1, 2]]
# [('A', 1), ('A', 2), ('B', 1), ('B', 2)]
```

컴프리헨션 **안에** 컴프리헨션을 넣으면 리스트의 리스트가 만들어집니다.

```python
[[0 for _ in range(3)] for _ in range(2)]    # [[0, 0, 0], [0, 0, 0]]
```""",
        "title": "표 펼치기와 행·열 뒤집기",
        "level": "상",
        "prompt": "- 2차원 리스트 `grid`의 모든 수를 한 줄로 펼친 리스트를 `flat`에 저장하세요. (빈칸 1개)\n- `grid`의 행과 열을 바꾼 `transposed`를 만드세요. `transposed[i]`는 각 행의 `i`번째 원소를 모은 리스트입니다. (빈칸 1개)",
        "stub": "grid = [[1, 2, 3],\n        [4, 5, 6]]\nflat = [x for row in grid for x in ____]\ntransposed = [[row[i] for row in grid] for i in range(____)]\n",
        "solution": "grid = [[1, 2, 3],\n        [4, 5, 6]]\nflat = [x for row in grid for x in row]\ntransposed = [[row[i] for row in grid] for i in range(3)]\n",
        "check": 'check("flat", flat, [1, 2, 3, 4, 5, 6])\ncheck("transposed", transposed, [[1, 4], [2, 5], [3, 6]])\n',
        "explain": "`flat`은 `for row in grid:` 안에 `for x in row:`가 있는 이중 반복과 같습니다. `transposed`는 바깥에서 열 번호 `i`를 0, 1, 2로 돌리고, 안에서 각 행의 `i`번째를 모읍니다. 열이 3개라 `range(3)`이며, `range(len(grid[0]))`로 쓰면 표 크기가 바뀌어도 그대로 쓸 수 있습니다.",
        "hints": [
            "`flat`의 안쪽 반복은 '바깥에서 꺼낸 한 행'을 돌아야 합니다. `transposed`의 바깥 반복은 열의 개수만큼 돕니다.",
            "빈칸은 차례로 `row`, `3`입니다. (`len(grid[0])`도 정답)",
        ],
    },
    {
        "concept": """\
---
## 🔹 `enumerate`와 함께 쓰기
`enumerate(리스트, start=1)`은 `(번호, 원소)` 쌍을 내놓습니다. 컴프리헨션에서 번호로 거르거나 번호를 문자열에 넣을 수 있습니다.

```python
steps = ["씻기", "썰기", "볶기"]
[f"{i}. {s}" for i, s in enumerate(steps, start=1)]
# ['1. 씻기', '2. 썰기', '3. 볶기']
```""",
        "title": "결승선 시상대 만들기",
        "level": "상",
        "prompt": '- `finish`는 결승선에 들어온 순서대로 적은 이름입니다.\n- 1~3등만 `"1등 이름"` 꼴의 문자열로 담은 리스트 `podium`을 만드세요. (처음부터 직접 작성)\n- 모든 선수의 `{이름: 등수}` 딕셔너리 `rank_of`도 만드세요.',
        "stub": 'finish = ["새벽", "노을", "바람", "이슬", "구름"]\n\npodium = None   # 여기에 작성\nrank_of = None  # 여기에 작성\n',
        "solution": 'finish = ["새벽", "노을", "바람", "이슬", "구름"]\n\npodium = [f"{i}등 {name}" for i, name in enumerate(finish, start=1) if i <= 3]\nrank_of = {name: i for i, name in enumerate(finish, start=1)}\n',
        "check": 'check("podium", podium, ["1등 새벽", "2등 노을", "3등 바람"])\ncheck("rank_of", rank_of, {"새벽": 1, "노을": 2, "바람": 3, "이슬": 4, "구름": 5})\n',
        "explain": "`enumerate(finish, start=1)`이 등수를 1부터 붙여 줍니다. `podium`은 `if i <= 3`으로 거르고 f-string으로 문자열을 만들고, `rank_of`는 같은 쌍을 `이름: 등수` 순서로 뒤집어 딕셔너리에 담습니다. 등수가 0부터 시작하지 않도록 `start=1`을 잊지 마세요.",
        "hints": [
            "`for i, name in enumerate(finish, start=1)`로 등수와 이름을 함께 꺼내세요. 시상대는 `if i <= 3`으로 거릅니다.",
            '`podium = [f"{i}등 {name}" for i, name in enumerate(finish, start=1) if i <= 3]`, `rank_of = {name: i for i, name in enumerate(finish, start=1)}`',
        ],
    },
]
