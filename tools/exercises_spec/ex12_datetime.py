SLUG = "12_datetime"
TITLE = "12회차. 날짜와 시간"
INTRO = """\
**목표:** `datetime` 모듈의 `date`·`datetime`·`timedelta`로 날짜를 만들고, 더하고 빼고, 문자열과 오가며(`strftime`/`strptime`), 요일과 마감일을 계산합니다.
**날짜 안내:** 실제 프로그램에서는 `date.today()`로 오늘 날짜를 얻지만, 이 회차는 누가 언제 풀어도 채점 결과가 같도록 **날짜를 고정**해서 씁니다.
**진행 방식 (DataCamp 스타일):**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. 코드 셀의 `____` 빈칸을 채워 완성합니다. (상 난이도는 처음부터 직접 작성)
3. 바로 아래 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 계속 틀리면 힌트가 더 구체적이 됩니다.

**예상 시간:** 45분"""

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 `date` 만들기와 요일
`date(연, 월, 일)`로 날짜 하나를 만듭니다. `.year`, `.month`, `.day`로 각 부분을 읽고, `.weekday()`는 요일을 **숫자**로 돌려줍니다. 월요일이 0, 일요일이 6입니다.

```python
from datetime import date
d = date(2026, 1, 1)
d.weekday()    # 3 → 목요일
"월화수목금토일"[d.weekday()]    # '목'
```""",
        "title": "개학일은 무슨 요일?",
        "level": "하",
        "prompt": "- 2026년 3월 2일을 나타내는 `start`를 만드세요. (빈칸 1개: 클래스 이름)\n- `start`의 요일 번호를 `wd`에 저장하세요. (빈칸 1개: 메서드 이름)\n- `day_name`은 이미 작성되어 있습니다.",
        "stub": 'from datetime import date\n\nstart = ____(2026, 3, 2)\nwd = start.____()\nday_name = "월화수목금토일"[wd]\n',
        "solution": 'from datetime import date\n\nstart = date(2026, 3, 2)\nwd = start.weekday()\nday_name = "월화수목금토일"[wd]\n',
        "check": 'check("start", start, date(2026, 3, 2))\ncheck("wd", wd, 0)\ncheck("day_name", day_name, "월")\n',
        "explain": "`weekday()`가 0을 돌려주므로 2026년 3월 2일은 월요일입니다. 요일 번호를 문자열 `\"월화수목금토일\"`의 인덱스로 쓰면 한 줄로 한글 요일을 얻을 수 있습니다. (월요일을 1로 세는 `isoweekday()`도 있습니다)",
        "hints": [
            "날짜를 만드는 클래스는 맨 위에서 import한 이름이고, 요일 번호를 주는 메서드는 개념 설명에 있어요.",
            "빈칸은 차례로 `date`, `weekday`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 `timedelta` — 날짜 더하기·빼기
`timedelta`는 "기간"입니다. 날짜에 더하거나 빼면 새 날짜가 나옵니다. 달마다 일수가 다르고 윤년도 있지만, 이런 계산은 모두 `datetime`이 알아서 처리합니다.

```python
from datetime import date, timedelta
date(2026, 2, 25) + timedelta(days=7)    # date(2026, 3, 4)
date(2026, 1, 1) - timedelta(weeks=1)    # date(2025, 12, 25)
```""",
        "title": "개학 100일 뒤",
        "level": "하",
        "prompt": "- 1번의 `start`(2026-03-02)로부터 100일 뒤의 날짜를 `day100`에 저장하세요. (빈칸 2개)",
        "stub": "from datetime import date, timedelta\n\nstart = date(2026, 3, 2)\nday100 = start + ____(days=____)\n",
        "solution": "from datetime import date, timedelta\n\nstart = date(2026, 3, 2)\nday100 = start + timedelta(days=100)\n",
        "check": 'check("day100", day100, date(2026, 6, 10))\n',
        "explain": "3월 2일에서 3월 말까지 29일, 4월 30일, 5월 31일을 더하면 90일이고 남은 10일이 6월 10일입니다. 손으로 세면 틀리기 쉬운 계산을 `timedelta(days=100)` 한 번으로 끝냅니다.",
        "hints": [
            "기간을 나타내는 클래스 이름과, 더할 날 수를 넣으세요.",
            "빈칸은 차례로 `timedelta`, `100`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 두 날짜 사이의 일수
날짜에서 날짜를 빼면 `timedelta`가 나옵니다. 며칠인지는 `.days`로 읽습니다. 뒤 날짜에서 앞 날짜를 빼야 양수가 됩니다.

```python
gap = date(2026, 5, 5) - date(2026, 5, 1)
gap.days    # 4
```""",
        "title": "시험까지 남은 날",
        "level": "중",
        "prompt": "- 기준일 `base`(2026-03-02)부터 시험일 `exam`(2026-11-19)까지 남은 일수를 정수로 `left`에 저장하세요. (빈칸 2개)\n- `weeks`, `extra`는 남은 일수를 몇 주 며칠로 나눈 값입니다. (이미 작성됨)",
        "stub": "from datetime import date\n\nbase = date(2026, 3, 2)\nexam = date(2026, 11, 19)\nleft = (____ - ____).days\nweeks, extra = divmod(left, 7)\n",
        "solution": "from datetime import date\n\nbase = date(2026, 3, 2)\nexam = date(2026, 11, 19)\nleft = (exam - base).days\nweeks, extra = divmod(left, 7)\n",
        "check": 'check("left", left, 262)\ncheck("weeks, extra", (weeks, extra), (37, 3))\n',
        "explain": "`exam - base`는 `timedelta(days=262)`이고 `.days`로 정수 262를 꺼냅니다. 순서를 반대로 쓰면 -262가 됩니다. `divmod(262, 7)`은 (37, 3)이라 37주 3일이 남은 셈입니다.",
        "hints": [
            "남은 날이 양수가 되려면 나중 날짜에서 이른 날짜를 빼야 합니다.",
            "빈칸은 차례로 `exam`, `base`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 `strftime` — 날짜를 원하는 모양의 글자로
`날짜.strftime(형식)`은 날짜를 문자열로 바꿉니다. 형식 안의 `%` 코드가 실제 값으로 채워집니다. 이름이 헷갈리면 **f**ormat(글자로 **만들기**)로 기억하세요.

| 코드 | 뜻 | 예 |
|---|---|---|
| `%Y` | 네 자리 연도 | 2026 |
| `%m` | 두 자리 월 | 03 |
| `%d` | 두 자리 일 | 02 |
| `%H` / `%M` | 시(24시간) / 분 | 18 / 05 |

```python
date(2026, 7, 4).strftime("%Y/%m/%d")    # '2026/07/04'
date(2026, 7, 4).isoformat()             # '2026-07-04' (국제 표준 형식)
```""",
        "title": "날짜를 점 형식으로 쓰기",
        "level": "중",
        "prompt": '- `start`(2026-03-02)를 `"2026.03.02"` 모양의 문자열 `dotted`로 바꾸세요. (빈칸 2개: 메서드 이름, 월 코드)\n- 국제 표준 형식 문자열 `iso`는 이미 작성되어 있습니다.',
        "stub": 'from datetime import date\n\nstart = date(2026, 3, 2)\ndotted = start.____("%Y.____.%d")\niso = start.isoformat()\n',
        "solution": 'from datetime import date\n\nstart = date(2026, 3, 2)\ndotted = start.strftime("%Y.%m.%d")\niso = start.isoformat()\n',
        "check": 'check("dotted", dotted, "2026.03.02")\ncheck("iso", iso, "2026-03-02")\n',
        "explain": "`%m`은 월을 항상 두 자리(03)로, `%d`는 일을 두 자리(02)로 채웁니다. 소문자 `%m`(월)과 대문자 `%M`(분)을 헷갈리기 쉬우니 조심하세요.",
        "hints": [
            "날짜를 글자로 '만드는' 메서드는 `str` + `f`(format) + `time`입니다. 월 코드는 소문자예요.",
            "빈칸은 차례로 `strftime`, `%m`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 `strptime` — 글자를 날짜로, 그리고 시각 계산
반대로 `datetime.strptime(문자열, 형식)`은 글자를 읽어 `datetime`(날짜 + 시각)으로 만듭니다. **p**arse(읽어 **들이기**)로 기억하세요. 형식은 문자열 모양과 **똑같이** 써야 합니다. `datetime`에도 `timedelta(hours=…, minutes=…)`를 더할 수 있고, 자정을 넘기면 날짜도 바뀝니다.

```python
from datetime import datetime, timedelta
t = datetime.strptime("2026-05-01 09:30", "%Y-%m-%d %H:%M")
t + timedelta(minutes=45)    # datetime(2026, 5, 1, 10, 15)
```""",
        "title": "야간 열차 도착 시각",
        "level": "중",
        "prompt": '- 출발 시각 문자열 `depart_text`를 `datetime`으로 읽어 `depart`에 저장하세요. (빈칸 2개: 함수 이름, 시·분 형식)\n- 7시간 40분 걸리는 열차의 도착 시각 `arrive`와 도착 날짜 `arrive_day`는 이미 작성되어 있습니다.',
        "stub": 'from datetime import datetime, timedelta\n\ndepart_text = "2026/12/24 22:50"\ndepart = datetime.____(depart_text, "%Y/%m/%d ____")\narrive = depart + timedelta(hours=7, minutes=40)\narrive_day = arrive.date()\n',
        "solution": 'from datetime import datetime, timedelta\n\ndepart_text = "2026/12/24 22:50"\ndepart = datetime.strptime(depart_text, "%Y/%m/%d %H:%M")\narrive = depart + timedelta(hours=7, minutes=40)\narrive_day = arrive.date()\n',
        "check": 'check("depart", depart, datetime(2026, 12, 24, 22, 50))\ncheck("arrive", arrive, datetime(2026, 12, 25, 6, 30))\ncheck("arrive_day", arrive_day.isoformat(), "2026-12-25")\n',
        "explain": "형식 `\"%Y/%m/%d %H:%M\"`이 문자열의 빗금·공백·콜론까지 똑같이 맞아야 읽힙니다. 22시 50분에 7시간 40분을 더하면 자정을 넘겨 다음 날 6시 30분이 되고, 날짜도 25일로 저절로 바뀝니다. `.date()`는 시각을 떼고 날짜만 남깁니다.",
        "hints": [
            "글자를 '읽어 들이는' 함수는 `str` + `p`(parse) + `time`입니다. 시와 분 코드는 대문자 `%H`, `%M`이고 사이에 콜론이 있어요.",
            "빈칸은 차례로 `strptime`, `%H:%M`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 영업일(평일)만 세는 마감일
"5영업일 안에 처리"처럼 주말을 빼고 세야 할 때가 많습니다. 하루씩 앞으로 가면서 평일일 때만 남은 날 수를 줄이면 됩니다. 평일은 `weekday()`가 0~4(월~금)인 날입니다.

```python
d = date(2026, 12, 19)          # 토요일
d.weekday() < 5                 # False → 주말
```""",
        "title": "영업일 기준 마감일",
        "level": "상",
        "prompt": "- `add_business_days(start, n)`은 `start` 다음 날부터 세어 평일만 `n`일 지난 날짜를 돌려줍니다. (공휴일은 생각하지 않음)\n- 하루씩 넘기는 부분과 평일 조건을 완성하세요. (빈칸 2개)",
        "stub": "from datetime import date, timedelta\n\ndef add_business_days(start, n):\n    d = start\n    while n > 0:\n        d = d + timedelta(days=____)\n        if d.weekday() < ____:\n            n -= 1\n    return d\n\nrequest_day = date(2026, 12, 18)   # 금요일 접수\ndue = add_business_days(request_day, 4)\n",
        "solution": "from datetime import date, timedelta\n\ndef add_business_days(start, n):\n    d = start\n    while n > 0:\n        d = d + timedelta(days=1)\n        if d.weekday() < 5:\n            n -= 1\n    return d\n\nrequest_day = date(2026, 12, 18)   # 금요일 접수\ndue = add_business_days(request_day, 4)\n",
        "check": 'check("due", due, date(2026, 12, 24))\ncheck("월요일 접수 3영업일", add_business_days(date(2026, 3, 2), 3), date(2026, 3, 5))\ncheck("금요일 접수 1영업일(접수일은 세지 않음)", add_business_days(date(2026, 12, 18), 1), date(2026, 12, 21))\ncheck("토요일 접수 1영업일", add_business_days(date(2026, 12, 19), 1), date(2026, 12, 21))\n',
        "explain": "금요일(12/18)에 접수하면 토·일(19, 20일)은 건너뛰고 월 21, 화 22, 수 23, 목 24일을 세어 12월 24일이 마감입니다. `weekday() < 5`가 월~금만 참이 되는 조건입니다. 그냥 `timedelta(days=4)`를 더했다면 22일(화)이 나와 주말 이틀만큼 틀립니다.",
        "hints": [
            "하루씩 앞으로 가려면 며칠을 더해야 할까요? 평일은 요일 번호가 0~4이니, '몇보다 작다'로 쓸 수 있어요.",
            "빈칸은 차례로 `1`, `5`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 종합: 도서관 연체 계산
지금까지 배운 것을 묶으면 실생활 계산 하나가 완성됩니다. 문자열 날짜를 읽고(`strptime`), 기간을 더하고(`timedelta`), 두 날짜를 빼서(`.days`) 조건으로 거릅니다. `datetime.strptime(...).date()`로 시각 없이 날짜만 얻을 수 있습니다.

```python
datetime.strptime("2026-12-01", "%Y-%m-%d").date()    # date(2026, 12, 1)
```""",
        "title": "연체된 책과 연체 일수",
        "level": "상",
        "prompt": '- `loans`는 `(책 제목, 빌린 날 문자열)` 목록입니다. 대출 기간은 빌린 날로부터 14일이고, 반납 예정일 **당일까지는 연체가 아닙니다.**\n- 확인일 `check_day`(2026-12-20) 기준으로 연체된 책만 `{제목: 연체 일수}` 딕셔너리 `overdue`에 담으세요. (처음부터 직접 작성)\n- 연체 일수 = 확인일 − 반납 예정일 (일 단위)',
        "stub": 'from datetime import date, datetime, timedelta\n\nloans = [\n    ("파이썬 첫걸음", "2026-11-20"),\n    ("통계와 친해지기", "2026-12-01"),\n    ("여행 스케치", "2026-12-10"),\n    ("주말 요리 노트", "2026-12-06"),\n]\ncheck_day = date(2026, 12, 20)\nLOAN_DAYS = 14\n\noverdue = None  # 여기에 작성\n',
        "solution": 'from datetime import date, datetime, timedelta\n\nloans = [\n    ("파이썬 첫걸음", "2026-11-20"),\n    ("통계와 친해지기", "2026-12-01"),\n    ("여행 스케치", "2026-12-10"),\n    ("주말 요리 노트", "2026-12-06"),\n]\ncheck_day = date(2026, 12, 20)\nLOAN_DAYS = 14\n\noverdue = {}\nfor title, borrowed_text in loans:\n    borrowed = datetime.strptime(borrowed_text, "%Y-%m-%d").date()\n    due_day = borrowed + timedelta(days=LOAN_DAYS)\n    late = (check_day - due_day).days\n    if late > 0:\n        overdue[title] = late\n',
        "check": 'check("overdue", overdue, {"파이썬 첫걸음": 16, "통계와 친해지기": 5})\n',
        "explain": "반납 예정일은 차례로 12/4, 12/15, 12/24, 12/20입니다. 확인일 12/20에서 빼면 16, 5, -4, 0이고, 0은 '오늘이 반납일'이라 연체가 아니므로 `late > 0`인 두 권만 남습니다. 조건을 `>= 0`으로 쓰면 '주말 요리 노트'가 잘못 들어갑니다. 날짜 문자열은 `strptime`(또는 `date.fromisoformat`)으로 날짜로 바꾼 뒤 계산해야 합니다.",
        "hints": [
            "책마다 `strptime(...).date()`로 빌린 날을 만들고, `+ timedelta(days=LOAN_DAYS)`로 반납 예정일을 구한 뒤 `(check_day - 반납 예정일).days`를 계산하세요. 0일은 연체가 아니에요.",
            '`overdue = {}` 뒤에 `for title, t in loans:` 안에서 `due_day = datetime.strptime(t, "%Y-%m-%d").date() + timedelta(days=LOAN_DAYS)`, `late = (check_day - due_day).days`, `if late > 0: overdue[title] = late`',
        ],
    },
]
