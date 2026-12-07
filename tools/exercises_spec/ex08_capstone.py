SLUG = "08_capstone"
TITLE = "8회차. 종합 미니과제 — 과일 가게 주문 분석"
INTRO = """\
**목표:** 1~7회차에서 배운 변수·문자열·컬렉션·조건·반복·함수·예외·클래스를 섞어서 작은 분석을 완성합니다.
**상황:** 과일 가게의 주문 기록(가상 데이터)을 분석합니다.
**진행 방식 (DataCamp 스타일):**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. 코드 셀의 `____` 빈칸을 채워 완성합니다. (상 난이도는 처음부터 직접 작성)
3. 바로 아래 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 계속 틀리면 힌트가 더 구체적이 됩니다.

**예상 시간:** 60분

```python
# 이 회차에서 쓰는 주문 데이터 (각 문제 코드 셀에 포함되어 있습니다)
orders = [
    {"item": "사과", "price": 1200, "qty": 3},
    {"item": "배",   "price": 2500, "qty": 1},
    {"item": "사과", "price": 1200, "qty": 2},
    {"item": "귤",   "price": 800,  "qty": 10},
    {"item": "배",   "price": 2500, "qty": 2},
]
```"""

_ORDERS = (
    "orders = [\n"
    '    {"item": "사과", "price": 1200, "qty": 3},\n'
    '    {"item": "배", "price": 2500, "qty": 1},\n'
    '    {"item": "사과", "price": 1200, "qty": 2},\n'
    '    {"item": "귤", "price": 800, "qty": 10},\n'
    '    {"item": "배", "price": 2500, "qty": 2},\n'
    "]\n"
)

_QTY_BY_ITEM = (
    "qty_by_item = {}\n"
    "for o in orders:\n"
    '    qty_by_item[o["item"]] = qty_by_item.get(o["item"], 0) + o["qty"]\n'
)

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 딕셔너리 리스트 집계
데이터가 `[{...}, {...}]` 형태일 때는 `for o in orders`로 한 건씩 꺼내 `o["키"]`로 값을 읽습니다. 제너레이터 식 `sum(식 for o in orders)`는 반복과 합계를 한 줄에 합칩니다.

```python
sum(o["price"] for o in orders)
```""",
        "title": "총 매출 구하기",
        "level": "하",
        "prompt": "- 각 주문의 매출은 `가격 × 수량`입니다.\n- 모든 주문의 매출을 더해 `total`에 저장하세요. (빈칸 1개: 수량을 읽는 키)",
        "stub": _ORDERS + 'total = sum(o["price"] * o["____"] for o in orders)\n',
        "solution": _ORDERS + 'total = sum(o["price"] * o["qty"] for o in orders)\n',
        "check": 'check("total", total, 21500)\n',
        "explain": "3600 + 2500 + 2400 + 8000 + 5000 = 21,500원입니다. 딕셔너리의 수량 키는 `\"qty\"`입니다.",
        "hints": [
            "각 주문 딕셔너리에서 수량을 담고 있는 키 이름은 데이터 위쪽에서 확인할 수 있어요.",
            "빈칸에는 `qty`를 쓰세요.",
        ],
    },
    {
        "concept": """\
---
## 🔹 그룹별 합계 (딕셔너리 누적)
`d[키] = d.get(키, 0) + 값` 패턴으로 같은 키끼리 값을 누적합니다. 처음 보는 키는 0에서 시작합니다.""",
        "title": "품목별 수량 합계",
        "level": "하",
        "prompt": "- 품목(`item`)별 수량(`qty`) 합계를 딕셔너리 `qty_by_item`에 담으세요.\n- 처음 보는 품목의 시작값을 완성하세요. (빈칸 1개)",
        "stub": _ORDERS + "qty_by_item = {}\nfor o in orders:\n    qty_by_item[o[\"item\"]] = qty_by_item.get(o[\"item\"], ____) + o[\"qty\"]\n",
        "solution": _ORDERS + _QTY_BY_ITEM,
        "check": 'check("qty_by_item", qty_by_item, {"사과": 5, "배": 3, "귤": 10})\n',
        "explain": "`get(키, 0)`은 처음 보는 품목에서 0을 돌려줘서 오류 없이 누적이 시작됩니다.",
        "hints": [
            "처음 등장한 품목에는 아직 더한 수량이 없습니다. 시작 값은?",
            "빈칸에는 `0`을 쓰세요.",
        ],
    },
    {
        "concept": """\
