SLUG = "01_variables"
TITLE = "1회차. 변수·자료형·입출력"
INTRO = """\
**목표:** 변수 할당, 기본 자료형, 형변환, f-string을 익힙니다.
**진행 방식 (DataCamp 스타일):**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. 코드 셀의 `____` 빈칸을 채워 완성합니다. (상 난이도는 처음부터 직접 작성)
3. 바로 아래 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 계속 틀리면 힌트가 더 구체적이 됩니다.

**예상 시간:** 30분"""

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 변수와 값 교환
변수는 값에 붙이는 **이름표**입니다. 파이썬은 여러 값을 한 줄에 동시에 할당할 수 있어서, 두 변수의 값을 임시 변수 없이 맞바꿀 수 있습니다.

```python
x = 10
y = 20
x, y = y, x   # 이제 x는 20, y는 10
```""",
        "title": "두 변수의 값 바꾸기",
        "level": "하",
        "prompt": "- `a = 3`, `b = 7`이 있습니다.\n- 한 줄로 `a`와 `b`의 값을 서로 바꾸세요. (빈칸 2개)",
        "stub": "a = 3\nb = 7\na, b = ____, ____\n",
        "solution": "a = 3\nb = 7\na, b = b, a\n",
        "check": 'check("a", a, 7)\ncheck("b", b, 3)\n',
        "explain": "오른쪽 `b, a`가 먼저 계산된 뒤 왼쪽 `a, b`에 한꺼번에 담기므로 값이 교환됩니다.",
        "hints": [
            "오른쪽 빈칸에 들어갈 것은 변수 이름 두 개입니다. 지금 `a`가 가진 값은 `b`로, `b`의 값은 `a`로 가야 해요.",
            "`a, b = b, a`처럼 쓰세요. 위 개념 설명의 `x, y = y, x`와 같은 모양이에요.",
        ],
    },
    {
        "concept": """\
---
## 🔹 자료형 확인
파이썬의 기본 자료형은 정수 `int`, 실수 `float`, 문자열 `str`, 참거짓 `bool`, 값 없음 `NoneType` 등이 있습니다. `type()`으로 확인하고, `.__name__`을 붙이면 이름만 문자열로 얻습니다.

```python
type(5).__name__        # 'int'
type("hi").__name__     # 'str'
```""",
        "title": "자료형 확인",
        "level": "하",
        "prompt": "- `values` 리스트에는 여러 종류의 값이 들어 있습니다.\n- 각 값의 자료형 이름을 모은 리스트 `type_names`를 만드세요. (빈칸 1개: 반복할 대상)",
        "stub": 'values = [42, 3.14, "python", True, None]\ntype_names = [type(v).__name__ for v in ____]\n',
        "solution": 'values = [42, 3.14, "python", True, None]\ntype_names = [type(v).__name__ for v in values]\n',
        "check": 'check("type_names", type_names, ["int", "float", "str", "bool", "NoneType"])\n',
        "explain": "`for v in values`는 `values`의 원소를 하나씩 `v`에 꺼냅니다. 반복문은 4회차에서 자세히 배웁니다.",
        "hints": [
            "`for v in ____` 뒤에는 원소를 꺼낼 대상, 즉 값들이 들어 있는 변수가 옵니다.",
            "빈칸에는 `values`를 쓰세요.",
        ],
    },
    {
        "concept": """\
---
## 🔹 연산자와 반올림
`+` `-` `*` `/`(나눗셈) `//`(몫) `%`(나머지) `**`(거듭제곱). 소수점 자릿수는 `round(값, 자릿수)`로 맞춥니다.

