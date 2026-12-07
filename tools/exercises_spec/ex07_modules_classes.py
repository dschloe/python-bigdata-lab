SLUG = "07_modules_classes"
TITLE = "7회차. 모듈과 클래스 기초"
INTRO = """\
**목표:** 표준 라이브러리 모듈을 가져다 쓰고, 클래스·메서드·상속의 기본을 익힙니다.
**진행 방식 (DataCamp 스타일):**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. 코드 셀의 `____` 빈칸을 채워 완성합니다. (상 난이도는 처음부터 직접 작성)
3. 바로 아래 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 계속 틀리면 힌트가 더 구체적이 됩니다.

**예상 시간:** 45분"""

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 모듈 가져오기 `import`
다른 사람이 만들어 둔 기능 묶음을 모듈이라 합니다. `import 모듈`로 가져와 `모듈.기능()`으로 쓰거나, `from 모듈 import 기능`으로 기능만 가져옵니다. `math`는 수학 모듈입니다.

```python
import math
math.floor(2.7)         # 2
from math import floor
floor(2.7)              # 2
```""",
        "title": "math 모듈 사용",
        "level": "하",
        "prompt": "- `math` 모듈의 함수로 16의 제곱근을 구해 `root`에 저장하세요. (빈칸 1개)\n- `math`에서 올림 함수를 직접 가져와(`from ... import ...`) 2.1을 올림한 값을 `up`에 저장하세요. (빈칸 2개)",
        "stub": "import math\nroot = math.____(16)\n\nfrom math import ____\nup = ____(2.1)\n",
        "solution": "import math\nroot = math.sqrt(16)\n\nfrom math import ceil\nup = ceil(2.1)\n",
        "check": 'check("root", root, 4.0)\ncheck("up", up, 3)\n',
        "explain": "`sqrt`는 제곱근, `ceil`은 올림입니다. `from math import ceil`을 하면 `math.` 없이 바로 `ceil()`로 쓸 수 있습니다.",
        "hints": [
            "제곱근은 square root의 줄임말, 올림은 천장(ceiling)의 줄임말입니다.",
            "빈칸은 차례로 `sqrt`, `ceil`, `ceil`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 날짜 다루기 `datetime.date`
`date(년, 월, 일)`로 날짜를 만듭니다. 두 날짜를 빼면 `timedelta`가 되고, `.days`로 일수를 얻습니다. `.weekday()`는 요일을 0(월)~6(일)로 돌려줍니다.

```python
from datetime import date
(date(2026, 1, 11) - date(2026, 1, 1)).days    # 10
date(2026, 1, 1).weekday()                     # 3 (목요일)
```""",
        "title": "크리스마스까지 남은 날과 요일",
        "level": "하",
        "prompt": "- `today`부터 `xmas`까지 남은 일수를 `days_left`에 저장하세요. (빈칸 1개)\n- `xmas`의 요일(월=0 … 일=6)을 `weekday`에 저장하세요. (빈칸 1개)",
        "stub": "from datetime import date\n\ntoday = date(2026, 12, 7)\nxmas = date(2026, 12, 25)\ndays_left = (xmas - today).____\nweekday = xmas.____()\n",
        "solution": "from datetime import date\n\ntoday = date(2026, 12, 7)\nxmas = date(2026, 12, 25)\ndays_left = (xmas - today).days\nweekday = xmas.weekday()\n",
        "check": 'check("days_left", days_left, 18)\ncheck("weekday", weekday, 4)\n',
        "explain": "날짜끼리 빼면 `timedelta`가 되고 `.days`로 일수를 꺼냅니다. 2026-12-25는 금요일이라 `weekday()`는 4입니다.",
        "hints": [
            "첫 빈칸은 timedelta에서 '일수'를 꺼내는 속성, 둘째 빈칸은 요일을 숫자로 알려주는 메서드입니다.",
            "빈칸은 차례로 `days`, `weekday`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 `collections.Counter`
`Counter(반복가능객체)`는 원소별 개수를 세어 줍니다. `most_common(n)`은 개수가 많은 순으로 상위 n개를 `(값, 개수)` 리스트로 돌려줍니다.

```python
from collections import Counter
Counter("aab").most_common(1)    # [('a', 2)]
```""",
        "title": "가장 많이 나온 글자",
        "level": "하",
        "prompt": "- `collections`에서 `Counter`를 가져오세요. (빈칸 1개)\n- `\"mississippi\"`의 글자 수를 `Counter`로 세세요. (빈칸 1개)\n- 가장 많이 나온 글자 1개의 `(글자, 횟수)`를 `top`에 저장하세요. (빈칸 1개)",
        "stub": 'from collections import ____\n\nc = ____("mississippi")\ntop = c.most_common(____)[0]\n',
        "solution": 'from collections import Counter\n\nc = Counter("mississippi")\ntop = c.most_common(1)[0]\n',
        "check": 'check("top", top, ("i", 4))\n',
        "explain": "`most_common(1)`은 `[('i', 4)]`이고 `[0]`으로 첫 원소를 꺼냅니다. `i`와 `s`가 4번으로 같으면 먼저 나온 글자가 앞에 옵니다.",
        "hints": [
            "가져올 클래스와 만들 객체의 이름은 같고, `most_common`에는 '몇 개'를 줄지 숫자를 씁니다.",
            "빈칸은 차례로 `Counter`, `Counter`, `1`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 클래스와 객체
`class 이름:`으로 설계도를 만들고, `이름(...)`으로 객체를 만듭니다. `__init__`은 객체가 만들어질 때 자동 실행되는 초기화 메서드이고, `self`는 그 객체 자신입니다. `self.속성`에 값을 저장해 둡니다.

```python
class Cup:
    def __init__(self, size):
        self.size = size
    def label(self):
        return f"{self.size}ml"

Cup(300).label()    # '300ml'
```""",
        "title": "Dog 클래스 만들기",
        "level": "중",
        "prompt": "- `Dog`는 이름과 나이를 받아 속성으로 저장합니다. `__init__`에서 `name`을 `self.name`에 저장하세요. (빈칸 1개)\n- `bark()` 메서드는 `\"이름: 멍!\"`을 돌려줍니다.\n- 아래 `d = Dog(...)`와 `msg = d.bark()`는 이미 작성되어 있습니다.",
        "stub": 'class Dog:\n    def __init__(self, name, age):\n        self.name = ____\n        self.age = age\n\n    def bark(self):\n        return f"{self.name}: 멍!"\n\nd = Dog("보리", 3)\nmsg = d.bark()\n',
        "solution": 'class Dog:\n    def __init__(self, name, age):\n        self.name = name\n        self.age = age\n\n    def bark(self):\n        return f"{self.name}: 멍!"\n\nd = Dog("보리", 3)\nmsg = d.bark()\n',
        "check": 'check("name", d.name, "보리")\ncheck("msg", msg, "보리: 멍!")\n',
        "explain": "`self.name = name`은 받은 인자를 객체의 속성으로 저장합니다. 메서드에서는 `self.name`으로 꺼내 씁니다.",
        "hints": [
            "`__init__`이 받은 매개변수 이름을 그대로 오른쪽에 쓰면 객체에 저장됩니다.",
            "빈칸에는 `name`을 쓰세요.",
        ],
    },
    {
        "concept": """\
---
## 🔹 메서드로 상태 바꾸기
메서드는 `self.속성`을 읽고 바꿔서 객체의 **상태**를 관리합니다. 조건에 따라 바꿀지 말지도 결정할 수 있습니다.

```python
class Light:
    def __init__(self):
        self.on = False
    def toggle(self):
        self.on = not self.on
```""",
        "title": "입출금 계좌",
        "level": "중",
        "prompt": "- `Account`의 `deposit(amount)`는 잔액을 `amount`만큼 늘립니다. (빈칸 1개)\n- `withdraw(amount)`는 잔액이 충분할 때만 출금합니다. 잔액이 부족하면 아무것도 하지 않습니다. (빈칸 1개)\n- 아래 사용 코드는 이미 작성되어 있습니다. 최종 잔액이 `result`에 담깁니다.",
        "stub": "class Account:\n    def __init__(self, balance=0):\n        self.balance = balance\n\n    def deposit(self, amount):\n        self.balance = self.balance + ____\n\n    def withdraw(self, amount):\n        if amount <= self.____:\n            self.balance -= amount\n\nacct = Account(100)\nacct.deposit(50)\nacct.withdraw(30)\nacct.withdraw(500)\nresult = acct.balance\n",
        "solution": "class Account:\n    def __init__(self, balance=0):\n        self.balance = balance\n\n    def deposit(self, amount):\n        self.balance = self.balance + amount\n\n    def withdraw(self, amount):\n        if amount <= self.balance:\n            self.balance -= amount\n\nacct = Account(100)\nacct.deposit(50)\nacct.withdraw(30)\nacct.withdraw(500)\nresult = acct.balance\n",
        "check": 'check("result", result, 120)\n',
        "explain": "100 + 50 − 30 = 120. 500 출금은 잔액(120)보다 커서 무시됩니다.",
        "hints": [
            "입금은 현재 잔액에 입금액(`amount`)을 더하고, 출금 조건은 '출금액이 잔액 이하'입니다. 잔액은 어느 속성에 있을까요?",
            "빈칸은 차례로 `amount`, `balance`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 상속
`class 자식(부모):`는 부모의 속성과 메서드를 물려받고, 같은 이름의 메서드를 다시 정의(**오버라이딩**)해 바꿀 수 있습니다. `isinstance(객체, 클래스)`는 객체가 그 클래스(또는 자식)인지 알려줍니다.

```python
class Bird:
    def move(self): return "날아간다"
class Penguin(Bird):
    def move(self): return "걷는다"
```""",
        "title": "동물과 고양이 (상속)",
        "level": "중",
        "prompt": "- `Cat`이 `Animal`을 상속하도록 클래스 정의의 괄호 안을 완성하세요. (빈칸 1개)\n- `Cat`은 `speak()`를 다시 정의해 `\"야옹\"`을 돌려줍니다.\n- 아래 `sounds`, `is_animal`은 이미 작성되어 있습니다.",
        "stub": 'class Animal:\n    def speak(self):\n        return "..."\n\nclass Cat(____):\n    def speak(self):\n        return "야옹"\n\nsounds = [Animal().speak(), Cat().speak()]\nis_animal = isinstance(Cat(), Animal)\n',
        "solution": 'class Animal:\n    def speak(self):\n        return "..."\n\nclass Cat(Animal):\n    def speak(self):\n        return "야옹"\n\nsounds = [Animal().speak(), Cat().speak()]\nis_animal = isinstance(Cat(), Animal)\n',
        "check": 'check("sounds", sounds, ["...", "야옹"])\ncheck("is_animal", is_animal, True)\n',
        "explain": "`Cat(Animal)`처럼 괄호에 부모 클래스를 쓰면 상속입니다. 상속하지 않으면 `isinstance(Cat(), Animal)`은 `False`입니다.",
        "hints": [
            "상속할 때 괄호 안에는 물려받을 부모 클래스의 이름을 씁니다.",
            "빈칸에는 `Animal`을 쓰세요.",
        ],
    },
    {
        "concept": """\
---
## 🔹 나만의 자료구조 클래스
리스트 같은 기본 자료형을 속성으로 품고, 필요한 동작만 메서드로 열어 주면 새로운 자료구조를 만들 수 있습니다. **스택**은 마지막에 넣은 것을 먼저 꺼내는(LIFO) 구조입니다.

```python
items = []
items.append(1); items.append(2)   # push
items.pop()                        # 2  (마지막 것)
items[-1]                          # 마지막 원소 보기
```""",
        "title": "스택(Stack) 클래스 만들기",
        "level": "상",
        "prompt": "- `Stack` 클래스를 작성하세요. (처음부터 직접 작성)\n- `push(x)`: 맨 위에 `x`를 넣는다\n- `pop()`: 맨 위 원소를 꺼내 돌려주고 스택에서 제거한다\n- `peek()`: 맨 위 원소를 돌려주되 제거하지는 않는다\n- `size()`: 현재 원소 개수를 돌려준다\n- 클래스를 완성한 뒤 아래 사용 코드를 실행하세요. (수정 금지)",
        "stub": "Stack = None  # 여기에 작성\n\n# 아래는 수정하지 마세요\ns = Stack()\ns.push(1)\ns.push(2)\ns.push(3)\npopped = s.pop()\ntop = s.peek()\nsize = s.size()\n",
        "solution": "class Stack:\n    def __init__(self):\n        self.items = []\n\n    def push(self, x):\n        self.items.append(x)\n\n    def pop(self):\n        return self.items.pop()\n\n    def peek(self):\n        return self.items[-1]\n\n    def size(self):\n        return len(self.items)\n\ns = Stack()\ns.push(1)\ns.push(2)\ns.push(3)\npopped = s.pop()\ntop = s.peek()\nsize = s.size()\n",
        "check": 'check("popped", popped, 3)\ncheck("top", top, 2)\ncheck("size", size, 2)\n',
        "explain": "`__init__`에서 빈 리스트를 만들어 두고, `append`/`pop`/`[-1]`/`len`으로 각 메서드를 구현합니다. 3을 꺼낸 뒤 남은 `[1, 2]`의 맨 위는 2, 개수는 2입니다.",
        "hints": [
            "`class Stack:` 안에서 `__init__(self)`로 `self.items = []`를 만들고, 각 메서드는 이 리스트를 다루게 하세요.",
            "`push`는 `append`, `pop`은 `self.items.pop()`을 `return`, `peek`는 `self.items[-1]`, `size`는 `len(self.items)`입니다.",
        ],
    },
]