---
## 🔹 `max`의 `key`
`max(딕셔너리, key=함수)`는 키들 중 함수 결과가 가장 큰 키를 돌려줍니다. 딕셔너리의 `get` 메서드를 `key`로 주면 **값이 가장 큰 키**를 얻습니다.

```python
d = {"a": 3, "b": 9}
max(d, key=d.get)     # 'b'
```""",
        "title": "가장 많이 팔린 품목",
        "level": "중",
        "prompt": "- 품목별 수량 `qty_by_item`이 이미 만들어져 있습니다.\n- 수량이 가장 많은 품목의 이름을 `best`에 저장하세요. (빈칸 1개: `key`에 줄 메서드)",
        "stub": _ORDERS + _QTY_BY_ITEM + "best = max(qty_by_item, key=qty_by_item.____)\n",
        "solution": _ORDERS + _QTY_BY_ITEM + "best = max(qty_by_item, key=qty_by_item.get)\n",
        "check": 'check("best", best, "귤")\n',
        "explain": "`key=qty_by_item.get`이라 각 품목의 수량을 기준으로 비교하므로, 10개로 가장 많은 `\"귤\"`이 뽑힙니다.",
        "hints": [
            "각 키(품목)에 대응하는 '값(수량)'을 꺼내는 딕셔너리 메서드의 이름은? 괄호는 붙이지 않습니다.",
            "빈칸에는 `get`을 쓰세요.",
        ],
    },
    {
        "concept": """\
---
## 🔹 함수로 정리하기 + 숫자 서식
반복해서 쓰는 처리는 함수로 묶습니다. f-string의 `{값:,}`는 천 단위 쉼표를 넣습니다.

```python
def fmt(n):
    return f"{n:,}원"
fmt(1500)    # '1,500원'
```""",
        "title": "금액을 보기 좋게",
        "level": "중",
        "prompt": "- `format_won(n)`은 `\"21,500원\"`처럼 천 단위 쉼표와 `원`을 붙인 문자열을 돌려줍니다. (빈칸 1개: 서식 문자)\n- 아래 `total`, `revenue_text`는 이미 작성되어 있습니다.",
        "stub": _ORDERS + 'total = sum(o["price"] * o["qty"] for o in orders)\n\ndef format_won(n):\n    return f"{n:____}원"\n\nrevenue_text = format_won(total)\n',
        "solution": _ORDERS + 'total = sum(o["price"] * o["qty"] for o in orders)\n\ndef format_won(n):\n    return f"{n:,}원"\n\nrevenue_text = format_won(total)\n',
        "check": 'check("revenue_text", revenue_text, "21,500원")\n',
        "explain": "`{n:,}`가 천 단위 쉼표를 넣어 `21500`을 `21,500`으로 바꿉니다.",
        "hints": [
            "콜론(`:`) 뒤에 천 단위 구분 기호를 넣습니다.",
            "빈칸에는 쉼표 `,` 하나만 쓰세요.",
        ],
    },
    {
        "concept": """\
---
## 🔹 문자열 정리 + 정렬
`strip()`은 앞뒤 공백 제거, `title()`은 단어 첫 글자 대문자. 리스트 컴프리헨션으로 모든 원소에 한꺼번에 적용하고, `sorted()`로 알파벳순 정렬합니다.

