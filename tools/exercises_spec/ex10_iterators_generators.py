SLUG = "10_iterators_generators"
TITLE = "10회차. 이터레이터와 제너레이터"
INTRO = """\
**목표:** `iter`/`next`로 반복이 실제로 어떻게 돌아가는지 보고, `yield`로 값을 하나씩 만들어 내는 제너레이터와 `itertools`를 써서 "필요할 때만 계산하는" 코드를 짭니다.
**진행 방식 (DataCamp 스타일):**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. 코드 셀의 `____` 빈칸을 채워 완성합니다. (상 난이도는 처음부터 직접 작성)
3. 바로 아래 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 계속 틀리면 힌트가 더 구체적이 됩니다.

**예상 시간:** 45분"""

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 `iter`와 `next`
`for`문은 속으로 두 가지 일을 합니다. ① `iter(리스트)`로 **이터레이터**(다음 값을 하나씩 꺼내 주는 객체)를 얻고, ② `next(이터레이터)`를 값이 떨어질 때까지 부릅니다. 한 번 꺼낸 값은 다시 나오지 않습니다.

```python
it = iter([7, 8, 9])
next(it)    # 7
next(it)    # 8
list(it)    # [9]  ← 남은 것만
```""",
        "title": "계절 하나씩 꺼내기",
        "level": "하",
        "prompt": "- `seasons`로 이터레이터 `it`을 만드세요. (빈칸 1개)\n- 첫 값을 꺼내 `first`에 저장하세요. (빈칸 1개)\n- `second`, `rest`는 이미 작성되어 있습니다.",
        "stub": 'seasons = ["봄", "여름", "가을", "겨울"]\nit = ____(seasons)\nfirst = ____(it)\nsecond = next(it)\nrest = list(it)\n',
        "solution": 'seasons = ["봄", "여름", "가을", "겨울"]\nit = iter(seasons)\nfirst = next(it)\nsecond = next(it)\nrest = list(it)\n',
        "check": 'check("first", first, "봄")\ncheck("second", second, "여름")\ncheck("rest", rest, ["가을", "겨울"])\n',
        "explain": "이터레이터는 '어디까지 꺼냈는지'를 기억합니다. `next`를 두 번 부른 뒤라 `list(it)`에는 남은 가을·겨울만 들어갑니다.",
        "hints": [
            "첫 빈칸은 이터레이터를 만드는 내장 함수, 둘째 빈칸은 다음 값을 하나 꺼내는 내장 함수입니다.",
            "빈칸은 차례로 `iter`, `next`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 값이 떨어지면: `StopIteration`과 기본값
꺼낼 값이 없는데 `next`를 부르면 `StopIteration` 오류가 납니다. `for`문은 이 신호를 받고 조용히 끝나는 것이지요. 직접 `next`를 쓸 때는 두 번째 인자로 **기본값**을 주면 오류 대신 그 값을 돌려받습니다.

```python
it = iter([])
next(it, "없음")    # '없음'
```""",
        "title": "대기열이 비었을 때",
        "level": "하",
        "prompt": '- 대기 번호 이터레이터 `queue`에서 세 번 꺼냅니다. 세 번째에는 값이 없으므로 오류 대신 `"대기 없음"`이 나오도록 기본값을 주세요. (빈칸 1개)',
        "stub": 'queue = iter([101, 102])\na = next(queue)\nb = next(queue)\nc = next(queue, ____)\n',
        "solution": 'queue = iter([101, 102])\na = next(queue)\nb = next(queue)\nc = next(queue, "대기 없음")\n',
        "check": 'check("a, b", (a, b), (101, 102))\ncheck("c", c, "대기 없음")\n',
        "explain": "번호가 두 개뿐이라 세 번째 `next`는 꺼낼 것이 없습니다. 기본값을 주었기 때문에 `StopIteration` 대신 `\"대기 없음\"`이 돌아옵니다.",
        "hints": [
            "`next`의 두 번째 인자는 값이 없을 때 대신 돌려줄 값입니다. 문자열이면 따옴표가 필요해요.",
            '빈칸에는 `"대기 없음"`을 쓰세요.',
        ],
    },
    {
        "concept": """\
---
## 🔹 제너레이터 함수와 `yield`
함수 안에 `return` 대신 `yield`를 쓰면 **제너레이터**가 됩니다. 부르면 바로 실행되지 않고, `next`가 올 때마다 다음 `yield`까지만 실행한 뒤 멈춰서 값을 내놓습니다.

```python
def two_steps():
    yield "왼발"
    yield "오른발"

list(two_steps())    # ['왼발', '오른발']
```""",
        "title": "카운트다운 제너레이터",
        "level": "중",
        "prompt": "- `countdown(n)`은 `n`부터 1까지 하나씩 줄어드는 수를 내놓는 제너레이터입니다. `yield` 뒤에 내놓을 값을 채우세요. (빈칸 1개)\n- `countdown(5)`가 내놓는 값을 모두 리스트로 바꿔 `launch`에 저장하세요. (빈칸 1개)",
        "stub": "def countdown(n):\n    while n > 0:\n        yield ____\n        n -= 1\n\nlaunch = ____(countdown(5))\n",
        "solution": "def countdown(n):\n    while n > 0:\n        yield n\n        n -= 1\n\nlaunch = list(countdown(5))\n",
        "check": 'check("launch", launch, [5, 4, 3, 2, 1])\ncheck("빈 카운트다운", list(countdown(0)), [])\n',
        "explain": "`yield n`에서 값을 내놓고 멈췄다가, 다음 요청이 오면 `n -= 1`부터 이어서 실행합니다. `n`이 0이 되면 `while`이 끝나고 제너레이터도 끝납니다. `list()`는 끝날 때까지 `next`를 대신 불러 줍니다.",
        "hints": [
            "`yield`는 `return`처럼 값을 내놓지만 함수를 끝내지 않습니다. 지금 줄어들고 있는 변수를 내놓으면 돼요. 둘째 빈칸은 제너레이터의 값을 모두 모아 리스트로 만드는 함수예요.",
            "빈칸은 차례로 `n`, `list`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 제너레이터 식과 지연 계산
리스트 컴프리헨션의 대괄호 `[ ]`를 소괄호 `( )`로 바꾸면 **제너레이터 식**입니다. 리스트는 모든 값을 한꺼번에 만들어 메모리에 두지만, 제너레이터는 값이 **필요해질 때 하나씩** 계산합니다(지연 계산). 합계처럼 한 번 훑고 끝나는 일에는 리스트를 만들 필요가 없습니다.

```python
sum([x for x in range(1_000_000)])   # 백만 개짜리 리스트를 먼저 만든 뒤 더함
sum(x for x in range(1_000_000))     # 하나씩 만들어 바로 더함 (값 하나만큼의 메모리만 씀)
```

함수 인자가 제너레이터 식 하나뿐이면 괄호를 한 겹 생략할 수 있습니다.""",
        "title": "제곱의 합을 지연 계산으로",
        "level": "중",
        "prompt": "- 1부터 10까지 각 수의 제곱을 내놓는 **제너레이터 식**을 `squares`에 저장하세요. 괄호는 이미 소괄호로 되어 있습니다. (빈칸 1개: 제곱을 구하는 식)\n- `squares`의 합을 `total`에 저장하세요. (빈칸 1개)",
        "stub": "squares = (____ for x in range(1, 11))\ntotal = ____(squares)\nkind = type(squares).__name__\n",
        "solution": "squares = (x * x for x in range(1, 11))\ntotal = sum(squares)\nkind = type(squares).__name__\n",
        "check": 'check("total", total, 385)\ncheck("kind", kind, "generator")\n',
        "explain": "`(x * x for x in range(1, 11))`은 아직 아무것도 계산하지 않은 제너레이터입니다. `sum`이 값을 하나씩 요청할 때마다 제곱이 계산되어 1 + 4 + … + 100 = 385가 됩니다. 한 번 다 쓴 제너레이터는 비어 있으므로 `sum(squares)`를 다시 부르면 0이 나옵니다.",
        "hints": [
            "첫 빈칸은 반복 변수 `x`의 제곱을 구하는 식입니다. 둘째 빈칸은 합계를 구하는 내장 함수예요. (괄호가 소괄호라서 리스트가 아니라 제너레이터입니다)",
            "빈칸은 차례로 `x * x`(또는 `x ** 2`), `sum`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 끝없는 수열: `itertools.count`와 `islice`
`count(시작, 간격)`은 **끝이 없는** 이터레이터입니다. 끝이 없어도 괜찮은 이유는 지연 계산이라 요청한 만큼만 만들기 때문입니다. 리스트처럼 `[:5]`로 자를 수는 없고, `islice(이터레이터, 개수)`로 앞에서부터 잘라 냅니다.

```python
from itertools import count, islice
list(islice(count(10, 5), 3))    # [10, 15, 20]
```""",
        "title": "홀수 앞에서 다섯 개",
        "level": "중",
        "prompt": "- 1부터 2씩 커지는 끝없는 수열 `odds`를 만드세요. (빈칸 1개: 간격)\n- `odds`의 앞 5개를 리스트로 잘라 `first5`에 저장하세요. (빈칸 1개)",
        "stub": "from itertools import count, islice\n\nodds = count(1, ____)\nfirst5 = list(____(odds, 5))\n",
        "solution": "from itertools import count, islice\n\nodds = count(1, 2)\nfirst5 = list(islice(odds, 5))\n",
        "check": 'check("first5", first5, [1, 3, 5, 7, 9])\ncheck("그다음 값", next(odds), 11)\n',
        "explain": "`count(1, 2)`는 1, 3, 5, …를 끝없이 낼 수 있지만, `islice`가 5개만 요청했기 때문에 다섯 개만 계산됐습니다. 그래서 `next(odds)`를 부르면 이어서 11이 나옵니다. `list(count(1, 2))`처럼 끝까지 모으려 하면 멈추지 않으니 조심하세요.",
        "hints": [
            "1, 3, 5, …는 몇씩 커지나요? 둘째 빈칸은 이터레이터를 개수만큼 잘라 주는 `itertools` 함수입니다.",
            "빈칸은 차례로 `2`, `islice`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 제너레이터 파이프라인과 `chain`
`itertools.chain(a, b, …)`은 여러 반복가능 객체를 **복사하지 않고** 하나로 이어 줍니다. 여기에 제너레이터를 이어 붙이면 "읽기 → 거르기 → 가공"이 한 줄씩 흘러가는 파이프라인이 됩니다. 큰 로그 파일을 다룰 때 이런 방식이 메모리를 아낍니다.

```python
from itertools import chain
list(chain([1, 2], (3,), "ab"))    # [1, 2, 3, 'a', 'b']
```""",
        "title": "두 서버 로그에서 오류만 뽑기",
        "level": "상",
        "prompt": '- `errors(lines)`는 `"ERROR"`로 시작하는 줄에서 두 번째 단어(오류 이름)만 내놓는 제너레이터입니다. 시작 문자열을 채우세요. (빈칸 1개)\n- 두 서버의 로그 `log_a`, `log_b`를 이어 붙여 `errors`에 넘기세요. (빈칸 1개)',
        "stub": 'from itertools import chain\n\nlog_a = ["INFO 부팅", "ERROR 디스크부족", "INFO 저장완료"]\nlog_b = ["WARN 느린응답", "ERROR 연결끊김", "INFO 재접속"]\n\ndef errors(lines):\n    for line in lines:\n        if line.startswith(____):\n            yield line.split()[1]\n\nfound = list(errors(____(log_a, log_b)))\n',
        "solution": 'from itertools import chain\n\nlog_a = ["INFO 부팅", "ERROR 디스크부족", "INFO 저장완료"]\nlog_b = ["WARN 느린응답", "ERROR 연결끊김", "INFO 재접속"]\n\ndef errors(lines):\n    for line in lines:\n        if line.startswith("ERROR"):\n            yield line.split()[1]\n\nfound = list(errors(chain(log_a, log_b)))\n',
        "check": 'check("found", found, ["디스크부족", "연결끊김"])\ncheck("제너레이터인가", type(errors(log_a)).__name__, "generator")\n',
        "explain": "`chain(log_a, log_b)`는 두 리스트를 새 리스트로 합치지 않고 차례로 한 줄씩 넘겨 줍니다. `errors`는 그 줄 중 `\"ERROR\"`로 시작하는 것만 골라 오류 이름을 `yield`합니다. 마지막에 `list()`가 요청하기 전까지는 어떤 줄도 처리되지 않습니다.",
        "hints": [
            "`startswith`에는 찾을 앞부분을 문자열로 넘깁니다. 둘째 빈칸은 여러 리스트를 하나로 이어 주는 `itertools` 함수예요.",
            '빈칸은 차례로 `"ERROR"`, `chain`입니다.',
        ],
    },
    {
        "concept": """\
---
## 🔹 `itertools.groupby` — 이웃한 같은 값끼리 묶기
`groupby(데이터, key=함수)`는 key 값이 같은 **연속된** 원소를 한 묶음으로 내놓습니다. 떨어져 있는 같은 값은 다른 묶음이 되므로, 보통 **같은 key로 먼저 정렬**한 뒤 씁니다. 각 묶음은 `(key 값, 묶음 이터레이터)` 쌍입니다.

```python
from itertools import groupby
for k, grp in groupby("aabbba"):
    print(k, len(list(grp)))
# a 2 / b 3 / a 1   ← 정렬하지 않으면 a가 두 번 나옴
```""",
        "title": "분류별 매출 합계 (groupby)",
        "level": "상",
        "prompt": "- `sales`는 `(분류, 금액)` 쌍의 리스트입니다.\n- `sorted`와 `groupby`를 써서 분류별 금액 합계 딕셔너리 `totals`를 만드세요. (처음부터 직접 작성)\n- 분류별 거래 건수를 담은 딕셔너리 `counts`도 만드세요. 예: `{\"과일\": 2, …}`",
        "stub": 'from itertools import groupby\n\nsales = [("과일", 3000), ("채소", 1500), ("과일", 2000), ("음료", 1200), ("채소", 2500), ("음료", 900)]\n\ntotals = None  # 여기에 작성\ncounts = None  # 여기에 작성\n',
        "solution": 'from itertools import groupby\n\nsales = [("과일", 3000), ("채소", 1500), ("과일", 2000), ("음료", 1200), ("채소", 2500), ("음료", 900)]\n\ntotals = {}\ncounts = {}\nfor kind, grp in groupby(sorted(sales, key=lambda s: s[0]), key=lambda s: s[0]):\n    amounts = [amount for _, amount in grp]\n    totals[kind] = sum(amounts)\n    counts[kind] = len(amounts)\n',
        "check": 'check("totals", totals, {"과일": 5000, "채소": 4000, "음료": 2100})\ncheck("counts", counts, {"과일": 2, "채소": 2, "음료": 2})\n',
        "explain": "정렬하지 않고 바로 `groupby`하면 과일·채소·과일…처럼 이웃이 계속 바뀌어 묶음이 잘게 쪼개지고, 딕셔너리에 덮어쓰여 합계가 틀립니다. `sorted(sales, key=lambda s: s[0])`로 분류끼리 붙여 놓은 뒤 묶으면 분류마다 한 묶음이 됩니다. 묶음 `grp`도 이터레이터라 한 번만 읽을 수 있으므로, 리스트 `amounts`로 받아 두고 합계와 개수를 둘 다 구했습니다.",
        "hints": [
            "`for kind, grp in groupby(sorted(sales, key=...), key=...)` 꼴로 돌고, `grp`에서 금액만 꺼내 리스트로 만든 뒤 `sum`과 `len`을 쓰세요. 묶음은 한 번만 읽을 수 있어요.",
            "`for kind, grp in groupby(sorted(sales, key=lambda s: s[0]), key=lambda s: s[0]):` 안에서 `amounts = [a for _, a in grp]`, `totals[kind] = sum(amounts)`, `counts[kind] = len(amounts)` (시작 전에 `totals = {}`, `counts = {}`)",
        ],
    },
]
