SLUG = "tm04_bpe"
TITLE = "4. 하위 단어 토큰화: BPE"
INTRO = """\
**목표:** 단어를 더 작은 조각(하위 단어, subword)으로 나누는 **BPE(Byte Pair Encoding)** 를 처음부터 구현합니다. 단어 빈도표를 글자 단위로 나누고, 이웃한 쌍의 빈도를 세고, 가장 잦은 쌍을 합치는 과정을 손으로 따라간 뒤, 학습 함수와 새 단어 분할 함수를 만들고, 병합 횟수에 따른 어휘 크기와 평균 토큰 수를 표로 비교합니다. 표준 라이브러리만 씁니다.
**왜 하위 단어인가요?** 낱말 단위 어휘는 처음 보는 말(OOV)을 다루지 못하고, 글자 단위는 OOV가 없지만 문장이 너무 길어집니다. BPE는 자주 나오는 조각은 크게, 드문 말은 작은 조각으로 나눠 그 사이의 균형을 잡습니다. GPT 계열 언어 모형의 토크나이저가 이 방식을 바탕으로 합니다.
**진행 방식 (DataCamp 스타일):**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. 코드 셀의 `____` 빈칸을 채워 완성합니다. (상 난이도는 처음부터 직접 작성)
3. 바로 아래 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 계속 틀리면 힌트가 더 구체적이 됩니다.

**예상 시간:** 55분"""

FREQS_SRC = '''# 작은 말뭉치의 단어 빈도표 (직접 만든 것)
freqs = {"read": 7, "reader": 3, "reading": 4, "lead": 5, "leader": 2, "bread": 3, "ring": 2}
'''

SPLITS_FN = '''def to_splits(freqs):
    return {tuple(w) + ("</w>",): c for w, c in freqs.items()}
'''

PAIRS_FN = '''def pair_counts(splits):
    p = Counter()
    for sym, c in splits.items():
        for a, b in zip(sym, sym[1:]):
            p[(a, b)] += c
    return p
'''

BEST_FN = '''def best_pair(pairs):
    return sorted(pairs.items(), key=lambda kv: (-kv[1], kv[0]))[0][0]
'''

MERGE_FN = '''def merge_symbols(pair, sym):
    out = []
    i = 0
    while i < len(sym):
        if i < len(sym) - 1 and (sym[i], sym[i + 1]) == pair:
            out.append(sym[i] + sym[i + 1])
            i += 2
        else:
            out.append(sym[i])
            i += 1
    return tuple(out)

def merge_pair(pair, splits):
    return {merge_symbols(pair, sym): c for sym, c in splits.items()}
'''

ALL_FNS = SPLITS_FN + "\n" + PAIRS_FN + "\n" + BEST_FN + "\n" + MERGE_FN

TRAIN_FN = '''def train_bpe(freqs, n):
    splits = to_splits(freqs)
    merges = []
    for _ in range(n):
        pairs = pair_counts(splits)
        if not pairs:
            break
        pair = best_pair(pairs)
        merges.append(pair)
        splits = merge_pair(pair, splits)
    return merges
'''

MERGES8 = '[("a", "d"), ("e", "ad"), ("r", "ead"), ("read", "</w>"), ("l", "ead"), ("g", "</w>"), ("i", "n"), ("in", "g</w>")]'

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 출발점: 단어를 글자 단위로 나누기
BPE는 **단어 빈도표**에서 시작합니다. 말뭉치의 문장을 일일이 들고 다니지 않고, "어떤 단어가 몇 번 나왔는지"만 있으면 됩니다.

1. 각 단어를 글자(기호) 하나하나로 나눕니다.
2. 단어 끝에 **끝 표시 `</w>`** 를 붙입니다.

끝 표시가 있어야 `reader`의 끝 `er`(단어 끝)과 `eraser`의 앞 `er`(단어 안)을 다른 조각으로 배울 수 있습니다. 나눈 결과는 **튜플을 키로, 빈도를 값으로** 하는 딕셔너리로 둡니다(튜플은 바뀌지 않는 자료형이라 딕셔너리 키가 될 수 있습니다).