```python
[s.strip().upper() for s in [" a ", "b "]]    # ['A', 'B']
```""",
        "title": "손님 이름 정리",
        "level": "중",
        "prompt": "- `raw_names`의 각 이름에서 앞뒤 공백을 지우고 첫 글자만 대문자로 만들어 `cleaned`에 저장하세요. (빈칸 2개)\n- 정리된 이름을 알파벳순으로 정렬해 `ordered`에 저장하는 줄은 이미 작성되어 있습니다.",
        "stub": 'raw_names = ["  kim ", "LEE", "park  ", "Choi"]\ncleaned = [n.____().____() for n in raw_names]\nordered = sorted(cleaned)\n',
        "solution": 'raw_names = ["  kim ", "LEE", "park  ", "Choi"]\ncleaned = [n.strip().title() for n in raw_names]\nordered = sorted(cleaned)\n',
        "check": 'check("cleaned", cleaned, ["Kim", "Lee", "Park", "Choi"])\ncheck("ordered", ordered, ["Choi", "Kim", "Lee", "Park"])\n',
        "explain": "`strip()`으로 공백을 지우고 `title()`로 `LEE`를 `Lee`로 바꿨습니다. 메서드를 이어 쓰면 한 줄로 정리됩니다.",
        "hints": [
            "첫 번째는 앞뒤 공백 제거, 두 번째는 첫 글자만 대문자로 바꾸는 메서드입니다.",
            "빈칸은 차례로 `strip`, `title`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 예외 처리로 안전하게 계산
0으로 나누면 `ZeroDivisionError`가 납니다. `try`/`except`로 잡아서 대체 값을 넣으면 프로그램이 멈추지 않습니다.

```python
try:
    r = 10 / 0
except ZeroDivisionError:
    r = None
```""",
        "title": "0으로 나누기 방지",
        "level": "중",
        "prompt": "- `pairs`의 각 `(a, b)`에 대해 `a / b`를 `results`에 담으세요.\n- `b`가 0이어서 오류가 나면 `None`을 담습니다. (빈칸 2개: 오류 이름, 대체 값)",
        "stub": "pairs = [(10, 2), (5, 0), (9, 3)]\nresults = []\nfor a, b in pairs:\n    try:\n        results.append(a / b)\n    except ____:\n        results.append(____)\n",
        "solution": "pairs = [(10, 2), (5, 0), (9, 3)]\nresults = []\nfor a, b in pairs:\n    try:\n        results.append(a / b)\n    except ZeroDivisionError:\n        results.append(None)\n",
        "check": 'check("results", results, [5.0, None, 3.0])\n',
        "explain": "`5 / 0`에서 `ZeroDivisionError`가 나고, `except`가 대신 `None`을 넣습니다. 나머지 계산은 정상 진행됩니다.",
        "hints": [
            "0으로 나누면 나는 오류의 이름과, '값 없음'을 뜻하는 파이썬 값을 떠올려 보세요.",
            "빈칸은 차례로 `ZeroDivisionError`, `None`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 클래스로 묶어 관리하기
데이터(속성)와 그 데이터를 다루는 동작(메서드)을 하나의 클래스로 묶으면 코드가 정리됩니다. 같은 품목을 여러 번 담을 때는 딕셔너리로 수량을 누적할 수 있습니다.

```python
class Box:
    def __init__(self):
        self.items = {}
    def put(self, name, n=1):
        self.items[name] = self.items.get(name, 0) + n
```""",
        "title": "장바구니 클래스",
        "level": "상",
        "prompt": "- `Cart` 클래스를 작성하세요. (처음부터 직접 작성)\n- `add(name, price, qty=1)`: 상품을 담는다. 같은 이름을 다시 담으면 **수량이 누적**된다 (가격은 같다고 가정)\n- `total()`: 담긴 모든 상품의 `가격 × 수량` 합계를 돌려준다\n- `qty(name)`: 해당 상품의 현재 수량을 돌려준다\n- 클래스를 완성한 뒤 아래 사용 코드를 실행하세요. (수정 금지)",
        "stub": 'Cart = None  # 여기에 작성\n\n# 아래는 수정하지 마세요\ncart = Cart()\ncart.add("사과", 1200, 3)\ncart.add("귤", 800, 10)\ncart.add("사과", 1200, 2)\ncart_total = cart.total()\napple_qty = cart.qty("사과")\n',
        "solution": 'class Cart:\n    def __init__(self):\n        self.items = {}   # 이름 -> [가격, 수량]\n\n    def add(self, name, price, qty=1):\n        if name in self.items:\n            self.items[name][1] += qty\n        else:\n            self.items[name] = [price, qty]\n\n    def total(self):\n        return sum(price * qty for price, qty in self.items.values())\n\n    def qty(self, name):\n        return self.items[name][1]\n\ncart = Cart()\ncart.add("사과", 1200, 3)\ncart.add("귤", 800, 10)\ncart.add("사과", 1200, 2)\ncart_total = cart.total()\napple_qty = cart.qty("사과")\n',
        "check": 'check("cart_total", cart_total, 14000)\ncheck("apple_qty", apple_qty, 5)\n',
        "explain": "사과 5개(6,000원) + 귤 10개(8,000원) = 14,000원입니다. 같은 이름은 `if name in self.items`로 구분해 수량만 더합니다.",
        "hints": [
            "`__init__`에서 `self.items = {}`를 만들고, 이름을 키로 `[가격, 수량]`을 저장하세요. 이미 있는 이름이면 수량만 늘립니다.",
            "`total`은 `sum(price * qty for price, qty in self.items.values())`, `qty`는 `self.items[name][1]`을 돌려주면 됩니다.",
        ],
    },
]
