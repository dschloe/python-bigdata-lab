SLUG = "02_strings"
TITLE = "2회차. 문자열과 f-string"
INTRO = """\
**목표:** 문자열 메서드, 인덱싱·슬라이싱, 치환, 숫자 서식(f-string)을 익힙니다.
**진행 방식 (DataCamp 스타일):**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. 코드 셀의 `____` 빈칸을 채워 완성합니다. (상 난이도는 처음부터 직접 작성)
3. 바로 아래 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 계속 틀리면 힌트가 더 구체적이 됩니다.

**예상 시간:** 30분"""

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 문자열 나누기 `split`
`문자열.split(구분자)`는 구분자를 기준으로 잘라 **리스트**로 돌려줍니다. 결과 개수만큼 변수에 한 번에 풀어 담을 수 있습니다.

```python
first, last = "kim-ha".split("-")   # first="kim", last="ha"
```""",
        "title": "이메일 분리",
        "level": "하",
        "prompt": '- `email = "hello.world@example.com"`이 있습니다.\n- `@`를 기준으로 나눠 앞부분은 `user`, 뒷부분은 `domain`에 담으세요. (빈칸 1개)',
        "stub": 'email = "hello.world@example.com"\nuser, domain = email.split(____)\n',
        "solution": 'email = "hello.world@example.com"\nuser, domain = email.split("@")\n',
        "check": 'check("user", user, "hello.world")\ncheck("domain", domain, "example.com")\n',
        "explain": "`split(\"@\")`는 `[\"hello.world\", \"example.com\"]`를 돌려주고 두 변수에 풀어 담깁니다.",
        "hints": [
            "자르는 기준이 되는 글자는 무엇인가요? 문자열이므로 따옴표로 감싸야 합니다.",
            "빈칸에는 `\"@\"`를 쓰세요.",
        ],
    },
    {
        "concept": """\
---
## 🔹 정리 메서드
`strip()` 앞뒤 공백 제거 · `lower()` 소문자 · `upper()` 대문자 · `title()` 단어 첫 글자만 대문자. 메서드는 이어서 쓸 수 있습니다.

