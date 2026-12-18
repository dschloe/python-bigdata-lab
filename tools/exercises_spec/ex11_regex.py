SLUG = "11_regex"
TITLE = "11회차. 정규식"
INTRO = """\
**목표:** `re` 모듈로 문자열 속 패턴을 찾고(`search`·`findall`), 바꾸고(`sub`), 나누고(`split`), 형식이 맞는지 검사(`fullmatch`)합니다. 문자 클래스·수량자·그룹을 읽고 쓸 수 있게 됩니다.
**데이터 안내:** 이 회차의 전화번호·이메일은 모두 지어낸 예시입니다. 이메일 도메인은 예시용으로 예약된 `example.com`, `example.org`만 씁니다.
**진행 방식 (DataCamp 스타일):**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. 코드 셀의 `____` 빈칸을 채워 완성합니다. (상 난이도는 처음부터 직접 작성)
3. 바로 아래 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 계속 틀리면 힌트가 더 구체적이 됩니다.

**예상 시간:** 50분"""

PROBLEMS = [
    {
        "concept": r"""---
## 🔹 `re.search`와 매치 객체
정규식은 "이런 모양의 글자"를 설명하는 작은 언어입니다. `\d`는 숫자 한 글자, `+`는 "바로 앞이 한 번 이상"이라는 뜻이라 `\d+`는 "숫자가 하나 이상 이어진 덩어리"입니다. 패턴은 백슬래시가 그대로 전달되도록 `r"..."`(raw 문자열)로 씁니다.

`re.search(패턴, 문자열)`은 **처음 찾은 한 곳**을 매치 객체로 돌려주고, 못 찾으면 `None`을 돌려줍니다. 찾은 글자는 `.group()`으로 꺼냅니다.

```python
import re
m = re.search(r"\d+", "3층 회의실")
m.group()    # '3'
```""",
        "title": "주문번호에서 숫자 찾기",
        "level": "하",
        "prompt": "- `text`에서 처음 나오는 숫자 덩어리를 찾아 매치 객체 `m`에 저장하세요. (빈칸 1개: 함수 이름)\n- 찾은 글자를 꺼내 `order_no`에 저장하세요. (빈칸 1개: 메서드 이름)",
        "stub": 'import re\n\ntext = "주문 A-2041 배송 시작, 예상 2일"\nm = re.____(r"\\d+", text)\norder_no = m.____()\n',
        "solution": 'import re\n\ntext = "주문 A-2041 배송 시작, 예상 2일"\nm = re.search(r"\\d+", text)\norder_no = m.group()\n',
        "check": 'check("order_no", order_no, "2041")\n',
        "explain": "`search`는 앞에서부터 훑다가 처음 맞는 `2041`에서 멈춥니다. 뒤의 `2`는 찾지 않습니다. 결과는 숫자가 아니라 **문자열** `\"2041\"`이라는 점도 기억하세요.",
        "hints": [
            "처음 한 곳을 찾는 `re` 함수, 그리고 매치 객체에서 찾은 글자를 꺼내는 메서드입니다.",
            "빈칸은 차례로 `search`, `group`입니다.",
        ],
    },
    {
        "concept": r"""---
## 🔹 `re.findall` — 전부 찾기
`re.findall(패턴, 문자열)`은 맞는 부분을 **모두** 찾아 문자열 리스트로 돌려줍니다. 찾은 것은 문자열이므로 계산하려면 `int()`로 바꿔야 합니다.

```python
re.findall(r"\d+", "1반 23명, 2반 25명")    # ['1', '23', '2', '25']
```""",
        "title": "장보기 메모의 개수 합계",
        "level": "하",
        "prompt": "- `memo`에 나온 숫자를 모두 찾아 리스트 `found`에 저장하세요. (빈칸 1개)\n- 그 숫자들을 정수로 바꿔 더한 값을 `total`에 저장하세요. (빈칸 1개)",
        "stub": 'import re\n\nmemo = "사과 3개, 달걀 12개, 우유 2개, 두부 1모"\nfound = re.____(r"\\d+", memo)\ntotal = sum(____(x) for x in found)\n',
        "solution": 'import re\n\nmemo = "사과 3개, 달걀 12개, 우유 2개, 두부 1모"\nfound = re.findall(r"\\d+", memo)\ntotal = sum(int(x) for x in found)\n',
        "check": 'check("found", found, ["3", "12", "2", "1"])\ncheck("total", total, 18)\n',
        "explain": "`\\d+`는 여러 자리 숫자를 한 덩어리로 잡으므로 `12`가 `1`, `2`로 쪼개지지 않습니다. 찾은 값은 문자열이라 `int`로 바꿔 더해야 3 + 12 + 2 + 1 = 18이 됩니다.",
        "hints": [
            "'모두 찾기'에 해당하는 `re` 함수와, 문자열을 정수로 바꾸는 내장 함수를 떠올려 보세요.",
            "빈칸은 차례로 `findall`, `int`입니다.",
        ],
    },
    {
        "concept": r"""---
## 🔹 수량자 `{n}`과 `re.fullmatch` — 형식 검사
`\d{4}`는 "숫자가 정확히 4개"입니다. `{2,3}`처럼 쓰면 2개 이상 3개 이하입니다.

| 기호 | 뜻 |
|---|---|
| `\d` | 숫자 한 글자 |
| `+` / `*` / `?` | 1번 이상 / 0번 이상 / 0 또는 1번 |
| `{n}` / `{m,n}` | 정확히 n번 / m~n번 |

형식 검사에서는 `search`가 아니라 `re.fullmatch`를 씁니다. `search`는 **일부분만** 맞아도 찾았다고 하지만, `fullmatch`는 **문자열 전체**가 패턴과 같아야 합니다.

```python
re.search(r"\d{3}", "12345")      # 일부 '123'을 찾음
re.fullmatch(r"\d{3}", "12345")   # None (전체가 세 자리가 아님)
```""",
        "title": "휴대전화 번호 형식 검사",
        "level": "중",
        "prompt": "- 휴대전화 번호 형식은 `010-숫자4개-숫자4개`입니다. 패턴의 수량자를 채우세요. (빈칸 2개)\n- `ok`에는 형식에 맞는 번호만 남습니다. (이미 작성됨, 번호는 모두 지어낸 것)",
        "stub": 'import re\n\nphones = ["010-0000-0001", "010-000-0002", "011-0000-0003", "010-0000-00045", "010-0000-0006"]\npattern = r"010-\\d{____}-\\d{____}"\nok = [p for p in phones if re.fullmatch(pattern, p)]\n',
        "solution": 'import re\n\nphones = ["010-0000-0001", "010-000-0002", "011-0000-0003", "010-0000-00045", "010-0000-0006"]\npattern = r"010-\\d{4}-\\d{4}"\nok = [p for p in phones if re.fullmatch(pattern, p)]\n',
        "check": 'check("ok", ok, ["010-0000-0001", "010-0000-0006"])\n',
        "explain": "가운데가 세 자리인 번호, 011로 시작하는 번호, 끝이 다섯 자리인 번호가 빠집니다. 끝이 다섯 자리인 `010-0000-00045`는 `search`였다면 앞부분이 맞아 통과했을 것입니다. 전체를 검사하는 `fullmatch`라서 걸러집니다.",
        "hints": [
            "가운데와 끝 부분은 각각 숫자가 몇 개여야 하나요? 중괄호 안에는 개수를 씁니다.",
            "빈칸은 둘 다 `4`입니다.",
        ],
    },
    {
        "concept": r"""---
## 🔹 문자 클래스 `[ ]`와 `re.split`
대괄호는 "이 중 아무 글자 하나"입니다. `[,;/]`는 쉼표·세미콜론·빗금 중 하나, `[a-z]`는 소문자 하나, `\s`는 공백 한 글자입니다. 대괄호 안 맨 앞에 `^`를 쓰면 "이것들 **말고**"가 됩니다.

`re.split(패턴, 문자열)`은 패턴이 맞는 곳마다 잘라 리스트로 돌려줍니다. 구분 기호가 섞여 있어 `str.split`으로는 한 번에 못 자를 때 씁니다.

```python
re.split(r"[-.]", "2026-12.25")    # ['2026', '12', '25']
```""",
        "title": "제각각인 구분 기호로 자르기",
        "level": "중",
        "prompt": "- `raw`는 쉼표, 세미콜론, 빗금(`/`)으로 뒤죽박죽 구분된 과목 목록이고, 구분 기호 앞뒤에 공백이 있을 수도 있습니다.\n- 패턴이 맞는 곳마다 잘라 `subjects`에 저장하세요. (빈칸 1개: 함수 이름)\n- 구분 기호 세 가지를 문자 클래스 안에 채우세요. (빈칸 1개)",
        "stub": 'import re\n\nraw = "국어, 수학;영어 /과학,  사회"\nsubjects = re.____(r"\\s*[____]\\s*", raw)\n',
        "solution": 'import re\n\nraw = "국어, 수학;영어 /과학,  사회"\nsubjects = re.split(r"\\s*[,;/]\\s*", raw)\n',
        "check": 'check("subjects", subjects, ["국어", "수학", "영어", "과학", "사회"])\n',
        "explain": "`[,;/]`가 세 구분 기호 중 하나를 잡고, 앞뒤의 `\\s*`가 0개 이상의 공백을 함께 잡아서 잘린 조각에 공백이 남지 않습니다. `\\s*`를 빼면 `\"영어 \"`처럼 끝에 공백이 붙은 조각이 생깁니다.",
        "hints": [
            "함수는 '나누기'를 뜻하는 `re` 함수예요. 대괄호 안에는 구분 기호 세 글자를 붙여 씁니다.",
            "빈칸은 차례로 `split`, `,;/`입니다.",
        ],
    },
    {
        "concept": r"""---
## 🔹 그룹 `( )` — 부분만 꺼내기
패턴의 일부를 소괄호로 감싸면 **그룹**이 되어, 매치 객체에서 `.group(1)`, `.group(2)`처럼 따로 꺼낼 수 있습니다. `.group(0)`(또는 `.group()`)은 전체입니다. `\w`는 글자·숫자·밑줄 한 글자이고, 점(`.`)은 정규식에서 "아무 글자"라는 뜻이라 진짜 점은 `\.`으로 씁니다. 대괄호 안에서는 점이 그냥 점입니다. (파이썬의 `\w`는 한글도 포함합니다. 그래서 예문에서 이메일 뒤에 한 칸을 띄웠습니다.)

```python
m = re.search(r"(\d+)시 (\d+)분", "출발 9시 40분")
m.group(1), m.group(2)    # ('9', '40')
```""",
        "title": "이메일에서 아이디와 도메인 나누기",
        "level": "중",
        "prompt": "- 패턴의 첫 그룹은 `@` 앞(아이디), 둘째 그룹은 `@` 뒤(도메인)입니다.\n- 아이디를 `user`에, 도메인을 `domain`에 저장하세요. (빈칸 2개: 그룹 번호)",
        "stub": 'import re\n\nline = "문의: study_kim.01@example.org 로 보내 주세요"\nm = re.search(r"([\\w.]+)@([\\w.]+\\.[a-z]+)", line)\nuser = m.group(____)\ndomain = m.group(____)\n',
        "solution": 'import re\n\nline = "문의: study_kim.01@example.org 로 보내 주세요"\nm = re.search(r"([\\w.]+)@([\\w.]+\\.[a-z]+)", line)\nuser = m.group(1)\ndomain = m.group(2)\n',
        "check": 'check("user", user, "study_kim.01")\ncheck("domain", domain, "example.org")\n',
        "explain": "그룹 번호는 여는 괄호가 나온 순서대로 1, 2, …입니다. `[\\w.]+`는 글자·숫자·밑줄·점이 이어진 덩어리라 `study_kim.01`을 통째로 잡고, 뒤의 그룹은 `example.org`를 잡습니다.",
        "hints": [
            "그룹 번호는 왼쪽에서부터 여는 괄호 순서대로 셉니다. 0번은 전체예요.",
            "빈칸은 차례로 `1`, `2`입니다.",
        ],
    },
    {
        "concept": r"""---
## 🔹 `re.sub`와 그룹 되돌려 쓰기
`re.sub(패턴, 바꿀 문자열, 원래 문자열)`은 맞는 곳을 모두 바꿉니다. 바꿀 문자열 안에서 `\1`, `\2`는 "1번·2번 그룹이 잡은 글자 그대로"라는 뜻이라, 일부만 남기고 일부만 가릴 수 있습니다.

```python
re.sub(r"(\d{4})-(\d{2})-(\d{2})", r"\3/\2/\1", "2026-12-25")    # '25/12/2026'
```""",
        "title": "전화번호 가운데 가리기",
        "level": "상",
        "prompt": "- `notice` 속 전화번호의 가운데 네 자리를 `****`로 가리고, 앞 세 자리와 끝 네 자리는 남기세요.\n- 바꿀 문자열을 완성하세요. (빈칸 2개: 그룹 되돌려 쓰기)",
        "stub": 'import re\n\nnotice = "담당 A: 010-0000-1234, 담당 B: 010-0000-5678"\nmasked = re.sub(r"(\\d{3})-\\d{4}-(\\d{4})", r"____-****-____", notice)\n',
        "solution": 'import re\n\nnotice = "담당 A: 010-0000-1234, 담당 B: 010-0000-5678"\nmasked = re.sub(r"(\\d{3})-\\d{4}-(\\d{4})", r"\\1-****-\\2", notice)\n',
        "check": 'check("masked", masked, "담당 A: 010-****-1234, 담당 B: 010-****-5678")\n',
        "explain": "앞 세 자리와 끝 네 자리만 그룹으로 감쌌고, 가운데 `\\d{4}`는 그룹이 아니어서 결과에 남지 않습니다. 바꿀 문자열 `r\"\\1-****-\\2\"`가 1번 그룹, 별표, 2번 그룹을 이어 붙입니다. `sub`는 맞는 곳을 **모두** 바꾸므로 두 번호가 한꺼번에 가려집니다. 바꿀 문자열도 `r`을 붙인 raw 문자열이어야 `\\1`이 그대로 전달됩니다.",
        "hints": [
            "바꿀 문자열 안에서 그룹을 다시 쓰려면 백슬래시 뒤에 그룹 번호를 붙입니다. 패턴에서 괄호로 감싼 곳은 몇 개인가요?",
            "빈칸은 차례로 `\\1`, `\\2`입니다. 즉 `r\"\\1-****-\\2\"`",
        ],
    },
    {
        "concept": r"""---
## 🔹 종합: 형식 검사 + 그룹으로 집계
실무에서는 "형식이 맞는 것만 남기고 → 필요한 부분을 꺼내 → 모은다"를 한 번에 합니다. `fullmatch`도 매치 객체를 돌려주므로 그룹을 쓸 수 있습니다.

```python
m = re.fullmatch(r"([a-z]+)-(\d+)", "room-12")
m.group(2) if m else None    # '12'
```""",
        "title": "가입 신청서 이메일 정리",
        "level": "상",
        "prompt": '- `signups`에서 형식이 맞는 이메일만 원래 순서대로 `valid`에 담으세요. (처음부터 직접 작성)\n- 맞는 형식: `@` 앞에 글자·숫자·밑줄·점이 1개 이상, `@` 뒤에 `영문/숫자/하이픈 1개 이상` + `.` + `영문 소문자 2개 이상`, 그리고 문자열 전체가 이 형식이어야 합니다.\n- `valid`에 있는 이메일의 도메인(`@` 뒤)을 중복 없이 정렬한 리스트 `domains`도 만드세요.',
        "stub": 'import re\n\nsignups = [\n    "mina_01@example.com",\n    "jun.park@example.org",\n    "bad@",\n    "@example.com",\n    "sora@example.com",\n    "ha neul@example.com",\n    "no-at-sign.example.com",\n    "two@@example.com",\n    "lee@example.c",\n    "kim@example.com!",\n]\n\nvalid = None    # 여기에 작성\ndomains = None  # 여기에 작성\n',
        "solution": 'import re\n\nsignups = [\n    "mina_01@example.com",\n    "jun.park@example.org",\n    "bad@",\n    "@example.com",\n    "sora@example.com",\n    "ha neul@example.com",\n    "no-at-sign.example.com",\n    "two@@example.com",\n    "lee@example.c",\n    "kim@example.com!",\n]\n\nEMAIL = r"([\\w.]+)@([A-Za-z0-9-]+\\.[a-z]{2,})"\nvalid = [s for s in signups if re.fullmatch(EMAIL, s)]\ndomains = sorted({re.fullmatch(EMAIL, s).group(2) for s in valid})\n',
        "check": 'check("valid", valid, ["mina_01@example.com", "jun.park@example.org", "sora@example.com"])\ncheck("domains", domains, ["example.com", "example.org"])\n',
        "explain": "패턴 `([\\w.]+)@([A-Za-z0-9-]+\\.[a-z]{2,})`를 `fullmatch`로 검사하면 `@`가 없거나(`no-at-sign…`), 앞이 비었거나(`@example.com`), 뒤가 비었거나(`bad@`), `@`가 두 개거나(`two@@…`), 끝이 한 글자(`lee@example.c`)인 경우, 아이디에 공백이 있거나(`ha neul@…`) 끝에 다른 글자가 붙은(`kim@example.com!`) 경우가 모두 걸러집니다. 마지막 두 개는 `re.search`로 검사하면 문자열 **일부**(`neul@example.com`, `kim@example.com`)가 맞아서 통과해 버리고, `[^@]+`처럼 느슨한 패턴을 쓰면 공백도 받아들입니다. 그래서 `fullmatch`와 정확한 글자 범위가 함께 필요합니다. 도메인은 2번 그룹이고, 집합으로 중복을 없앤 뒤 `sorted`로 순서를 정해야 채점이 항상 같게 나옵니다.",
        "hints": [
            "패턴을 `([\\w.]+)@(…)`처럼 두 그룹으로 만들고 `re.fullmatch`로 검사하세요. 도메인 쪽은 `[A-Za-z0-9-]+\\.[a-z]{2,}`입니다. 도메인 모으기는 집합 컴프리헨션 + `sorted`.",
            '`EMAIL = r"([\\w.]+)@([A-Za-z0-9-]+\\.[a-z]{2,})"`, `valid = [s for s in signups if re.fullmatch(EMAIL, s)]`, `domains = sorted({re.fullmatch(EMAIL, s).group(2) for s in valid})`',
        ],
    },
]