```python
tuple("read") + ("</w>",)    # ('r', 'e', 'a', 'd', '</w>')
```
`("</w>",)`의 쉼표에 주의하세요. 쉼표가 없으면 튜플이 아니라 그냥 문자열입니다.""",
        "title": "단어 빈도표를 기호 튜플로",
        "level": "하",
        "prompt": "- `freqs`의 각 단어를 글자 튜플 + 끝 표시로 바꾼 딕셔너리 `splits`를 만드세요. (빈칸 2개)",
        "stub": FREQS_SRC + '\nsplits = {tuple(w) + ____: c for w, c in freqs.____()}\nprint(splits)\n',
        "solution": FREQS_SRC + '\nsplits = {tuple(w) + ("</w>",): c for w, c in freqs.items()}\nprint(splits)\n',
        "check": 'check("가장 앞의 키", min(splits), ("b", "r", "e", "a", "d", "</w>"))\ncheck("read", splits.get(("r", "e", "a", "d", "</w>")), 7)\ncheck("ring", splits.get(("r", "i", "n", "g", "</w>")), 2)\ncheck("단어 수", len(splits), 7)\n',
        "explain": "`tuple(\"read\")`는 `('r', 'e', 'a', 'd')`이고 여기에 원소 하나짜리 튜플 `(\"</w>\",)`을 이어 붙입니다. `+ (\"</w>\")`로 쓰면 괄호가 있어도 문자열이라 튜플과 더할 수 없다는 오류가 납니다. `freqs.items()`가 `(단어, 빈도)` 쌍을 하나씩 줍니다.",
        "hints": [
            "끝 표시는 원소 하나짜리 튜플로 붙입니다(쉼표!). 딕셔너리에서 키와 값을 함께 꺼내는 메서드를 쓰세요.",
            "빈칸은 차례로 `(\"</w>\",)`, `items`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 이웃한 쌍의 빈도 세기
기호 튜플 안에서 **바로 옆에 붙은 두 기호**를 쌍(pair)이라고 합니다. `('r','e','a','d','</w>')`의 쌍은 `(r,e)`, `(e,a)`, `(a,d)`, `(d,</w>)` 넷입니다. `zip(sym, sym[1:])`이 이 쌍들을 차례로 만들어 줍니다.

중요한 점: 단어 `read`가 말뭉치에 **7번** 나왔으므로, 이 단어 안의 쌍도 각각 **7번** 나온 것으로 셉니다. 즉 쌍 빈도는 단어 빈도로 **가중**해서 더합니다.

```python
list(zip("abc", "abc"[1:]))    # [('a', 'b'), ('b', 'c')]
```""",
        "title": "쌍 빈도를 단어 빈도로 가중해 세기",
        "level": "하",
        "prompt": "- `pair_counts(splits)`가 모든 이웃 쌍의 빈도를 단어 빈도로 가중해 센 `Counter`를 돌려주도록 완성하세요. (빈칸 2개)",
        "stub": 'from collections import Counter\n\n' + FREQS_SRC + '\n' + SPLITS_FN + '\nsplits = to_splits(freqs)\n\ndef pair_counts(splits):\n    p = Counter()\n    for sym, c in splits.items():\n        for a, b in zip(sym, ____):\n            p[(a, b)] += ____\n    return p\n\npairs = pair_counts(splits)\nprint(pairs.most_common(4))\n',
        "solution": 'from collections import Counter\n\n' + FREQS_SRC + '\n' + SPLITS_FN + '\nsplits = to_splits(freqs)\n\n' + PAIRS_FN + '\npairs = pair_counts(splits)\nprint(pairs.most_common(4))\n',
        "check": 'check("(a, d)", pairs[("a", "d")], 24)\ncheck("(r, e)", pairs[("r", "e")], 17)\ncheck("(g, </w>)", pairs[("g", "</w>")], 6)\n',
        "explain": "`(a, d)`는 `read`(7), `reader`(3), `reading`(4), `lead`(5), `leader`(2), `bread`(3)에 모두 있어 24입니다. `(r, e)`는 `lead`·`leader`에는 없고 `bread`에는 있어 7 + 3 + 4 + 3 = 17입니다. `+= 1`로 세면 '이 쌍이 들어 있는 서로 다른 단어 수'가 되어 `(a, d)`가 6이 됩니다. 말뭉치에서 실제로 몇 번 붙어 나왔는지가 중요하므로 단어 빈도 `c`를 더합니다.",
        "hints": [
            "한 칸 밀린 튜플과 짝지으면 이웃 쌍이 됩니다. 더하는 값은 1이 아니라 그 단어의 빈도예요.",
            "빈칸은 차례로 `sym[1:]`, `c`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 가장 잦은 쌍 고르기와 동점 규칙
BPE는 매 단계 **가장 빈도가 큰 쌍**을 고릅니다. 그런데 2번 결과를 보면 `(a, d)`와 `(e, a)`가 둘 다 24로 **동점**입니다. 동점을 어떻게 깨느냐에 따라 이후 병합이 모두 달라지므로, 규칙을 정해 두어야 결과를 재현할 수 있습니다.

이 수업의 규칙: **빈도 내림차순, 같으면 쌍 자체의 사전 순(튜플 비교)**. 튜플 비교는 첫 원소부터 차례로 비교하므로 `('a','d') < ('e','a')`입니다.

`Counter.most_common(1)`은 동점이면 **먼저 세어진 쌍**을 돌려줍니다. 세는 순서(딕셔너리 순서)에 결과가 기대게 되므로 여기서는 쓰지 않습니다.""",
        "title": "동점 규칙이 있는 최빈 쌍",
        "level": "중",
        "prompt": "- `best_pair(pairs)`가 위 규칙으로 고른 쌍 하나를 돌려주도록 정렬 키를 완성하세요. (빈칸 1개)",
        "stub": 'from collections import Counter\n\n' + FREQS_SRC + '\n' + SPLITS_FN + '\n' + PAIRS_FN + '\npairs = pair_counts(to_splits(freqs))\n\ndef best_pair(pairs):\n    return sorted(pairs.items(), key=lambda kv: ____)[0][0]\n\nfirst = best_pair(pairs)\nprint(first)\n',
        "solution": 'from collections import Counter\n\n' + FREQS_SRC + '\n' + SPLITS_FN + '\n' + PAIRS_FN + '\npairs = pair_counts(to_splits(freqs))\n\n' + BEST_FN + '\nfirst = best_pair(pairs)\nprint(first)\n',
        "check": 'check("first", first, ("a", "d"))\ncheck("동점 예시", best_pair(Counter({("b", "c"): 3, ("a", "b"): 3, ("x", "y"): 1})), ("a", "b"))\ncheck("빈도 우선", best_pair(Counter({("a", "a"): 2, ("z", "z"): 5})), ("z", "z"))\n',
        "explain": "`kv`는 `(쌍, 빈도)`이므로 키 `(-kv[1], kv[0])`는 빈도가 큰 것을 앞에, 같으면 쌍의 사전 순으로 앞에 둡니다. `(a, d)`와 `(e, a)`가 24로 같고 `'a' < 'e'`라 `(a, d)`가 뽑힙니다. `pairs.most_common(1)`을 쓰면 `read`에서 먼저 세어진 `(e, a)`가 뽑혀 다음 단계부터 결과가 달라집니다. (실제 토크나이저 구현들도 동점 처리 방식이 조금씩 다릅니다)",
        "hints": [
            "1번 수업(정제) 불용어 문제의 정렬 키와 같은 모양입니다: (빈도의 음수, 쌍).",
            "빈칸은 `(-kv[1], kv[0])`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 병합: 쌍을 한 기호로 합치기
고른 쌍 `(a, d)`를 모든 단어에서 찾아 **한 기호 `ad`로 합칩니다.** 왼쪽부터 훑다가 쌍을 만나면 두 기호를 합쳐 넣고 **두 칸** 건너뜁니다. 쌍이 아니면 기호 하나를 그대로 넣고 한 칸 갑니다.

```
('r','e','a','d','</w>')  --(a,d) 병합-->  ('r','e','ad','</w>')
```
두 칸을 건너뛰는 이유: `('a','a','a')`에서 `(a, a)`를 합치면 `('aa','a')`이어야 합니다. 한 칸만 가면 이미 쓴 `a`를 또 써서 `('aa','aa','a')`처럼 글자가 늘어납니다.

기호들을 공백으로 이어 붙여 `str.replace`로 바꾸는 방법은 위험합니다. `('as','t')`를 `"as t"`로 만들고 `"s t"`를 찾으면, 기호 `as`의 일부인 `s`가 잘못 걸립니다.""",
        "title": "쌍 병합 함수",
        "level": "중",
        "prompt": "- `merge_symbols(pair, sym)`을 완성하세요: 기호 튜플 `sym`에서 `pair`를 왼쪽부터 찾아 합친 새 튜플을 돌려줍니다. (빈칸 2개)\n- `merge_pair`는 모든 단어에 이를 적용하는 함수로, 이미 작성되어 있습니다.",
        "stub": 'def merge_symbols(pair, sym):\n    out = []\n    i = 0\n    while i < len(sym):\n        if i < len(sym) - 1 and (sym[i], sym[i + 1]) == pair:\n            out.append(____)\n            i += ____\n        else:\n            out.append(sym[i])\n            i += 1\n    return tuple(out)\n\ndef merge_pair(pair, splits):\n    return {merge_symbols(pair, sym): c for sym, c in splits.items()}\n\nprint(merge_symbols(("a", "d"), ("r", "e", "a", "d", "</w>")))\n',
        "solution": MERGE_FN + '\nprint(merge_symbols(("a", "d"), ("r", "e", "a", "d", "</w>")))\n',
        "check": 'check("read", merge_symbols(("a", "d"), ("r", "e", "a", "d", "</w>")), ("r", "e", "ad", "</w>"))\ncheck("겹치는 쌍", merge_symbols(("a", "a"), ("a", "a", "a")), ("aa", "a"))\ncheck("기호 경계", merge_symbols(("s", "t"), ("as", "t", "</w>")), ("as", "t", "</w>"))\ncheck("여러 번", merge_pair(("a", "d"), {("a", "d", "a", "d", "</w>"): 2}), {("ad", "ad", "</w>"): 2})\n',
        "explain": "쌍을 만나면 `sym[i] + sym[i + 1]`(문자열 이어 붙이기)을 넣고 `i += 2`로 두 기호를 모두 소비합니다. `i += 1`로 쓰면 `('a','a','a')`가 `('aa','aa','a')`가 되어 글자 수가 늘어납니다. 튜플 단위로 비교하므로 `('as','t')`의 `as`는 기호 하나로 다뤄져 `(s, t)`와 헷갈리지 않습니다. 마지막 예처럼 한 단어에 쌍이 여러 번 있으면 모두 합쳐집니다.",
        "hints": [
            "합친 기호는 두 문자열을 `+`로 이은 것이고, 두 기호를 썼으니 그만큼 건너뜁니다.",
            "빈칸은 차례로 `sym[i] + sym[i + 1]`, `2`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 손으로 세 번 따라가기
지금까지의 함수를 묶으면 BPE 한 단계는 **세기 → 고르기 → 합치기**입니다. 코드를 돌리기 전에 손으로 먼저 예측해 보세요.

| 단계 | 쌍 빈도 상위 | 고른 쌍 | 이유 |
|---|---|---|---|
| 1 | `(a,d)` 24, `(e,a)` 24, `(r,e)` 17 | `(a,d)` | 동점 → 사전 순 |
| 2 | `(e,ad)` 24, `(r,e)` 17, `(ad,</w>)` 15 | `(e,ad)` | `e`와 `ad`가 늘 붙어 있음 |
| 3 | `(r,ead)` 17, `(ead,</w>)` 15, `(l,ead)` 7 | `(r,ead)` | `read` 계열 14 + `bread` 3 |

세 번 만에 `read`라는 조각이 생겼습니다. 단어 빈도표만 보고 '자주 같이 나오는 글자 덩어리'를 찾아낸 것입니다. 표의 값이 코드 결과와 같은지 확인해 보세요.""",
        "title": "병합 세 번 실행하기",
        "level": "중",
        "prompt": "- 세기 → 고르기 → 합치기를 3번 반복하는 반복문을 완성하세요. 고른 쌍은 순서대로 `merges`에 쌓습니다. (빈칸 3개)\n- 앞에서 만든 함수 네 개는 주어져 있습니다.",
        "stub": 'from collections import Counter\n\n' + FREQS_SRC + '\n' + ALL_FNS + '\nsplits = to_splits(freqs)\nmerges = []\nfor step in range(3):\n    pairs = ____(splits)\n    pair = ____(pairs)\n    merges.append(pair)\n    splits = ____(pair, splits)\n\nprint(merges)\nprint(list(splits))\n',
        "solution": 'from collections import Counter\n\n' + FREQS_SRC + '\n' + ALL_FNS + '\nsplits = to_splits(freqs)\nmerges = []\nfor step in range(3):\n    pairs = pair_counts(splits)\n    pair = best_pair(pairs)\n    merges.append(pair)\n    splits = merge_pair(pair, splits)\n\nprint(merges)\nprint(list(splits))\n',
        "check": 'check("merges", merges, [("a", "d"), ("e", "ad"), ("r", "ead")])\ncheck("reading의 모양", ("read", "i", "n", "g", "</w>") in splits, True)\ncheck("bread의 모양", ("b", "read", "</w>") in splits, True)\n',
        "explain": "표대로 `(a,d)` → `(e,ad)` → `(r,ead)`가 병합되어 `reading`은 `read i n g </w>`, `bread`는 `b read </w>`가 됩니다. `lead`는 `(r,ead)`와 상관없어 `l ead </w>`로 남습니다. 1단계에서 동점 규칙 없이 `(e,a)`를 골랐다면 `ea` → `ead` 순서로 합쳐져 병합 목록이 달라집니다. 이처럼 BPE의 결과는 **병합 목록(순서 포함)** 그 자체이고, 이 목록이 곧 토크나이저입니다.",
        "hints": [
            "한 단계는 쌍 빈도 세기(2번 함수) → 최빈 쌍 고르기(3번 함수) → 모든 단어에 병합(4번의 `merge_pair`)입니다.",
            "빈칸은 차례로 `pair_counts`, `best_pair`, `merge_pair`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 학습 함수와 새 단어 분할
**학습(train):** 5번의 반복을 함수로 만들고 병합 횟수 `n`을 인자로 받습니다. 결과는 **병합 목록**입니다. 더 합칠 쌍이 없으면(모든 단어가 기호 하나) 일찍 멈춥니다.

**분할(tokenize):** 새 단어가 들어오면
1. 글자 단위 + `</w>`로 나누고,
2. **학습한 순서대로** 병합 규칙을 하나씩 적용합니다.

학습 때의 빈도를 다시 세지 않는다는 점이 중요합니다. 새 단어에 대해서는 '어떤 쌍이 많으냐'가 아니라 '어떤 규칙을 먼저 배웠느냐'가 기준입니다. 처음 보는 글자(`z`)는 합쳐질 규칙이 없어 글자 하나로 남습니다. 그래서 BPE에는 **글자 수준까지 내려가면 OOV가 없습니다.**""",
        "title": "train_bpe와 tokenize",
        "level": "상",
        "prompt": "- `train_bpe(freqs, n)`을 작성하세요: 최대 `n`번 병합한 병합 목록을 돌려줍니다. 쌍이 하나도 없으면 멈춥니다.\n- `tokenize(word, merges)`를 작성하세요: `word`를 글자 + `</w>`로 나눈 뒤 `merges`를 순서대로 적용한 기호 **리스트**를 돌려줍니다.\n- 앞에서 만든 함수 네 개(`to_splits`, `pair_counts`, `best_pair`, `merge_symbols`/`merge_pair`)는 주어져 있습니다.",
        "stub": 'from collections import Counter\n\n' + FREQS_SRC + '\n' + ALL_FNS + '\ndef train_bpe(freqs, n):\n    # 여기에 작성\n    return None\n\ndef tokenize(word, merges):\n    # 여기에 작성\n    return None\n\nmerges8 = train_bpe(freqs, 8)\nprint(merges8)\nprint(tokenize("leading", merges8))\n',
        "solution": 'from collections import Counter\n\n' + FREQS_SRC + '\n' + ALL_FNS + '\n' + TRAIN_FN + '\ndef tokenize(word, merges):\n    sym = tuple(word) + ("</w>",)\n    for pair in merges:\n        sym = merge_symbols(pair, sym)\n    return list(sym)\n\nmerges8 = train_bpe(freqs, 8)\nprint(merges8)\nprint(tokenize("leading", merges8))\n',
        "check": 'check("merges8", merges8, ' + MERGES8 + ')\ncheck("leading", tokenize("leading", merges8), ["lead", "ing</w>"])\ncheck("처음 보는 글자", tokenize("zeal", merges8), ["z", "e", "a", "l", "</w>"])\ncheck("같은 쌍 반복", tokenize("adad", merges8), ["ad", "ad", "</w>"])\ncheck("배운 순서대로", tokenize("abc", [("b", "c"), ("a", "b")]), ["a", "bc", "</w>"])\ncheck("병합 0번", train_bpe(freqs, 0), [])\ncheck("더 합칠 쌍 없음", len(train_bpe({"ab": 3}, 5)), 2)\n',
        "explain": "8번 병합하면 `read`, `lead`, `ing</w>` 같은 조각이 생깁니다. 말뭉치에 없던 `leading`도 `lead` + `ing</w>` 두 조각으로 나뉩니다. 낱말 단위였다면 OOV였을 단어를 아는 조각들로 표현한 것입니다. `abc`에 `[(b,c), (a,b)]`를 적용하면 먼저 배운 `(b,c)`가 `bc`를 만들어 `(a,b)`는 더 이상 적용되지 않습니다. 규칙을 정렬하거나 다른 순서로 적용하면 `ab c`가 되어 틀립니다. `zeal`은 `z`가 처음 보는 글자이고 `(e,a)` 병합도 배우지 않았으니 글자 단위로 남습니다. `adad`처럼 같은 쌍이 반복되면 `merge_symbols`가 모두 합칩니다(첫 번째만 바꾸면 틀립니다). `{\"ab\": 3}`은 `(a,b)` → `(ab,</w>)` 두 번 만에 기호 하나가 되어, 5번을 요청해도 2번에서 멈춥니다. `if not pairs: break`가 없으면 빈 `Counter`에서 `best_pair`가 오류를 냅니다.",
        "hints": [
            "`train_bpe`: `splits = to_splits(freqs)`, `merges = []` 뒤 `for _ in range(n):` 안에서 쌍을 세고, 비었으면 `break`, 아니면 고르고·기록하고·합칩니다. `tokenize`: 글자 튜플 + `(\"</w>\",)`에 `for pair in merges: sym = merge_symbols(pair, sym)`.",
            '`pairs = pair_counts(splits)`, `if not pairs: break`, `pair = best_pair(pairs)`, `merges.append(pair)`, `splits = merge_pair(pair, splits)` / `sym = tuple(word) + ("</w>",)`, `for pair in merges: sym = merge_symbols(pair, sym)`, `return list(sym)`',
        ],
    },
    {
        "concept": """\
---
## 🔹 병합 횟수의 저울질: 어휘 크기 vs 토큰 수
병합을 한 번 할 때마다 어휘에 새 기호가 **하나** 늘어납니다. 그래서

> 어휘 크기 = 처음 글자 기호 수 + 병합 횟수

입니다. 대신 단어들이 더 적은 조각으로 표현됩니다. 이를 **단어당 평균 토큰 수**로 잽니다. 말뭉치 전체의 평균이므로 단어 빈도로 가중합니다.

> 평균 토큰 수 = Σ (단어의 기호 수 × 단어 빈도) ÷ Σ 단어 빈도

말로 풀면 "말뭉치의 단어 하나를 고르면 평균 몇 조각으로 나뉘는가"입니다. 어휘를 키우면 문장이 짧아지고(모형이 빨라짐), 어휘를 줄이면 처음 보는 말에 강해집니다. 실제 언어 모형은 이 저울질 끝에 어휘 크기를 수만 개로 정합니다.""",
        "title": "병합 횟수에 따른 표 만들기",
        "level": "상",
        "prompt": "- `n`이 0, 2, 4, 6, 8일 때마다 `(n, 어휘 크기, 평균 토큰 수)` 튜플을 만들어 `table` 리스트에 담으세요. 평균 토큰 수는 단어 빈도로 가중하고 소수 둘째 자리로 반올림합니다. (처음부터 직접 작성)\n- 처음 글자 기호 수 `n_base`(끝 표시 `</w>` 포함)도 직접 구하세요. 6번의 `train_bpe`와 앞의 함수들은 주어져 있습니다.",
        "stub": 'from collections import Counter\n\n' + FREQS_SRC + '\n' + ALL_FNS + '\n' + TRAIN_FN + '\nn_base = None   # 여기에 작성\ntable = None\nprint(n_base)\nfor row in table or []:\n    print(row)\n',
        "solution": 'from collections import Counter\n\n' + FREQS_SRC + '\n' + ALL_FNS + '\n' + TRAIN_FN + '\nbase = to_splits(freqs)\nn_base = len({s for sym in base for s in sym})\ntable = []\nfor n in (0, 2, 4, 6, 8):\n    splits = base\n    for pair in train_bpe(freqs, n):\n        splits = merge_pair(pair, splits)\n    avg = sum(len(sym) * c for sym, c in splits.items()) / sum(splits.values())\n    table.append((n, n_base + n, round(avg, 2)))\nprint(n_base)\nfor row in table:\n    print(row)\n',
        "check": 'check("n_base", n_base, 10)\ncheck("table", table, [(0, 10, 5.96), (2, 12, 4.12), (4, 14, 3.08), (6, 16, 2.58), (8, 18, 2.12)])\n',
        "explain": "처음 기호는 `a b d e g i l n r`과 `</w>`로 10개입니다. 병합 0번이면 단어당 평균 5.96조각(글자 수 + 끝 표시)이고, 8번 병합하면 어휘는 18개로 늘지만 평균 2.12조각으로 거의 3분의 1이 됩니다. 빈도로 가중하지 않고 단어 7개를 똑같이 평균 내면 6.14, 2.43처럼 값이 커집니다. 자주 나오는 `read`(7번)가 먼저 짧아지는 효과가 빠지기 때문입니다. 감소 폭은 처음 몇 번의 병합에서 가장 크고 점점 줄어듭니다. 흔한 조각부터 합치기 때문입니다.",
        "hints": [
            "`n_base`는 처음 분할의 모든 기호를 집합으로 모아 셉니다. 각 `n`마다 `train_bpe(freqs, n)`의 병합을 처음 분할에 차례로 적용한 뒤, `Σ len(sym) * c ÷ Σ c`를 계산하세요.",
            "`base = to_splits(freqs)`, `n_base = len({s for sym in base for s in sym})`, `for n in (0, 2, 4, 6, 8):` 안에서 `splits = base`, `for pair in train_bpe(freqs, n): splits = merge_pair(pair, splits)`, `avg = sum(len(sym) * c for sym, c in splits.items()) / sum(splits.values())`, `table.append((n, n_base + n, round(avg, 2)))`",
        ],
    },
]
