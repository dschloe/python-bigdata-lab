SLUG = "tm01_cleaning"
TITLE = "1. 텍스트 다루기와 정제"
INTRO = """\
**목표:** 문자열을 소문자·공백·전각 문자 기준으로 정규화하고, 정규식으로 단어를 뽑아 세고, URL·이메일·숫자를 표시 토큰으로 바꾸고, 불용어와 문장 경계를 다룹니다. 표준 라이브러리(`re`, `unicodedata`, `collections`)만 씁니다.
**왜 정제부터 하나요?** 컴퓨터는 `Text`, `text`, `text,`를 서로 다른 세 단어로 셉니다. 세기 전에 같은 것을 같게 만들어 두는 일이 **정제(cleaning)** 이고, 이후 모든 분석(빈도, TF-IDF, 분류)의 품질이 여기서 정해집니다.
**진행 방식 (DataCamp 스타일):**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. 코드 셀의 `____` 빈칸을 채워 완성합니다. (상 난이도는 처음부터 직접 작성)
3. 바로 아래 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 계속 틀리면 힌트가 더 구체적이 됩니다.

**예상 시간:** 50분"""

PP_SOURCE = "Jane Austen, *Pride and Prejudice* (1813) 1장 첫머리. Project Gutenberg #1342, 미국 기준 퍼블릭 도메인"

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 정규화: 같은 것을 같게 만들기
**정규화(normalization)** 는 뜻이 같은데 모양만 다른 문자열을 한 가지 모양으로 맞추는 일입니다. 가장 먼저 하는 두 가지는 다음과 같습니다.

- **대소문자 맞추기:** `"Data".lower()` → `'data'`
- **공백 맞추기:** 탭(`\\t`), 줄바꿈(`\\n`), 연속 공백을 모두 공백 한 칸으로. `split()`을 인자 없이 부르면 **모든 종류의 공백 덩어리**를 기준으로 자르고 양 끝 공백도 버립니다. 그 조각을 `" ".join(...)`으로 다시 붙이면 됩니다.