```python
round(10 / 3, 2)   # 3.33
```""",
        "title": "평균 구하기",
        "level": "하",
        "prompt": "- 국어 88점, 영어 92점, 수학 79점입니다.\n- 세 과목의 평균을 소수 첫째 자리까지 반올림해 `avg`에 저장하세요. (빈칸 2개)",
        "stub": "korean, english, math = 88, 92, 79\navg = round((korean + english + ____) / ____, 1)\n",
        "solution": "korean, english, math = 88, 92, 79\navg = round((korean + english + math) / 3, 1)\n",
        "check": 'check("avg", avg, 86.3)\n',
        "explain": "합계 259를 3으로 나누면 86.333…이고 `round(x, 1)`로 86.3이 됩니다.",
        "hints": [
            "평균은 (세 점수의 합) ÷ (과목 수)입니다. 합에 빠진 과목은 무엇일까요?",
            "첫 번째 빈칸은 `math`, 두 번째 빈칸은 `3`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 공식을 코드로 옮기기
수학 공식은 **연산 순서**(괄호 → 곱셈·나눗셈 → 덧셈·뺄셈)를 그대로 지켜서 옮기면 됩니다.

```python
area = 3.14 * r ** 2
```""",
        "title": "섭씨를 화씨로",
        "level": "중",
        "prompt": "- 체온 `c = 36.5`(섭씨)를 화씨 `f`로 바꾸세요.\n- 공식: `F = C × 9 / 5 + 32`\n- 소수 첫째 자리까지 반올림하세요. (빈칸 3개)",
        "stub": "c = 36.5\nf = round(c * ____ / ____ + ____, 1)\n",
        "solution": "c = 36.5\nf = round(c * 9 / 5 + 32, 1)\n",
        "check": 'check("f", f, 97.7)\n',
        "explain": "36.5 × 9 / 5 + 32 = 97.7입니다. 곱셈·나눗셈을 먼저 하고 덧셈을 합니다.",
        "hints": [
            "공식 `C × 9 / 5 + 32`의 숫자를 순서대로 빈칸에 넣으면 됩니다.",
            "빈칸은 차례로 `9`, `5`, `32`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 f-string
문자열 앞에 `f`를 붙이면 `{변수}` 자리에 값이 끼워집니다.

```python
city = "서울"
print(f"{city}의 기온은 {20}도")   # 서울의 기온은 20도
```""",
        "title": "f-string으로 문장 만들기",
        "level": "중",
        "prompt": '- `name = "김하늘"`, `age = 27`이 있습니다.\n- f-string으로 `"김하늘님은 27세입니다."`를 `sentence`에 만드세요. (빈칸 2개)',
        "stub": 'name = "김하늘"\nage = 27\nsentence = f"{____}님은 {____}세입니다."\n',
        "solution": 'name = "김하늘"\nage = 27\nsentence = f"{name}님은 {age}세입니다."\n',
        "check": 'check("sentence", sentence, "김하늘님은 27세입니다.")\n',
        "explain": "중괄호 안에는 변수 이름을 씁니다. 따옴표를 붙이면 문자열 그대로 출력됩니다.",
        "hints": [
            "중괄호 안에 넣을 것은 값이 아니라 **변수 이름**입니다.",
            "첫 번째 빈칸은 `name`, 두 번째 빈칸은 `age`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 형변환
`int()`, `float()`, `str()`로 자료형을 바꿉니다. 단, 숫자가 아닌 문자가 섞인 문자열은 바로 바꿀 수 없어서 `replace(찾을것, 바꿀것)`으로 먼저 정리합니다.

```python
int("12")                    # 12
int("1,200".replace(",", ""))  # 1200
```""",
        "title": "쉼표가 있는 숫자 문자열 변환",
        "level": "중",
        "prompt": '- `price_text = "1,234,500"`의 쉼표를 지우고 정수로 바꿔 `price`에 저장하세요. (빈칸 1개)\n- `price`를 10% 할인한 금액(정수)을 `discounted`에 저장하세요. (빈칸 1개)',
        "stub": 'price_text = "1,234,500"\nprice = int(price_text.replace(",", ____))\ndiscounted = int(price * ____)\n',
        "solution": 'price_text = "1,234,500"\nprice = int(price_text.replace(",", ""))\ndiscounted = int(price * 0.9)\n',
        "check": 'check("price", price, 1234500)\ncheck("discounted", discounted, 1111050)\n',
        "explain": "`int(\"1,234\")`는 오류가 납니다. 쉼표를 빈 문자열 `\"\"`로 바꿔 지운 뒤 `int`로 변환하세요. 10% 할인은 90%를 곱합니다.",
        "hints": [
            "쉼표를 '없애려면' 무엇으로 바꿔야 할까요? 10% 할인이면 원가의 몇 %를 내는 걸까요?",
            "첫 번째 빈칸은 빈 문자열 `\"\"`, 두 번째 빈칸은 `0.9`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 몫(`//`)과 나머지(`%`)
시간·분·초처럼 단위를 나눌 때 씁니다.

```python
135 // 60   # 2  (몫)
135 % 60    # 15 (나머지)
```""",
        "title": "초를 시·분·초로",
        "level": "상",
        "prompt": "- `total_seconds = 3725`초를 시, 분, 초로 나누세요.\n- 결과를 각각 `hours`, `minutes`, `seconds`에 저장하세요. (처음부터 직접 작성)\n- 1시간 = 3600초, 1분 = 60초",
        "stub": "total_seconds = 3725\nhours = None    # 여기에 작성\nminutes = None  # 여기에 작성\nseconds = None  # 여기에 작성\n",
        "solution": "total_seconds = 3725\nhours = total_seconds // 3600\nminutes = (total_seconds % 3600) // 60\nseconds = total_seconds % 60\n",
        "check": 'check("hours", hours, 1)\ncheck("minutes", minutes, 2)\ncheck("seconds", seconds, 5)\n',
        "explain": "3725 = 1시간(3600) + 125초, 125초 = 2분 5초. 시간을 먼저 빼고 남은 초에서 분을 구하는 흐름이 핵심입니다.",
        "hints": [
            "시간은 `total_seconds`를 3600으로 나눈 몫입니다. 분을 구하려면 시간을 뺀 '남은 초'가 필요해요.",
            "`hours = total_seconds // 3600`, `minutes = (total_seconds % 3600) // 60`, `seconds = total_seconds % 60`",
        ],
    },
]