```python
"  Hi  ".strip().upper()   # 'HI'
```""",
        "title": "공백·대소문자 정리",
        "level": "하",
        "prompt": '- `raw = "  PyThon Is FUN  "`의 앞뒤 공백을 지우고 모두 소문자로 만든 것을 `clean`에 저장하세요. (빈칸 1개)\n- `clean`의 각 단어 첫 글자만 대문자로 만든 것을 `title`에 저장하세요. (빈칸 1개)',
        "stub": 'raw = "  PyThon Is FUN  "\nclean = raw.____().lower()\ntitle = clean.____()\n',
        "solution": 'raw = "  PyThon Is FUN  "\nclean = raw.strip().lower()\ntitle = clean.title()\n',
        "check": 'check("clean", clean, "python is fun")\ncheck("title", title, "Python Is Fun")\n',
        "explain": "문자열은 바뀌지 않고 메서드마다 새 문자열이 만들어집니다. 그래서 `.strip().lower()`처럼 이어 쓸 수 있습니다.",
        "hints": [
            "첫 번째는 '앞뒤 공백 제거', 두 번째는 '단어마다 첫 글자 대문자' 메서드입니다.",
            "첫 번째 빈칸은 `strip`, 두 번째 빈칸은 `title`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 슬라이싱
`문자열[시작:끝]`은 시작 위치부터 **끝 직전**까지를 자릅니다. 위치는 0부터 세고, 음수는 뒤에서부터입니다.

```python
s = "ABCDEFG"
s[2:5]   # 'CDE'
s[-3:]   # 'EFG'
```""",
        "title": "슬라이싱으로 코드 해석",
        "level": "중",
        "prompt": '- 제품 코드 `code = "KR-2026-001234"`가 있습니다.\n- 연도 `"2026"`을 잘라 `year`에 저장하세요. (빈칸 2개)\n- 마지막 6자리를 정수로 바꿔 `serial`에 저장하세요. (빈칸 1개)',
        "stub": 'code = "KR-2026-001234"\nyear = code[____:____]\nserial = int(code[____:])\n',
        "solution": 'code = "KR-2026-001234"\nyear = code[3:7]\nserial = int(code[-6:])\n',
        "check": 'check("year", year, "2026")\ncheck("serial", serial, 1234)\n',
        "explain": "`code[3:7]`은 3번 이상 7번 미만 위치(2026)입니다. `-6:`은 끝에서 6글자이고, `int(\"001234\")`는 1234입니다.",
        "hints": [
            "`K`가 0번, `R`이 1번, `-`가 2번입니다. 2026의 `2`는 몇 번 위치일까요? 마지막 6글자는 음수 인덱스를 쓰세요.",
            "`year = code[3:7]`, `serial = int(code[-6:])` 입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 개수 세기 `count`
`문자열.count(찾을문자열)`은 겹치지 않게 몇 번 나오는지 셉니다.

```python
"hello".count("l")   # 2
```""",
        "title": "글자 수 세기",
        "level": "중",
        "prompt": '- `text = "banana bandana"`가 있습니다.\n- 부분 문자열 `"an"`이 나오는 횟수를 `an_count`에 저장하세요. (빈칸 1개)\n- 글자 `"a"`가 나오는 횟수를 `a_count`에 저장하세요. (빈칸 1개)',
        "stub": 'text = "banana bandana"\nan_count = text.count(____)\na_count = text.count(____)\n',
        "solution": 'text = "banana bandana"\nan_count = text.count("an")\na_count = text.count("a")\n',
        "check": 'check("an_count", an_count, 4)\ncheck("a_count", a_count, 6)\n',
        "explain": "`count`는 부분 문자열의 등장 횟수를 돌려줍니다. 한 글자든 여러 글자든 같은 방식입니다.",
        "hints": [
            "세고 싶은 문자열을 따옴표로 감싸서 넣으세요.",
            "첫 번째 빈칸은 `\"an\"`, 두 번째 빈칸은 `\"a\"`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 치환 `replace`와 슬라이싱 조합
`replace(바꿀것, 새것)`으로 글자를 바꾸거나 지우고, 슬라이싱 조각을 `+`로 이어 붙여 일부만 가릴 수 있습니다.

```python
"a-b-c".replace("-", "")   # 'abc'
"abcdef"[:2] + "**" + "abcdef"[4:]   # 'ab**ef'
```""",
        "title": "전화번호 가공",
        "level": "중",
        "prompt": '- `phone = "010-1234-5678"`이 있습니다.\n- 하이픈을 모두 없앤 숫자 문자열을 `digits`에 저장하세요. (빈칸 1개)\n- 가운데 네 자리를 `****`로 가린 `"010-****-5678"`을 `masked`에 저장하세요. (빈칸 2개)',
        "stub": 'phone = "010-1234-5678"\ndigits = phone.replace(____, "")\nmasked = phone[:____] + "****" + phone[____:]\n',
        "solution": 'phone = "010-1234-5678"\ndigits = phone.replace("-", "")\nmasked = phone[:4] + "****" + phone[8:]\n',
        "check": 'check("digits", digits, "01012345678")\ncheck("masked", masked, "010-****-5678")\n',
        "explain": "앞 `010-`(4글자)와 뒤 `-5678`(8번 위치부터) 사이의 `1234`만 `****`로 바꾼 셈입니다.",
        "hints": [
            "지우고 싶은 글자는 하이픈입니다. 가리기에서는 `010-`이 몇 글자인지, `-5678`이 몇 번 위치에서 시작하는지 세어 보세요.",
            "`digits`의 빈칸은 `\"-\"`, `masked`의 빈칸은 `4`와 `8`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 f-string 서식
`{값:,}`은 천 단위 쉼표, `{값:.2f}`는 소수 둘째 자리까지 표시합니다. 중괄호 안에서 바로 계산도 됩니다.

```python
f"{1234567:,}"      # '1,234,567'
f"{3.14159:.2f}"    # '3.14'
```""",
        "title": "금액 서식 출력",
        "level": "중",
        "prompt": '- `item = "노트북"`, `price = 1234500`, `qty = 3`입니다.\n- `"노트북 3개: 3,703,500원"` 형태의 문자열을 `receipt`에 만드세요.\n- 합계는 `price * qty`이고 천 단위 쉼표 서식을 쓰세요. (빈칸 1개)',
        "stub": 'item = "노트북"\nprice = 1234500\nqty = 3\nreceipt = f"{item} {qty}개: {price * qty:____}원"\n',
        "solution": 'item = "노트북"\nprice = 1234500\nqty = 3\nreceipt = f"{item} {qty}개: {price * qty:,}원"\n',
        "check": 'check("receipt", receipt, "노트북 3개: 3,703,500원")\n',
        "explain": "`:` 뒤에 서식 문자를 씁니다. `,`는 천 단위 구분 쉼표입니다.",
        "hints": [
            "콜론(`:`) 뒤에 천 단위 구분 기호 한 글자를 넣으면 됩니다.",
            "빈칸에는 쉼표 `,` 하나만 쓰세요.",
        ],
    },
    {
        "concept": """\
---
## 🔹 뒤집기와 비교
`문자열[::-1]`은 문자열을 뒤집습니다. `isalpha()`는 알파벳 글자인지 알려줍니다.

```python
"abc"[::-1]       # 'cba'
"a".isalpha()     # True,  "!".isalpha()  # False
```""",
        "title": "회문(앞뒤가 같은 문장) 판별",
        "level": "상",
        "prompt": '- 공백·대소문자·기호를 무시하고 **알파벳만** 비교해 앞뒤로 읽어도 같으면 회문입니다.\n- `s1 = "A man, a plan, a canal: Panama"`와 `s2 = "Python"`의 회문 여부를 각각 `result1`, `result2`(True/False)에 저장하세요. (처음부터 직접 작성)',
        "stub": 's1 = "A man, a plan, a canal: Panama"\ns2 = "Python"\nresult1 = None  # 여기에 작성\nresult2 = None  # 여기에 작성\n',
        "solution": (
            's1 = "A man, a plan, a canal: Panama"\ns2 = "Python"\n\n'
            'def normalize(s):\n    return "".join(ch.lower() for ch in s if ch.isalpha())\n\n'
            'n1, n2 = normalize(s1), normalize(s2)\nresult1 = n1 == n1[::-1]\nresult2 = n2 == n2[::-1]\n'
        ),
        "check": 'check("result1", result1, True)\ncheck("result2", result2, False)\n',
        "explain": "먼저 알파벳만 소문자로 모은 뒤 `[::-1]`(뒤집기)과 비교합니다. 함수는 5회차에서 자세히 다룹니다.",
        "hints": [
            "비교하기 전에 알파벳만 골라 소문자로 통일한 문자열이 필요합니다. `\"\".join(ch.lower() for ch in s if ch.isalpha())`를 떠올려 보세요.",
            "정리한 문자열을 `t`라 하면 `t == t[::-1]`이 회문 여부입니다. 두 문장에 같은 방식을 적용하세요.",
        ],
    },
]