```python
"  a \\t b\\n c ".split()            # ['a', 'b', 'c']
" ".join("  a \\t b\\n c ".split())  # 'a b c'
```
`strip()`은 **양 끝**만 지우고 가운데 연속 공백은 그대로 둔다는 점이 다릅니다.""",
        "title": "소문자로 바꾸고 공백 정리하기",
        "level": "하",
        "prompt": "- `text`를 모두 소문자로 바꾸고, 공백 덩어리를 한 칸으로 줄인 문자열을 `norm`에 저장하세요. (빈칸 2개: 메서드 이름)",
        "stub": 'text = "  Data   MINING\\tstarts\\nwith  CLEAN text.  "\n\nnorm = " ".join(text.____().____())\nprint(norm)\n',
        "solution": 'text = "  Data   MINING\\tstarts\\nwith  CLEAN text.  "\n\nnorm = " ".join(text.lower().split())\nprint(norm)\n',
        "check": 'check("norm", norm, "data mining starts with clean text.")\n',
        "explain": "`lower()`가 대문자를 모두 소문자로 바꾸고, 인자 없는 `split()`이 공백·탭·줄바꿈 덩어리를 경계로 단어 6개를 만듭니다. `\" \".join`이 그 사이에 공백을 한 칸씩만 넣으니 결과는 `'data mining starts with clean text.'`입니다. `strip()`을 썼다면 가운데 `\"Data   MINING\"`의 세 칸 공백과 탭이 남아 틀립니다.",
        "hints": [
            "첫 번째 빈칸은 소문자로 바꾸는 메서드, 두 번째는 공백을 기준으로 잘라 리스트를 만드는 메서드예요. 두 번째에는 인자를 넣지 마세요.",
            "빈칸은 차례로 `lower`, `split`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 토큰과 빈도: `re.findall` + `Counter`
**토큰(token)** 은 분석의 최소 단위로 자른 조각입니다. 영어는 보통 단어가 토큰입니다. `text.split()`으로 자르면 `"text,"`, `"text."`처럼 문장부호가 붙은 조각이 생겨 같은 단어가 따로 세어집니다. 그래서 **"알파벳이 1개 이상 이어진 덩어리"만 골라내는** 정규식을 씁니다.

```python
import re
re.findall(r"[a-z]+", "raw text, raw.")   # ['raw', 'text', 'raw']
```
`collections.Counter`는 리스트를 받아 `{원소: 개수}`를 만들어 줍니다. `c["raw"]`처럼 읽고, 없는 원소는 0을 돌려줍니다.""",
        "title": "단어를 뽑아 세기",
        "level": "하",
        "prompt": "- `note`를 소문자로 바꾼 뒤 `[a-z]+` 정규식으로 단어를 뽑아 `tokens`에 저장하세요. (빈칸 2개)\n- `Counter`로 단어 빈도를 세어 `counts`에 저장하세요. (빈칸 1개)\n- `n_text`(단어 `text`의 빈도)는 이미 작성되어 있습니다.",
        "stub": 'import re\nfrom collections import Counter\n\nnote = """Text mining turns raw text into counts. Raw text is messy: the same word\nappears as Text, text, and TEXT. Before we count, we clean the text, and the\ncounts we get from clean text are the counts we can trust."""\n\ntokens = re.____(r"[a-z]+", note.____())\ncounts = ____(tokens)\nn_text = counts["text"]\nprint(len(tokens), n_text)\n',
        "solution": 'import re\nfrom collections import Counter\n\nnote = """Text mining turns raw text into counts. Raw text is messy: the same word\nappears as Text, text, and TEXT. Before we count, we clean the text, and the\ncounts we get from clean text are the counts we can trust."""\n\ntokens = re.findall(r"[a-z]+", note.lower())\ncounts = Counter(tokens)\nn_text = counts["text"]\nprint(len(tokens), n_text)\n',
        "check": 'check("tokens 개수", len(tokens), 41)\ncheck("n_text", n_text, 8)\ncheck("counts[\'counts\']", counts["counts"], 3)\n',
        "explain": "소문자로 바꾸면 `Text`, `TEXT`, `text,`, `text.`이 모두 `text`가 되어 8번으로 모입니다. `note.split()`으로 세면 `text`는 3번뿐이고 `text,`, `Text,` 같은 조각이 따로 생깁니다. 정규식 `[a-z]+`는 문장부호와 공백을 경계로 보고 알파벳 덩어리만 남깁니다. 단, 소문자로 바꾸지 않으면 `[a-z]+`가 `Text`의 `T`를 못 잡아 `ext`가 생기니 순서가 중요합니다.",
        "hints": [
            "패턴에 맞는 부분을 모두 리스트로 주는 `re`의 함수, 소문자로 바꾸는 메서드, 빈도를 세는 클래스를 차례로 넣으세요.",
            "빈칸은 차례로 `findall`, `lower`, `Counter`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 표시 토큰으로 바꾸기: 순서가 결과를 바꾼다
URL, 이메일, 숫자는 값 하나하나보다 **"여기에 URL이 있었다"** 는 사실이 더 중요할 때가 많습니다. 그래서 `re.sub(패턴, 바꿀 글자, 문자열)`로 `<URL>`, `<EMAIL>`, `<NUM>` 같은 **표시 토큰**으로 바꿉니다.

이때 **바꾸는 순서**가 중요합니다. 이메일 `kim2026@lab.ac.kr` 안에는 숫자 `2026`이 들어 있습니다. 숫자를 먼저 바꾸면 `kim<NUM>@lab.ac.kr`이 되어 이메일 패턴(`@` 앞이 글자·숫자·점)이 더 이상 맞지 않습니다. 일반 규칙은 **큰(긴) 덩어리부터 바꾸고, 그 안에 들어 있을 수 있는 작은 덩어리는 나중에** 입니다.

| 패턴 | 뜻 |
|---|---|
| `https?://[\\w./?=&@-]*\\w` | `http://` 또는 `https://`로 시작해, 글자로 끝나는 주소 (문장 끝 마침표는 빼고) |
| `[\\w.]+@[\\w.]*\\w` | `@` 앞뒤에 글자·숫자·점, 끝은 글자 |
| `\\d+(?:\\.\\d+)?` | 정수 또는 소수(`3.5`를 한 덩어리로) |""",
        "title": "URL·이메일·숫자를 표시 토큰으로",
        "level": "중",
        "prompt": "- `mask(s)`가 URL → `<URL>`, 이메일 → `<EMAIL>`, 숫자 → `<NUM>`으로 바꾸도록 `re.sub`의 첫 인자 세 칸에 알맞은 패턴 변수(`URL`, `EMAIL`, `NUM`)를 **알맞은 순서로** 넣으세요. (빈칸 3개)",
        "stub": 'import re\n\nURL = r"https?://[\\w./?=&@-]*\\w"\nEMAIL = r"[\\w.]+@[\\w.]*\\w"\nNUM = r"\\d+(?:\\.\\d+)?"\n\ndef mask(s):\n    s = re.sub(____, "<URL>", s)\n    s = re.sub(____, "<EMAIL>", s)\n    s = re.sub(____, "<NUM>", s)\n    return s\n\nprint(mask("Mail kim2026@lab.ac.kr or see https://data.example.org/v2/2026."))\n',
        "solution": 'import re\n\nURL = r"https?://[\\w./?=&@-]*\\w"\nEMAIL = r"[\\w.]+@[\\w.]*\\w"\nNUM = r"\\d+(?:\\.\\d+)?"\n\ndef mask(s):\n    s = re.sub(URL, "<URL>", s)\n    s = re.sub(EMAIL, "<EMAIL>", s)\n    s = re.sub(NUM, "<NUM>", s)\n    return s\n\nprint(mask("Mail kim2026@lab.ac.kr or see https://data.example.org/v2/2026."))\n',
        "check": 'check("URL·이메일", mask("Mail kim2026@lab.ac.kr or see https://data.example.org/v2/2026."), "Mail <EMAIL> or see <URL>.")\ncheck("소수와 정수", mask("Rated 3.5 by 120 users"), "Rated <NUM> by <NUM> users")\ncheck("주소 안 이메일 모양", mask("https://site.example.com/u/lee@x.org"), "<URL>")\n',
        "explain": "URL을 먼저 바꿔야 주소 속 `lee@x.org` 같은 조각이 이메일로 잘못 잡히지 않고, 이메일을 숫자보다 먼저 바꿔야 `kim2026@...`이 통째로 `<EMAIL>`이 됩니다. 숫자를 먼저 바꾸면 `kim<NUM>@lab.ac.kr`이 되어 `>` 때문에 이메일 패턴이 맞지 않습니다. URL 패턴이 `\\w`로 끝나므로 문장 끝 마침표는 주소에 들어가지 않고 그대로 남습니다. `\\d+(?:\\.\\d+)?`는 `3.5`를 `<NUM>.<NUM>`이 아니라 `<NUM>` 하나로 바꿉니다.",
        "hints": [
            "더 큰 덩어리부터 바꿉니다. URL 안에 이메일 모양이, 이메일 안에 숫자가 들어 있을 수 있어요.",
            "빈칸은 차례로 `URL`, `EMAIL`, `NUM`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 유니코드 정규화 NFKC: 전각 문자 접기
한국어·일본어 문서에는 `Ｐｙｔｈｏｎ`, `３`처럼 폭이 넓은 **전각(full-width) 문자**나 전각 공백(`\\u3000`)이 섞여 있곤 합니다. 눈에는 같아 보여도 코드값이 달라서 `"Ｐ" == "P"`는 `False`입니다.

`unicodedata.normalize(형식, s)`가 이를 맞춰 줍니다. 형식은 네 가지인데, 텍스트 분석에서 많이 쓰는 두 가지만 기억하세요.

| 형식 | 하는 일 | 예 |
|---|---|---|
| `NFC` | 조합형 글자를 한 글자로 **합침**(모양은 그대로) | 자모 `ㅎ+ㅏ+ㄴ` → `한` |
| `NFKC` | NFC + **호환 문자 접기**: 전각 → 반각, `㎏` → `kg`, `①` → `1` | `Ｐｙ３` → `Py3` |

K는 compatibility(호환)의 머리글자입니다. 다만 `①`이 `1`이 되듯 정보가 사라질 수 있어서, 원문 보존이 필요한 곳에서는 쓰지 않습니다.""",
        "title": "전각 문자까지 정규화하기",
        "level": "중",
        "prompt": "- `normalize_text(s)`를 완성하세요: 유니코드 정규화(전각 → 반각) → 소문자 → 공백 한 칸 정리. (빈칸 2개)",
        "stub": 'import unicodedata\n\ndef normalize_text(s):\n    s = unicodedata.normalize("____", s)\n    return " ".join(s.lower().____())\n\nprint(normalize_text("Ｐｙｔｈｏｎ　３.１２  Text"))\n',
        "solution": 'import unicodedata\n\ndef normalize_text(s):\n    s = unicodedata.normalize("NFKC", s)\n    return " ".join(s.lower().split())\n\nprint(normalize_text("Ｐｙｔｈｏｎ　３.１２  Text"))\n',
        "check": 'check("전각 영문·숫자·공백", normalize_text("Ｐｙｔｈｏｎ　３.１２  Text"), "python 3.12 text")\ncheck("호환 문자", normalize_text("５㎏ ＆ ２０℃"), "5kg & 20°c")\ncheck("한글은 그대로", normalize_text("데이터　분석"), "데이터 분석")\n',
        "explain": "`NFKC`가 전각 `Ｐｙｔｈｏｎ`을 `Python`으로, 전각 공백을 일반 공백으로, `㎏`을 `kg`로, `℃`를 `°C`로 바꿉니다. 그 뒤 `lower()`와 `split()`/`join`이 대소문자와 공백을 정리합니다. `NFC`를 쓰면 전각 문자가 그대로 남아 `'ｐｙｔｈｏｎ ３.１２ text'`가 되니 확인해 보세요. 한글 음절은 NFKC를 거쳐도 그대로입니다.",
        "hints": [
            "전각 → 반각처럼 '호환 문자'까지 접는 형식은 이름에 K가 들어갑니다. 두 번째 빈칸은 1번 문제에서 쓴 메서드예요.",
            "빈칸은 차례로 `NFKC`, `split`입니다.",
        ],
    },
    {
        "concept": f"""\
---
## 🔹 불용어: 너무 흔해서 정보가 적은 단어
빈도표를 만들면 맨 위는 거의 언제나 `a`, `of`, `the` 같은 **기능어**가 차지합니다. 문법적으로는 꼭 필요하지만 글의 **내용**을 알려 주지는 않습니다. 분석 목적상 빼는 단어 목록을 **불용어(stopwords)** 라고 합니다.

불용어 목록은 정답이 정해진 것이 아니라 **분석 목적에 따라 고르는 것**입니다. 예를 들어 저자 판별에서는 오히려 기능어 빈도가 핵심 단서가 됩니다.

빈도가 같은 단어가 있으면 순서가 흔들리므로, 이 트랙에서는 **빈도 내림차순, 같으면 알파벳 오름차순**으로 정렬합니다.

```python
sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))   # 빈도 큰 순, 같으면 사전 순
```
(`Counter.most_common()`은 빈도가 같을 때 **처음 나온 순서**를 따릅니다. 그래서 결과가 다를 수 있어요.)

> 지문 출처: {PP_SOURCE}.""",
        "title": "불용어를 빼기 전과 후의 상위 단어",
        "level": "중",
        "prompt": "- `passage`에서 단어를 뽑은 `tokens`는 이미 있습니다.\n- `top_n(tokens, n)`이 위 정렬 규칙으로 상위 `n`개의 `(단어, 빈도)` 리스트를 돌려주도록 정렬 키를 완성하세요. (빈칸 1개)\n- 불용어 `STOP`을 뺀 리스트 `content`를 만드세요. (빈칸 1개)\n- `before`, `after`는 이미 작성되어 있습니다.",
        "stub": 'import re\nfrom collections import Counter\n\npassage = """It is a truth universally acknowledged, that a single man in possession\nof a good fortune must be in want of a wife.\n\nHowever little known the feelings or views of such a man may be on his\nfirst entering a neighbourhood, this truth is so well fixed in the minds\nof the surrounding families, that he is considered as the rightful\nproperty of some one or other of their daughters."""\n\nSTOP = {"a", "as", "be", "he", "his", "in", "is", "it", "may", "must", "of", "on",\n        "one", "or", "other", "so", "some", "such", "that", "the", "their", "this"}\n\ntokens = re.findall(r"[a-z]+", passage.lower())\n\ndef top_n(tokens, n):\n    c = Counter(tokens)\n    return sorted(c.items(), key=lambda kv: ____)[:n]\n\ncontent = [t for t in tokens if ____]\nbefore = top_n(tokens, 3)\nafter = top_n(content, 3)\nprint(before)\nprint(after)\n',
        "solution": 'import re\nfrom collections import Counter\n\npassage = """It is a truth universally acknowledged, that a single man in possession\nof a good fortune must be in want of a wife.\n\nHowever little known the feelings or views of such a man may be on his\nfirst entering a neighbourhood, this truth is so well fixed in the minds\nof the surrounding families, that he is considered as the rightful\nproperty of some one or other of their daughters."""\n\nSTOP = {"a", "as", "be", "he", "his", "in", "is", "it", "may", "must", "of", "on",\n        "one", "or", "other", "so", "some", "such", "that", "the", "their", "this"}\n\ntokens = re.findall(r"[a-z]+", passage.lower())\n\ndef top_n(tokens, n):\n    c = Counter(tokens)\n    return sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))[:n]\n\ncontent = [t for t in tokens if t not in STOP]\nbefore = top_n(tokens, 3)\nafter = top_n(content, 3)\nprint(before)\nprint(after)\n',
        "check": 'check("before", before, [("a", 6), ("of", 6), ("the", 4)])\ncheck("after", after, [("man", 2), ("truth", 2), ("acknowledged", 1)])\ncheck("동점 정렬", top_n(["b", "c", "a", "c", "b"], 2), [("b", 2), ("c", 2)])\ncheck("content 개수", len(content), 29)\n',
        "explain": "불용어를 빼기 전에는 `a`(6), `of`(6), `the`(4)가 맨 위라 이 글이 무엇에 관한 글인지 알 수 없습니다. 빼고 나면 `man`, `truth`가 올라와 '남자'와 '진리'라는 글의 중심이 드러납니다. 정렬 키 `(-kv[1], kv[0])`에서 빈도에 마이너스를 붙이면 큰 빈도가 앞에 오고, 빈도가 같을 때는 단어의 사전 순으로 정해집니다. `most_common`을 쓰면 `after`가 `truth`, `man` 순(처음 나온 순)이 되어 규칙과 달라집니다.",
        "hints": [
            "정렬 키는 튜플 하나로 쓸 수 있어요: (빈도의 음수, 단어). 불용어 조건은 'STOP 안에 없다'입니다.",
            "빈칸은 차례로 `(-kv[1], kv[0])`, `t not in STOP`입니다.",
        ],
    },
    {
        "concept": f"""\
---
## 🔹 문장 분리: 마침표가 항상 문장 끝은 아니다
문장 단위 분석(동시출현, 감성 흐름)을 하려면 글을 문장으로 나눠야 합니다. 가장 단순한 규칙은 **"`.`, `!`, `?` 뒤에 공백이 오면 자른다"** 입니다. 정규식의 **뒤돌아보기(lookbehind)** `(?<=...)`를 쓰면 문장부호는 앞 문장에 남기고 공백에서만 자를 수 있습니다.

```python
re.split(r"(?<=[.!?])\\s+", "Hi. Bye!")    # ['Hi.', 'Bye!']
```
하지만 `Mr. Bennet`처럼 **약어** 뒤의 마침표에서도 잘려 버립니다. 해결책 하나는 일단 자른 뒤, **앞 조각이 약어로 끝나면 다음 조각과 다시 붙이는** 것입니다. (`3.5`처럼 마침표 뒤에 공백이 없는 소수는 처음부터 잘리지 않습니다.)

> 예문의 `Mr. Bennet` 두 문장 출처: {PP_SOURCE}.""",
        "title": "약어를 피해서 문장 나누기",
        "level": "상",
        "prompt": "- `split_sentences(text)`를 처음부터 작성하세요.\n  1. `(?<=[.!?])\\s+`로 일단 나눕니다.\n  2. 결과 리스트의 **마지막 문장이 `ABBR`의 약어 중 하나로 끝나면** 지금 조각을 공백 한 칸과 함께 그 뒤에 붙이고, 아니면 새 문장으로 추가합니다.\n- 빈 문자열이 들어오면 빈 리스트를 돌려주세요.",
        "stub": 'import re\n\nABBR = ("Mr.", "Mrs.", "Dr.", "e.g.", "vs.")\n\ndef split_sentences(text):\n    # 여기에 작성\n    return None\n\nprint(split_sentences("Mr. Bennet replied that he had not. Mr. Bennet made no answer."))\n',
        "solution": 'import re\n\nABBR = ("Mr.", "Mrs.", "Dr.", "e.g.", "vs.")\n\ndef split_sentences(text):\n    sentences = []\n    for piece in re.split(r"(?<=[.!?])\\s+", text.strip()):\n        if not piece:\n            continue\n        if sentences and sentences[-1].endswith(ABBR):\n            sentences[-1] += " " + piece\n        else:\n            sentences.append(piece)\n    return sentences\n\nprint(split_sentences("Mr. Bennet replied that he had not. Mr. Bennet made no answer."))\n',
        "check": 'check("Mr. 두 번", split_sentences("Mr. Bennet replied that he had not. Mr. Bennet made no answer."), ["Mr. Bennet replied that he had not.", "Mr. Bennet made no answer."])\ncheck("소수·물음표·느낌표", split_sentences("Dr. Han paid 3.5 dollars. Was it cheap? Yes!"), ["Dr. Han paid 3.5 dollars.", "Was it cheap?", "Yes!"])\ncheck("약어 연속", split_sentences("Compare Mrs. Long vs. Mr. Bennet. Done."), ["Compare Mrs. Long vs. Mr. Bennet.", "Done."])\ncheck("빈 문자열", split_sentences(""), [])\n',
        "explain": "`re.split`만 쓰면 첫 예가 `['Mr.', 'Bennet replied that he had not.', 'Mr.', 'Bennet made no answer.']` 네 조각이 됩니다. 약어로 끝난 조각 뒤에 다음 조각을 붙이면 두 문장으로 돌아옵니다. `str.endswith`는 튜플을 받아 그중 하나로 끝나는지 한 번에 확인합니다. 세 번째 예처럼 약어가 연달아 와도, 붙인 결과가 또 약어로 끝나면 다음 조각이 계속 붙습니다. 이런 규칙 기반 분리기는 목록에 없는 약어(`St.`, `U.S.`)에서는 여전히 틀립니다. 그래서 실무 도구들은 말뭉치에서 약어를 학습하기도 합니다.",
        "hints": [
            "`sentences = []`로 시작해 `re.split(...)`의 조각마다: `sentences`가 비어 있지 않고 `sentences[-1].endswith(ABBR)`이면 이어 붙이고, 아니면 `append`하세요.",
            '`for piece in re.split(r"(?<=[.!?])\\s+", text.strip()):` 안에서 `if not piece: continue`, `if sentences and sentences[-1].endswith(ABBR): sentences[-1] += " " + piece`, `else: sentences.append(piece)`. 마지막에 `return sentences`.',
        ],
    },
    {
        "concept": """\
---
## 🔹 종합: 전처리 파이프라인 하나로 묶기
지금까지의 단계를 **한 함수**로 묶어 두면 문서가 몇 개든 같은 규칙으로 처리됩니다. 순서는 이렇게 잡습니다.

1. `NFKC` 정규화 (전각 문자 접기)
2. URL → 이메일 → 숫자 순으로 표시 토큰 바꾸기
3. 소문자로 바꾸기
4. 토큰 뽑기: 표시 토큰 `<...>` **또는** 알파벳 덩어리
5. 불용어 빼기

**3번이 2번 뒤에 오면 생기는 문제**를 생각해 보세요. `<URL>`이 `<url>`이 되어 버립니다. 그래서 표시 토큰을 처음부터 소문자(`<url>`)로 쓰거나, 소문자 변환을 먼저 하고 표시 토큰을 나중에 바꿉니다. 여기서는 **소문자 변환을 먼저** 하고, 표시 토큰은 대문자 그대로 둡니다. 그러면 4번 정규식은 `<[A-Z]+>|[a-z]+`가 됩니다.""",
        "title": "전처리 함수 완성하기",
        "level": "상",
        "prompt": "- `preprocess(s)`를 처음부터 작성해 토큰 리스트를 돌려주세요. 순서: `NFKC` → 소문자 → 3번의 `mask` 규칙(URL → 이메일 → 숫자) → `<[A-Z]+>|[a-z]+`로 토큰 뽑기 → `STOP` 빼기.\n- 패턴 `URL`, `EMAIL`, `NUM`과 `STOP`은 주어져 있습니다.",
        "stub": 'import re\nimport unicodedata\n\nURL = r"https?://[\\w./?=&@-]*\\w"\nEMAIL = r"[\\w.]+@[\\w.]*\\w"\nNUM = r"\\d+(?:\\.\\d+)?"\nSTOP = {"a", "an", "the", "of", "to", "is", "at", "on", "for", "and"}\n\ndef preprocess(s):\n    # 여기에 작성\n    return None\n\nprint(preprocess("Ｓａｌｅ: 30% off at https://shop.example.com — ask Help@Shop.example.com"))\n',
        "solution": 'import re\nimport unicodedata\n\nURL = r"https?://[\\w./?=&@-]*\\w"\nEMAIL = r"[\\w.]+@[\\w.]*\\w"\nNUM = r"\\d+(?:\\.\\d+)?"\nSTOP = {"a", "an", "the", "of", "to", "is", "at", "on", "for", "and"}\n\ndef preprocess(s):\n    s = unicodedata.normalize("NFKC", s).lower()\n    s = re.sub(URL, "<URL>", s)\n    s = re.sub(EMAIL, "<EMAIL>", s)\n    s = re.sub(NUM, "<NUM>", s)\n    tokens = re.findall(r"<[A-Z]+>|[a-z]+", s)\n    return [t for t in tokens if t not in STOP]\n\nprint(preprocess("Ｓａｌｅ: 30% off at https://shop.example.com — ask Help@Shop.example.com"))\n',
        "check": 'check("광고 문장", preprocess("Ｓａｌｅ: 30% off at https://shop.example.com — ask Help@Shop.example.com"), ["sale", "<NUM>", "off", "<URL>", "ask", "<EMAIL>"])\ncheck("소수와 불용어", preprocess("The price is 12.5 dollars for TWO"), ["price", "<NUM>", "dollars", "two"])\ncheck("숫자 붙은 이메일", preprocess("Contact: ｋｉｍ２０２６@lab.ac.kr"), ["contact", "<EMAIL>"])\n',
        "explain": "`NFKC`가 전각 `Ｓａｌｅ`과 `ｋｉｍ２０２６`을 반각으로 접어야 뒤의 정규식이 알아봅니다. 소문자 변환을 먼저 했으므로 `Help@Shop...`도 `help@shop...`이 된 뒤 `<EMAIL>`로 바뀌고, 표시 토큰은 대문자로 남아 `<[A-Z]+>`에 잡힙니다. 순서를 바꿔 표시 토큰 뒤에 소문자로 만들면 `<url>`이 되어 정규식에 안 잡히고 `url`만 남습니다. `%`, `—`, `:` 같은 기호는 어느 쪽 패턴에도 맞지 않아 자연히 빠집니다.",
        "hints": [
            "한 줄씩: `s = unicodedata.normalize(\"NFKC\", s).lower()` → `re.sub`를 URL, EMAIL, NUM 순서로 세 번 → `re.findall(r\"<[A-Z]+>|[a-z]+\", s)` → 불용어를 빼는 리스트 컴프리헨션.",
            '`s = unicodedata.normalize("NFKC", s).lower()`, `s = re.sub(URL, "<URL>", s)`, `s = re.sub(EMAIL, "<EMAIL>", s)`, `s = re.sub(NUM, "<NUM>", s)`, `tokens = re.findall(r"<[A-Z]+>|[a-z]+", s)`, `return [t for t in tokens if t not in STOP]`',
        ],
    },
]
