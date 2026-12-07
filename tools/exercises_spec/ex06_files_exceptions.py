SLUG = "06_files_exceptions"
TITLE = "6회차. 파일 입출력과 예외 처리"
INTRO = """\
**목표:** 텍스트·JSON·CSV 파일을 읽고 쓰고, `try`/`except`로 오류를 다룹니다.
**참고:** 이 회차의 문제는 내 PC의 파일에 의존하지 않습니다. 매번 임시 폴더(`tempfile`)에 파일을 만들어서 연습합니다.
**진행 방식 (DataCamp 스타일):**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. 코드 셀의 `____` 빈칸을 채워 완성합니다. (상 난이도는 처음부터 직접 작성)
3. 바로 아래 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 계속 틀리면 힌트가 더 구체적이 됩니다.

**예상 시간:** 45분"""

_SETUP = "from pathlib import Path\nimport tempfile\n\nfolder = Path(tempfile.mkdtemp())\npath = folder / \"{name}\"\n"

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 텍스트 파일 읽기·쓰기 (`pathlib`)
`Path.write_text(내용, encoding="utf-8")`로 쓰고 `Path.read_text(encoding="utf-8")`로 읽습니다. 한글이 깨지지 않도록 `encoding`을 꼭 지정하세요. `splitlines()`는 줄 단위 리스트를 만듭니다.

