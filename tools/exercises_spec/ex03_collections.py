SLUG = "03_collections"
TITLE = "3회차. 리스트·튜플·딕셔너리·집합"
INTRO = """\
**목표:** 네 가지 컬렉션의 특징과 자주 쓰는 메서드를 익힙니다.
**진행 방식 (DataCamp 스타일):**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. 코드 셀의 `____` 빈칸을 채워 완성합니다. (상 난이도는 처음부터 직접 작성)
3. 바로 아래 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 계속 틀리면 힌트가 더 구체적이 됩니다.

**예상 시간:** 40분"""

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 리스트: 정렬·슬라이싱·집계
`sorted(리스트)`는 **새 리스트**를 돌려주고 원본은 그대로 둡니다. `reverse=True`면 큰 것부터입니다. 합계 `sum()`, 개수 `len()`, 앞 n개는 `[:n]`.

```python
nums = [5, 2, 9]
sorted(nums, reverse=True)[:2]   # [9, 5]  (nums는 그대로)
sum(nums) / len(nums)            # 평균
```""",
        "title": "점수 상위 3개와 평균",
        "level": "하",
        "prompt": "- `scores = [72, 85, 90, 64, 88]`입니다.\n- 높은 순서대로 상위 3개를 `top3`에 저장하세요. (빈칸 2개)\n- 평균을 소수 첫째 자리까지 반올림해 `avg`에 저장하세요. (빈칸 1개)\n- 원본 `scores`는 바뀌면 안 됩니다.",
        "stub": "scores = [72, 85, 90, 64, 88]\ntop3 = sorted(scores, reverse=____)[:____]\navg = round(sum(scores) / ____(scores), 1)\n",
        "solution": "scores = [72, 85, 90, 64, 88]\ntop3 = sorted(scores, reverse=True)[:3]\navg = round(sum(scores) / len(scores), 1)\n",
        "check": 'check("top3와 원본 보존", (top3, scores), ([90, 88, 85], [72, 85, 90, 64, 88]))\ncheck("avg", avg, 79.8)\n',
        "explain": "`sorted()`는 원본을 바꾸지 않습니다. `list.sort()`는 원본을 직접 바꿉니다.",
        "hints": [
            "큰 것부터 정렬하려면 `reverse`에 참(True)을 줍니다. 평균은 합계를 '개수'로 나눕니다. 개수를 세는 함수는?",
            "빈칸은 차례로 `True`, `3`, `len`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 리스트 수정
`append(값)` 맨 뒤 추가 · `insert(위치, 값)` 지정 위치에 삽입 · `remove(값)` 처음 나오는 값 삭제.

```python
a = ["x", "y"]
a.append("z")       # ['x', 'y', 'z']
a.insert(0, "w")    # ['w', 'x', 'y', 'z']
a.remove("y")       # ['w', 'x', 'z']
```""",
        "title": "리스트 수정",
        "level": "하",
        "prompt": '- `fruits = ["apple", "banana", "cherry"]`입니다.\n- ① 맨 뒤에 `"durian"` 추가 ② 맨 앞에 `"avocado"` 삽입 ③ `"banana"` 삭제\n- 결과는 `["avocado", "apple", "cherry", "durian"]`이 되어야 합니다. (빈칸 3개: 메서드 이름)',
        "stub": 'fruits = ["apple", "banana", "cherry"]\nfruits.____("durian")\nfruits.____(0, "avocado")\nfruits.____("banana")\n',
        "solution": 'fruits = ["apple", "banana", "cherry"]\nfruits.append("durian")\nfruits.insert(0, "avocado")\nfruits.remove("banana")\n',
        "check": 'check("fruits", fruits, ["avocado", "apple", "cherry", "durian"])\n',
        "explain": "`append`는 뒤 추가, `insert(위치, 값)`은 삽입, `remove(값)`은 삭제입니다.",
        "hints": [
            "①은 뒤에 붙이기, ②는 위치(0)를 지정해 끼워 넣기, ③은 값으로 삭제하기입니다.",
            "빈칸은 차례로 `append`, `insert`, `remove`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 튜플과 언패킹
튜플은 `( )`로 만들고 **바꿀 수 없는** 묶음입니다. 변수 여러 개에 풀어 담을 수 있고, 제곱은 `**2`, 제곱근은 `** 0.5`입니다.

```python
p = (6, 8)
a, b = p
(a ** 2 + b ** 2) ** 0.5   # 10.0
```""",
        "title": "튜플 언패킹과 거리",
        "level": "하",
        "prompt": "- 좌표 `point = (3, 4)`를 `x`, `y`에 풀어 담으세요. (빈칸 1개)\n- 원점까지의 거리 `√(x² + y²)`를 `distance`에 저장하세요. (빈칸 1개)",
        "stub": "point = (3, 4)\nx, y = ____\ndistance = (x ** 2 + y ** 2) ** ____\n",
        "solution": "point = (3, 4)\nx, y = point\ndistance = (x ** 2 + y ** 2) ** 0.5\n",
        "check": 'check("x, y", (x, y), (3, 4))\ncheck("distance", distance, 5.0)\n',
        "explain": "튜플은 수정할 수 없지만 풀어서 쓸 수 있습니다. 제곱근은 `** 0.5`입니다.",
        "hints": [
            "풀어 담을 대상은 위에서 만든 튜플 변수입니다. 제곱근은 거듭제곱의 어떤 지수와 같을까요?",
            "첫 번째 빈칸은 `point`, 두 번째 빈칸은 `0.5`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 딕셔너리
`{키: 값}` 형태입니다. `d[키] = 값`으로 추가·수정하고, `d.items()`는 (키, 값) 쌍, `d.values()`는 값들을 돌려줍니다.

```python
d = {"a": 1, "b": 0}
d["c"] = 5
[k for k, v in d.items() if v > 0]   # ['a', 'c']
sum(d.values())                      # 6
```""",
        "title": "재고 딕셔너리",
        "level": "중",
        "prompt": '- `stock = {"apple": 10, "banana": 0, "cherry": 25}`에 `"durian": 7`을 추가하세요. (빈칸 1개)\n- 재고가 1개 이상인 품목 이름 리스트를 `in_stock`에 저장하세요. (빈칸 2개)\n- 전체 재고 합계를 `total`에 저장하세요. (빈칸 1개)',
        "stub": 'stock = {"apple": 10, "banana": 0, "cherry": 25}\nstock["durian"] = ____\nin_stock = [name for name, qty in stock.____() if qty > ____]\ntotal = sum(stock.____())\n',
        "solution": 'stock = {"apple": 10, "banana": 0, "cherry": 25}\nstock["durian"] = 7\nin_stock = [name for name, qty in stock.items() if qty > 0]\ntotal = sum(stock.values())\n',
        "check": 'check("in_stock", in_stock, ["apple", "cherry", "durian"])\ncheck("total", total, 42)\n',
        "explain": "`items()`로 이름과 수량을 같이 꺼내 조건(`qty > 0`)을 걸었고, `values()`로 수량만 더했습니다.",
        "hints": [
            "추가할 값은 문제에 적혀 있습니다. '이름과 수량 쌍'을 꺼내는 메서드와 '값들만' 꺼내는 메서드를 구분하세요. 1개 이상이면 0보다 큰 것입니다.",
            "빈칸은 차례로 `7`, `items`, `0`, `values`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 딕셔너리로 개수 세기 `get`
`d.get(키, 기본값)`은 키가 없으면 기본값을 돌려줘서 오류가 나지 않습니다. 처음 보는 항목을 0에서 시작시킬 때 씁니다.

```python
d = {}
d["x"] = d.get("x", 0) + 1   # {'x': 1}
```
(`for` 반복문은 4회차에서 배웁니다. 틀은 주어집니다.)""",
        "title": "단어 빈도 세기",
        "level": "중",
        "prompt": '- `words`의 단어별 등장 횟수를 딕셔너리 `freq`에 담으세요.\n- `for` 틀 안의 한 줄을 완성하세요. (빈칸 2개)',
        "stub": 'words = ["a", "b", "a", "c", "b", "a"]\nfreq = {}\nfor w in words:\n    freq[w] = freq.____(w, ____) + 1\n',
        "solution": 'words = ["a", "b", "a", "c", "b", "a"]\nfreq = {}\nfor w in words:\n    freq[w] = freq.get(w, 0) + 1\n',
        "check": 'check("freq", freq, {"a": 3, "b": 2, "c": 1})\n',
        "explain": "처음 보는 단어는 `get(w, 0)`이 0을 주므로 오류 없이 1부터 시작합니다.",
        "hints": [
            "키가 없을 때 기본값을 주는 딕셔너리 메서드가 있습니다. 처음 등장하는 단어는 몇 번 나온 상태에서 시작할까요?",
            "빈칸은 차례로 `get`, `0`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 집합
`{ }` 안에 중복 없이 담는 순서 없는 묶음입니다. `a.intersection(b)` 교집합 · `a.difference(b)` a에만 있는 것 · `a.union(b)` 합집합. (기호 `&`, `-`, `|`로도 쓸 수 있습니다.)

```python
a, b = {1, 2, 3}, {2, 3, 4}
a.intersection(b)   # {2, 3}
```""",
        "title": "집합으로 수강생 비교",
        "level": "중",
        "prompt": '- A반과 B반 명단이 있습니다.\n- 두 반에 모두 있는 사람을 `both`에 저장하세요. (빈칸 1개)\n- A반에만 있는 사람을 `only_a`에 저장하세요. (빈칸 1개)\n- 두 반을 합친 전체 인원수(중복 제외)를 `total`에 저장하세요. (빈칸 1개)',
        "stub": 'class_a = {"민수", "지은", "하준", "서연"}\nclass_b = {"지은", "서연", "도윤"}\nboth = class_a.____(class_b)\nonly_a = class_a.____(class_b)\ntotal = len(class_a.____(class_b))\n',
        "solution": 'class_a = {"민수", "지은", "하준", "서연"}\nclass_b = {"지은", "서연", "도윤"}\nboth = class_a.intersection(class_b)\nonly_a = class_a.difference(class_b)\ntotal = len(class_a.union(class_b))\n',
        "check": 'check("both", both, {"지은", "서연"})\ncheck("only_a", only_a, {"민수", "하준"})\ncheck("total", total, 5)\n',
        "explain": "교집합 `intersection`, 차집합 `difference`, 합집합 `union`입니다. 집합은 중복을 허용하지 않습니다.",
        "hints": [
            "'모두 있는' = 교집합, '한쪽에만 있는' = 차집합, '전체(중복 제외)' = 합집합의 영어 이름을 떠올려 보세요.",
            "빈칸은 차례로 `intersection`, `difference`, `union`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 딕셔너리의 순서와 중복
딕셔너리는 키 **중복을 허용하지 않고** 키를 넣은 **순서를 유지**합니다. `dict.fromkeys(리스트)`는 리스트 원소를 키로 하는 딕셔너리를 만듭니다. `list(딕셔너리)`는 키 리스트가 됩니다.

```python
list(dict.fromkeys(["b", "a", "b"]))   # ['b', 'a']
```""",
        "title": "순서를 유지한 중복 제거",
        "level": "상",
        "prompt": "- `data = [3, 1, 3, 2, 1, 5, 2]`입니다.\n- 중복을 없애되 **처음 나온 순서는 유지**한 리스트를 `unique`에 저장하세요. (처음부터 직접 작성)\n- `set`만 쓰면 순서가 보장되지 않습니다.",
        "stub": "data = [3, 1, 3, 2, 1, 5, 2]\nunique = None  # 여기에 작성\n",
        "solution": "data = [3, 1, 3, 2, 1, 5, 2]\nunique = list(dict.fromkeys(data))\n",
        "check": 'check("unique", unique, [3, 1, 2, 5])\n',
        "explain": "`dict.fromkeys(data)`가 중복 제거와 순서 유지를 동시에 해 주고, `list()`로 키만 꺼냅니다.",
        "hints": [
            "`set`은 순서를 잃습니다. 키 순서를 유지하는 딕셔너리를 중간 단계로 쓰는 방법을 위 개념 설명에서 찾아보세요.",
            "`unique = list(dict.fromkeys(data))`",
        ],
    },
]