```python
p.write_text("a\\nb\\n", encoding="utf-8")
p.read_text(encoding="utf-8").splitlines()    # ['a', 'b']
```""",
        "title": "파일에 쓰고 줄 단위로 읽기",
        "level": "하",
        "prompt": "- 임시 파일 `path`에 두 줄이 이미 쓰여 있습니다.\n- 파일 전체를 읽어 `text`에 저장하세요. (빈칸 1개: 인코딩)\n- `text`를 줄 단위 리스트로 바꿔 `lines`에 저장하세요. (빈칸 1개)",
        "stub": _SETUP.format(name="memo.txt") + 'path.write_text("안녕\\n파이썬\\n", encoding="utf-8")\n\ntext = path.read_text(encoding="____")\nlines = text.____()\n',
        "solution": _SETUP.format(name="memo.txt") + 'path.write_text("안녕\\n파이썬\\n", encoding="utf-8")\n\ntext = path.read_text(encoding="utf-8")\nlines = text.splitlines()\n',
        "check": 'check("text", text, "안녕\\n파이썬\\n")\ncheck("lines", lines, ["안녕", "파이썬"])\n',
        "explain": "읽을 때도 쓸 때와 같은 `utf-8`을 지정해야 한글이 깨지지 않습니다. `splitlines()`는 줄바꿈을 기준으로 나눕니다.",
        "hints": [
            "한글을 담는 가장 널리 쓰는 인코딩 이름과, 줄 단위로 쪼개는 문자열 메서드를 떠올려 보세요.",
            "빈칸은 차례로 `utf-8`, `splitlines`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 `with open(...)`
`with open(경로, 모드) as f:` 블록이 끝나면 파일이 자동으로 닫힙니다. 모드: `"r"` 읽기(기본) · `"w"` 쓰기(덮어쓰기) · `"a"` 이어쓰기. `f.readlines()`는 모든 줄을 리스트로 읽습니다.

```python
with open(p, "w", encoding="utf-8") as f:
    f.write("x\\n")
```""",
        "title": "with open으로 줄 수 세기",
        "level": "하",
        "prompt": "- `with open`으로 `path`에 세 줄을 쓰세요. (빈칸 1개: 쓰기 모드)\n- 다시 열어 줄 수를 `line_count`에 저장하세요. (빈칸 1개: 모든 줄을 리스트로 읽는 메서드)",
        "stub": _SETUP.format(name="lines.txt") + 'with open(path, "____", encoding="utf-8") as f:\n    f.write("a\\nb\\nc\\n")\n\nwith open(path, encoding="utf-8") as f:\n    line_count = len(f.____())\n',
        "solution": _SETUP.format(name="lines.txt") + 'with open(path, "w", encoding="utf-8") as f:\n    f.write("a\\nb\\nc\\n")\n\nwith open(path, encoding="utf-8") as f:\n    line_count = len(f.readlines())\n',
        "check": 'check("line_count", line_count, 3)\n',
        "explain": "`\"w\"`는 파일을 새로 쓰고, `readlines()`는 각 줄을 원소로 하는 리스트를 돌려줍니다.",
        "hints": [
            "쓰기는 write의 첫 글자, 모든 줄을 읽는 메서드는 read와 lines를 합친 이름입니다.",
            "빈칸은 차례로 `w`, `readlines`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 읽은 줄을 숫자로 바꿔 집계
파일에서 읽은 값은 모두 **문자열**입니다. 계산하려면 `int()`로 바꿔야 합니다. 리스트 컴프리헨션 `[식 for 변수 in 리스트]`로 한 번에 변환할 수 있습니다.

```python
[int(s) for s in ["1", "2"]]    # [1, 2]
```""",
        "title": "줄을 숫자로 바꿔 합계 구하기",
        "level": "중",
        "prompt": "- `path`에 숫자가 한 줄에 하나씩 적혀 있습니다.\n- 줄 리스트 `lines`의 각 줄(`line`)을 정수로 바꿔 `numbers`에 저장하세요. (빈칸 1개)\n- `numbers`의 합계를 `total`에 저장하세요. (빈칸 1개)",
        "stub": _SETUP.format(name="nums.txt") + 'path.write_text("10\\n20\\n30\\n", encoding="utf-8")\n\nlines = path.read_text(encoding="utf-8").splitlines()\nnumbers = [int(____) for line in lines]\ntotal = ____(numbers)\n',
        "solution": _SETUP.format(name="nums.txt") + 'path.write_text("10\\n20\\n30\\n", encoding="utf-8")\n\nlines = path.read_text(encoding="utf-8").splitlines()\nnumbers = [int(line) for line in lines]\ntotal = sum(numbers)\n',
        "check": 'check("numbers", numbers, [10, 20, 30])\ncheck("total", total, 60)\n',
        "explain": "파일에서 읽은 `\"10\"`은 문자열이라 `int()`로 바꿔야 더할 수 있습니다.",
        "hints": [
            "`int()` 안에는 `for line in lines`에서 꺼낸 변수를 넣습니다. 합계를 구하는 내장 함수는?",
            "빈칸은 차례로 `line`, `sum`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 예외 처리 `try` / `except`
오류가 날 수 있는 코드를 `try`에 두고, 오류 종류별 대응을 `except 오류이름:`에 씁니다. 숫자로 바꿀 수 없는 문자열에 `int()`를 쓰면 `ValueError`가 납니다.

```python
try:
    n = int("abc")
except ValueError:
    n = 0
```""",
        "title": "안전하게 정수로 바꾸기",
        "level": "중",
        "prompt": "- `to_int(text)`는 정수로 바꿀 수 있으면 그 정수를, 바꿀 수 없으면 `-1`을 돌려줍니다.\n- `except` 뒤에 올 오류 이름을 완성하세요. (빈칸 1개)",
        "stub": 'def to_int(text):\n    try:\n        return int(text)\n    except ____:\n        return -1\n\nresults = [to_int(t) for t in ["12", "abc", ""]]\n',
        "solution": 'def to_int(text):\n    try:\n        return int(text)\n    except ValueError:\n        return -1\n\nresults = [to_int(t) for t in ["12", "abc", ""]]\n',
        "check": 'check("results", results, [12, -1, -1])\n',
        "explain": "`int(\"abc\")`와 `int(\"\")`는 모두 `ValueError`를 일으킵니다. `try`에서 오류가 나면 `except` 블록이 실행됩니다.",
        "hints": [
            "숫자 모양이 아닌 문자열을 `int()`에 넣으면 어떤 이름의 오류가 날까요? 오류 메시지의 맨 앞 단어를 떠올려 보세요.",
            "빈칸에는 `ValueError`를 쓰세요.",
        ],
    },
    {
        "concept": """\
---
## 🔹 JSON 파일
`json.dumps(딕셔너리)`는 딕셔너리를 JSON 문자열로, `json.loads(문자열)`은 JSON 문자열을 딕셔너리로 바꿉니다. 한글을 그대로 쓰려면 `ensure_ascii=False`를 줍니다.

```python
import json
s = json.dumps({"a": [1, 2]})
d = json.loads(s)       # {'a': [1, 2]}
```""",
        "title": "딕셔너리를 JSON 파일로 저장하고 읽기",
        "level": "중",
        "prompt": "- `data`를 JSON 문자열로 바꿔 `path`에 저장하세요. (빈칸 1개)\n- 파일을 읽어 다시 딕셔너리로 바꿔 `loaded`에 저장하세요. (빈칸 1개)\n- `loaded`의 첫 번째 점수를 `first_score`에 저장하세요. (빈칸 1개: 인덱스)",
        "stub": _SETUP.format(name="data.json") + 'import json\n\ndata = {"name": "하늘", "scores": [90, 85]}\npath.write_text(json.____(data, ensure_ascii=False), encoding="utf-8")\n\nloaded = json.____(path.read_text(encoding="utf-8"))\nfirst_score = loaded["scores"][____]\n',
        "solution": _SETUP.format(name="data.json") + 'import json\n\ndata = {"name": "하늘", "scores": [90, 85]}\npath.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")\n\nloaded = json.loads(path.read_text(encoding="utf-8"))\nfirst_score = loaded["scores"][0]\n',
        "check": 'check("loaded", loaded, {"name": "하늘", "scores": [90, 85]})\ncheck("first_score", first_score, 90)\n',
        "explain": "`dumps`는 객체 → 문자열, `loads`는 문자열 → 객체입니다. 리스트의 첫 번째 원소는 인덱스 0입니다.",
        "hints": [
            "쓸 때는 객체를 문자열로 '덤프(dump)', 읽을 때는 문자열을 불러와 '로드(load)'합니다. 문자열을 다루는 것은 끝에 s가 붙습니다.",
            "빈칸은 차례로 `dumps`, `loads`, `0`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 CSV 파일 `csv.DictReader`
`csv.DictReader(f)`는 첫 줄(헤더)을 키로 해서 각 행을 딕셔너리로 읽어 줍니다. 값은 모두 문자열이니 숫자는 `int()`로 바꿉니다.

```python
import csv
with open(p, encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        print(row["name"])
```""",
        "title": "CSV에서 품목별 수량 합계",
        "level": "중",
        "prompt": "- `path`의 CSV에서 품목(`name`)별 수량(`qty`) 합계를 딕셔너리 `totals`에 담으세요.\n- 행을 딕셔너리로 읽어 주는 `csv` 클래스를 완성하세요. (빈칸 1개)\n- 숫자로 바꿀 컬럼 이름을 완성하세요. (빈칸 1개)",
        "stub": _SETUP.format(name="sales.csv") + 'import csv\n\npath.write_text("name,qty\\napple,3\\nbanana,5\\napple,2\\n", encoding="utf-8")\n\ntotals = {}\nwith open(path, encoding="utf-8", newline="") as f:\n    for row in csv.____(f):\n        totals[row["name"]] = totals.get(row["name"], 0) + int(row["____"])\n',
        "solution": _SETUP.format(name="sales.csv") + 'import csv\n\npath.write_text("name,qty\\napple,3\\nbanana,5\\napple,2\\n", encoding="utf-8")\n\ntotals = {}\nwith open(path, encoding="utf-8", newline="") as f:\n    for row in csv.DictReader(f):\n        totals[row["name"]] = totals.get(row["name"], 0) + int(row["qty"])\n',
        "check": 'check("totals", totals, {"apple": 5, "banana": 5})\n',
        "explain": "`DictReader`가 각 행을 `{\"name\": ..., \"qty\": ...}` 딕셔너리로 읽어 줍니다. 수량은 문자열이라 `int()`로 바꿔 더했습니다.",
        "hints": [
            "'딕셔너리(Dict)로 읽는(Reader)' 클래스입니다. 두 번째 빈칸은 헤더에 있는 수량 컬럼 이름입니다.",
            "빈칸은 차례로 `DictReader`, `qty`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 반복 + 예외 처리로 지저분한 파일 다루기
현실의 파일에는 숫자가 아닌 줄이 섞여 있기도 합니다. 줄마다 `try`/`except`로 변환을 시도하고, 실패한 줄 수를 세 두면 안전하게 집계할 수 있습니다.

```python
ok, bad = 0, 0
for s in ["1", "x"]:
    try:
        ok += int(s)
    except ValueError:
        bad += 1
```""",
        "title": "섞여 있는 줄 걸러서 합계 구하기",
        "level": "상",
        "prompt": "- `path`의 각 줄 중 정수로 바꿀 수 있는 줄만 더해 `total`에 저장하세요. (처음부터 직접 작성)\n- 정수로 바꿀 수 없는 줄(빈 줄 포함)의 개수를 `bad`에 저장하세요.\n- 파일 읽기는 `encoding=\"utf-8\"`로 하세요.",
        "stub": _SETUP.format(name="messy.txt") + 'path.write_text("5\\nabc\\n10\\n\\n7x\\n20\\n", encoding="utf-8")\n\ntotal = None  # 여기에 작성\nbad = None    # 여기에 작성\n',
        "solution": _SETUP.format(name="messy.txt") + 'path.write_text("5\\nabc\\n10\\n\\n7x\\n20\\n", encoding="utf-8")\n\ntotal = 0\nbad = 0\nfor line in path.read_text(encoding="utf-8").splitlines():\n    try:\n        total += int(line)\n    except ValueError:\n        bad += 1\n',
        "check": 'check("total", total, 35)\ncheck("bad", bad, 3)\n',
        "explain": "`5 + 10 + 20 = 35`이고, 변환에 실패한 줄은 `abc`, 빈 줄, `7x`로 3개입니다. `try`에서 오류가 나면 `total`은 더해지지 않습니다.",
        "hints": [
            "`total = 0`, `bad = 0`으로 시작해서 줄마다 `try: total += int(line)` / `except ValueError: bad += 1` 구조를 만드세요.",
            "줄 리스트는 `path.read_text(encoding=\"utf-8\").splitlines()`이고, 빈 줄(`\"\"`)도 `int(\"\")`에서 `ValueError`가 납니다.",
        ],
    },
]
