SLUG = "tm02_korean_units"
TITLE = "2. 한국어 토큰화 ①: 어절·음절·자모"
INTRO = """\
**목표:** 한국어 문장을 어절(띄어쓰기 단위), 음절(글자), 자모(자음·모음)로 나눠 보고, 음절 bigram 빈도를 세고, `unicodedata`의 NFD 분해로 초성을 뽑아 초성 검색을 만들고, 조사 목록으로 어절 끝을 떼는 규칙과 그 한계를 확인합니다. 표준 라이브러리만 씁니다.
**왜 한국어는 따로 배우나요?** 한국어는 **교착어**라서 `도서관`, `도서관에`, `도서관에서`, `도서관에서는`이 모두 다른 어절입니다. 영어처럼 띄어쓰기로만 자르면 같은 낱말이 여러 개로 흩어집니다. 이 수업은 그 문제를 형태소 분석기 없이 어디까지 풀 수 있는지 봅니다.
**진행 방식 (DataCamp 스타일):**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. 코드 셀의 `____` 빈칸을 채워 완성합니다. (상 난이도는 처음부터 직접 작성)
3. 바로 아래 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 계속 틀리면 힌트가 더 구체적이 됩니다.

**예상 시간:** 50분"""

CORPUS_SRC = '''corpus = [
    "도서관에서 빌린 책을 다 읽었다",
    "도서관 열람실은 밤에도 조용하다",
    "주말에 도서관에 가서 책을 빌렸다",
    "빌린 책은 다음 주까지 돌려줘야 한다",
    "열람실 자리가 없어서 카페에서 읽었다",
    "책을 읽고 짧은 감상을 남겼다",
]
'''

CHO_FN = '''CHO = "ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ"

def chosung(word):
    out = []
    for ch in unicodedata.normalize("NFD", word):
        if "\\u1100" <= ch <= "\\u1112":
            out.append(CHO[ord(ch) - 0x1100])
        elif "\\u1161" <= ch <= "\\u11ff":
            continue
        else:
            out.append(ch)
    return "".join(out)
'''

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 한국어의 세 가지 단위: 어절, 음절, 자모
| 단위 | 정의 | `"책을 읽었다"`에서 |
|---|---|---|
| **어절** | 띄어쓰기로 나뉜 덩어리. 보통 낱말 + 조사·어미 | `책을`, `읽었다` (2개) |
| **음절** | 글자 한 자. 한국어는 한 글자가 한 음절 | `책`, `을`, `읽`, `었`, `다` (5개) |
| **자모** | 음절을 이루는 자음·모음 | `ㅊ ㅐ ㄱ ㅇ ㅡ ㄹ ...` |

파이썬 문자열에서 한글 한 글자는 **원소 하나**입니다. 그래서 `list("책을")`은 `['책', '을']`이고 `len("책을")`은 2입니다. 단, 공백도 원소 하나로 세어진다는 점에 주의하세요.""",
        "title": "어절 수와 음절 수",
        "level": "하",
        "prompt": "- `sentence`를 어절 리스트 `eojeols`로 나누세요. (빈칸 1개)\n- 공백을 뺀 음절 수를 `n_syllables`에 저장하세요. (빈칸 1개)",
        "stub": 'sentence = "오늘 도서관에서 빌린 책을 저녁에 다 읽었다"\n\neojeols = sentence.____()\nn_syllables = len(sentence.replace(" ", ____))\nprint(eojeols, len(eojeols), n_syllables)\n',
        "solution": 'sentence = "오늘 도서관에서 빌린 책을 저녁에 다 읽었다"\n\neojeols = sentence.split()\nn_syllables = len(sentence.replace(" ", ""))\nprint(eojeols, len(eojeols), n_syllables)\n',
        "check": 'check("eojeols", eojeols, ["오늘", "도서관에서", "빌린", "책을", "저녁에", "다", "읽었다"])\ncheck("n_syllables", n_syllables, 18)\n',
        "explain": "`split()`은 공백 기준으로 어절 7개를 만듭니다. 문장 전체 길이 `len(sentence)`는 24인데, 그중 6개가 공백이라 음절은 18개입니다. `replace(\" \", \"\")`로 공백을 지운 뒤 세면 됩니다.",
        "hints": [
            "어절은 띄어쓰기로 자른 덩어리입니다. 공백을 '아무것도 없는 문자열'로 바꾸면 음절만 남아요.",
            "빈칸은 차례로 `split`, `\"\"`(빈 문자열)입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 음절 n-gram: 형태소 분석기 없이 낱말 조각 잡기
**n-gram**은 연속한 n개 단위의 묶음입니다. 음절 2개씩 묶으면 **음절 bigram**입니다.

```
도서관에서 → 도서, 서관, 관에, 에서
도서관은   → 도서, 서관, 관은
```
두 어절은 문자열로는 다르지만 `도서`, `서관`이라는 조각을 공유합니다. 그래서 음절 n-gram은 형태소 분석기가 없어도 **비슷한 어절끼리 비슷한 특징**을 갖게 해 줍니다. 신조어나 오타에도 잘 버팁니다.

길이 L인 어절의 bigram은 **L − 1개**입니다. 시작 위치 i가 0부터 L − 2까지이니 `range(len(w) - 1)`이고, 한 글자 어절은 bigram이 없습니다.""",
        "title": "어절 하나의 음절 bigram",
        "level": "하",
        "prompt": "- `syllable_bigrams(word)`가 어절 `word`의 음절 bigram 리스트를 돌려주도록 슬라이싱과 범위를 완성하세요. (빈칸 2개)",
        "stub": 'def syllable_bigrams(word):\n    return [word[i:____] for i in range(____)]\n\nprint(syllable_bigrams("도서관에서"))\n',
        "solution": 'def syllable_bigrams(word):\n    return [word[i:i + 2] for i in range(len(word) - 1)]\n\nprint(syllable_bigrams("도서관에서"))\n',
        "check": 'check("도서관에서", syllable_bigrams("도서관에서"), ["도서", "서관", "관에", "에서"])\ncheck("두 글자", syllable_bigrams("책을"), ["책을"])\ncheck("한 글자", syllable_bigrams("책"), [])\n',
        "explain": "`word[i:i + 2]`는 i번째부터 두 글자입니다. `range(len(word))`로 쓰면 마지막 i에서 `word[4:6]`이 한 글자 `'서'`만 돌려주어 bigram이 아닌 조각이 섞입니다. 그래서 끝을 `len(word) - 1`로 줄입니다. 한 글자 어절은 `range(0)`이라 빈 리스트가 됩니다.",
        "hints": [
            "i번째부터 두 글자를 자르려면 끝 위치가 i보다 2 커야 합니다. bigram 개수는 길이보다 하나 적어요.",
            "빈칸은 차례로 `i + 2`, `len(word) - 1`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 말뭉치 전체의 음절 bigram 빈도
여러 문장을 모은 것을 **말뭉치(corpus)** 라고 합니다. 말뭉치의 bigram 빈도를 셀 때 한 가지를 정해야 합니다. **어절 경계를 넘는 bigram을 셀 것인가?**

- 문장 전체(공백 포함)에서 세면 `"다 "`, `"서 "`처럼 공백이 낀 조각이 생깁니다.
- 공백을 지우고 세면 `"서빌"`(도서관에**서** + **빌**린)처럼 실제로는 없는 조각이 생깁니다.

그래서 **어절마다 따로** bigram을 만들고 합칩니다. 중첩 컴프리헨션으로 한 줄에 쓸 수 있습니다.

```python
[b for sen in corpus for w in sen.split() for b in syllable_bigrams(w)]
```
(`for`를 왼쪽부터 바깥 → 안쪽 순서로 읽으면 됩니다.)""",
        "title": "말뭉치의 bigram 빈도표",
        "level": "중",
        "prompt": "- 2번의 `syllable_bigrams`를 써서, `corpus`의 **어절마다** bigram을 만들어 모두 센 `Counter`를 `bigram_counts`에 저장하세요. (빈칸 2개)\n- `total`과 `top3`(빈도 내림차순, 같으면 가나다순)는 이미 작성되어 있습니다.",
        "stub": 'from collections import Counter\n\n' + CORPUS_SRC + '\ndef syllable_bigrams(word):\n    return [word[i:i + 2] for i in range(len(word) - 1)]\n\nbigram_counts = Counter(b for sen in corpus for w in ____ for b in ____)\ntotal = sum(bigram_counts.values())\ntop3 = sorted(bigram_counts.items(), key=lambda kv: (-kv[1], kv[0]))[:3]\nprint(total, top3)\n',
        "solution": 'from collections import Counter\n\n' + CORPUS_SRC + '\ndef syllable_bigrams(word):\n    return [word[i:i + 2] for i in range(len(word) - 1)]\n\nbigram_counts = Counter(b for sen in corpus for w in sen.split() for b in syllable_bigrams(w))\ntotal = sum(bigram_counts.values())\ntop3 = sorted(bigram_counts.items(), key=lambda kv: (-kv[1], kv[0]))[:3]\nprint(total, top3)\n',
        "check": 'check("total", total, 54)\ncheck("top3", top3, [("도서", 3), ("서관", 3), ("책을", 3)])\ncheck("경계를 넘는 조각 없음", bigram_counts["서빌"] + bigram_counts["다 "], 0)\n',
        "explain": "어절마다 bigram을 만들면 모두 54개입니다. 공백을 포함한 문장 전체에서 세면 102개, 공백을 지우고 세면 78개가 되어 경계를 넘는 가짜 조각이 섞입니다. 상위 3개 `도서`, `서관`, `책을`은 모두 3번인데, 앞의 둘은 `도서관`이라는 낱말이 조사와 상관없이 같은 조각을 남긴다는 것을 보여 줍니다. `책을`은 '낱말 + 조사' 조각이라 음절 bigram만으로는 낱말과 조사를 구분하지 못한다는 한계도 함께 보입니다.",
        "hints": [
            "가운데 `for`는 문장 `sen`을 어절로 나누고, 마지막 `for`는 어절 `w`의 bigram을 돕니다.",
            "빈칸은 차례로 `sen.split()`, `syllable_bigrams(w)`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 한글 음절의 구조와 NFD 분해
유니코드에는 완성된 한글 음절 11,172자가 `가`(U+AC00)부터 차례로 들어 있습니다. 개수는 **초성 19 × 중성 21 × 종성 28**(종성 없음 포함)이고, 음절의 코드값은 다음 식으로 정해집니다.

> 코드값 = `0xAC00` + (초성 번호 × 21 + 중성 번호) × 28 + 종성 번호

말로 풀면, 초성이 하나 바뀔 때마다 21 × 28 = 588칸씩, 중성이 하나 바뀔 때마다 28칸씩 건너뛰는 표입니다.

이 규칙이 있어서 유니코드 정규화 **NFD**(분해형)를 쓰면 음절을 초성·중성·종성 자모로 나눌 수 있습니다. 반대로 **NFC**는 다시 합칩니다.

```python
import unicodedata
nfd = unicodedata.normalize("NFD", "한")
len(nfd)                                  # 3 → ㅎ, ㅏ, ㄴ
[hex(ord(c)) for c in nfd]                # ['0x1112', '0x1161', '0x11ab']
unicodedata.normalize("NFC", nfd) == "한"  # True
```
종성이 없는 음절(`다`)은 분해하면 2개, 종성이 있는 음절(`한`)은 3개가 됩니다. 겹받침(`읽`의 ㄺ)도 종성 자모 **하나**입니다.""",
        "title": "자모 개수와 받침 있는 글자",
        "level": "중",
        "prompt": "- `word`를 NFD로 분해해 `jamo`에 저장하세요. (빈칸 1개)\n- `final_syllables(w)`가 **받침(종성)이 있는 음절만** 리스트로 돌려주도록 조건의 숫자를 채우세요. (빈칸 1개)",
        "stub": 'import unicodedata\n\nword = "읽었다"\njamo = unicodedata.normalize("____", word)\nn_jamo = len(jamo)\n\ndef final_syllables(w):\n    return [ch for ch in w if len(unicodedata.normalize("NFD", ch)) == ____]\n\nprint(n_jamo, final_syllables(word))\n',
        "solution": 'import unicodedata\n\nword = "읽었다"\njamo = unicodedata.normalize("NFD", word)\nn_jamo = len(jamo)\n\ndef final_syllables(w):\n    return [ch for ch in w if len(unicodedata.normalize("NFD", ch)) == 3]\n\nprint(n_jamo, final_syllables(word))\n',
        "check": 'check("n_jamo", n_jamo, 8)\ncheck("다시 합치면 원래 글자", unicodedata.normalize("NFC", jamo), "읽었다")\ncheck("읽었다", final_syllables("읽었다"), ["읽", "었"])\ncheck("도서관에서", final_syllables("도서관에서"), ["관"])\n',
        "explain": "`읽`(ㅇ ㅣ ㄺ), `었`(ㅇ ㅓ ㅆ), `다`(ㄷ ㅏ)로 3 + 3 + 2 = 8개입니다. 겹받침 ㄺ과 쌍받침 ㅆ은 각각 종성 자모 하나로 셉니다. NFC를 쓰면 이미 완성형이라 길이가 3 그대로입니다. 받침이 있으면 분해 길이가 3이므로 `== 3`이 조건입니다. 이 성질은 뒤에서 조사 `은/는`, `이/가`, `을/를` 중 어느 쪽이 붙는지(받침 유무) 판단할 때도 씁니다.",
        "hints": [
            "분해형 정규화의 이름은 Normalization Form **D**ecomposed의 머리글자예요. 받침이 있는 음절은 자모가 초성·중성·종성으로 몇 개일까요?",
            "빈칸은 차례로 `NFD`, `3`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 초성만 뽑기
NFD로 분해한 자모는 코드값 구간으로 종류를 알 수 있습니다.

| 종류 | 구간 | 개수 |
|---|---|---|
| 초성 | U+1100 ~ U+1112 | 19 |
| 중성 | U+1161 ~ U+1175 | 21 |
| 종성 | U+11A8 ~ U+11C2 | 27 |

초성 자모(U+1100 `ᄀ`)는 우리가 키보드로 치는 호환 자모(U+3131 `ㄱ`)와 **다른 문자**입니다. 그래서 초성 번호 `ord(ch) - 0x1100`(0~18)을 구한 뒤, 호환 자모를 순서대로 적은 문자열 `"ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ"`에서 그 번호의 글자를 꺼냅니다.

한글이 아닌 글자(영문, 숫자, 공백)는 NFD를 거쳐도 그대로이므로 그대로 남깁니다.""",
        "title": "초성 뽑기 함수",
        "level": "중",
        "prompt": "- `chosung(word)`를 완성하세요: NFD로 분해한 뒤 초성은 호환 자모로 바꾸고, 중성·종성은 버리고, 나머지 글자는 그대로 둡니다. (빈칸 2개: 정규화 형식, 초성 첫 코드값)",
        "stub": 'import unicodedata\n\nCHO = "ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ"\n\ndef chosung(word):\n    out = []\n    for ch in unicodedata.normalize("____", word):\n        if "\\u1100" <= ch <= "\\u1112":\n            out.append(CHO[ord(ch) - ____])\n        elif "\\u1161" <= ch <= "\\u11ff":\n            continue  # 중성·종성은 버린다\n        else:\n            out.append(ch)\n    return "".join(out)\n\nprint(chosung("도서관"), chosung("빅데이터 분석"))\n',
        "solution": 'import unicodedata\n\n' + CHO_FN + '\nprint(chosung("도서관"), chosung("빅데이터 분석"))\n',
        "check": 'check("도서관", chosung("도서관"), "ㄷㅅㄱ")\ncheck("공백 포함", chosung("빅데이터 분석"), "ㅂㄷㅇㅌ ㅂㅅ")\ncheck("영문·쌍자음", chosung("AI 깜짝 퀴즈"), "AI ㄲㅉ ㅋㅈ")\n',
        "explain": "`도`는 NFD로 `ᄃ`(U+1103) + `ㅗ`로 나뉩니다. 0x1103 − 0x1100 = 3이고 `CHO[3]`은 `ㄷ`입니다. 중성·종성 구간은 `continue`로 건너뛰고, `A`, `I`, 공백은 한글 구간이 아니라 그대로 남습니다. 형식을 `NFC`로 쓰면 음절이 분해되지 않아 초성 구간에 걸리는 글자가 없고, 원래 단어가 그대로 나옵니다.",
        "hints": [
            "앞 문제에서 음절을 자모로 나눈 형식을 쓰세요. 초성 번호는 '초성 구간의 첫 코드값'을 빼서 0부터 셉니다.",
            "빈칸은 차례로 `NFD`, `0x1100`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 초성 검색
휴대폰 연락처에서 `ㄷㅅ`만 쳐도 `도서관`이 나오는 기능이 **초성 검색**입니다. 원리는 단순합니다. 후보 단어마다 초성 문자열을 만들어 두고, 사용자가 친 초성과 비교합니다.

어떻게 비교하느냐에 따라 결과가 달라집니다.
- `startswith`: 초성이 **앞에서부터** 맞는 단어 (`ㄷㅅ` → `도서관` O, `보도사진` X)
- `in`: 초성이 **어디든** 들어 있는 단어 (`ㄷㅅ` → `보도사진`도 O)

자동 완성처럼 '쓰기 시작한 말'을 찾을 때는 앞에서부터 맞추는 쪽이 자연스럽습니다.""",
        "title": "초성으로 시작하는 단어 찾기",
        "level": "상",
        "prompt": "- `search(query, words)`를 처음부터 작성하세요: `words` 중 **초성 문자열이 `query`로 시작하는** 단어만, 원래 순서대로 리스트로 돌려줍니다.\n- 5번의 `chosung`은 주어져 있습니다.",
        "stub": 'import unicodedata\n\n' + CHO_FN + '\nwords = ["도서관", "데이터", "독서실", "보도사진", "도시락", "단어장"]\n\ndef search(query, words):\n    # 여기에 작성\n    return None\n\nprint(search("ㄷㅅ", words))\n',
        "solution": 'import unicodedata\n\n' + CHO_FN + '\nwords = ["도서관", "데이터", "독서실", "보도사진", "도시락", "단어장"]\n\ndef search(query, words):\n    return [w for w in words if chosung(w).startswith(query)]\n\nprint(search("ㄷㅅ", words))\n',
        "check": 'check("ㄷㅅ", search("ㄷㅅ", words), ["도서관", "독서실", "도시락"])\ncheck("ㄷㅇ", search("ㄷㅇ", words), ["데이터", "단어장"])\ncheck("없는 초성", search("ㅎ", words), [])\n',
        "explain": "초성 문자열은 차례로 `ㄷㅅㄱ`, `ㄷㅇㅌ`, `ㄷㅅㅅ`, `ㅂㄷㅅㅈ`, `ㄷㅅㄹ`, `ㄷㅇㅈ`입니다. `startswith(\"ㄷㅅ\")`는 세 단어를 고릅니다. `in`으로 비교하면 가운데에 `ㄷㅅ`이 있는 `보도사진`까지 들어와 틀립니다. 실제 서비스에서는 단어가 많으므로 초성 문자열을 미리 계산해 사전에 저장해 두고 검색합니다.",
        "hints": [
            "리스트 컴프리헨션 하나로 됩니다. 조건은 `chosung(w)`가 `query`로 시작하는지예요.",
            "`return [w for w in words if chosung(w).startswith(query)]`",
        ],
    },
    {
        "concept": """\
---
## 🔹 조사 떼기 규칙과 그 한계
형태소 분석기 없이 낱말을 얻는 가장 단순한 방법은 **어절 끝의 조사를 목록으로 떼는 것**입니다. 규칙 두 가지가 꼭 필요합니다.

1. **긴 조사부터 확인한다.** `학교에서는`은 `는`으로도 끝나고 `에서는`으로도 끝납니다. 짧은 `는`부터 떼면 `학교에서`가 남습니다. 같은 이유로 `집으로`는 `로`보다 `으로`를 먼저 봐야 `집`이 됩니다.
2. **줄기가 남아야 뗀다.** 어절 전체가 조사 모양(`이`)이면 떼지 않습니다.

그래도 이 규칙은 **낱말의 일부가 우연히 조사와 같은 경우**를 구별하지 못합니다. `고양이`의 `이`, `가을`의 `을`은 조사가 아니지만 잘려 나갑니다. 이 한계 때문에 다음 수업에서 사전과 통계를 함께 쓰는 형태소 분석기 결과를 봅니다.""",
        "title": "조사 떼기 함수와 틀리는 어절 찾기",
        "level": "상",
        "prompt": "- `strip_josa(eojeol)`를 처음부터 작성하세요: `JOSA`를 **길이가 긴 것부터** 확인해, 어절이 그 조사로 끝나고 떼고 남은 줄기가 1글자 이상이면 줄기를 돌려줍니다. 맞는 조사가 없으면 어절을 그대로 돌려줍니다.\n- `GOLD`는 사람이 정한 정답 줄기입니다. 규칙의 결과가 정답과 **다른** 어절만 원래 순서대로 `errors`에 담으세요.",
        "stub": 'JOSA = ["은", "는", "이", "가", "을", "를", "의", "에", "로", "도", "와", "과", "에서", "에게", "으로", "에서는"]\n\nGOLD = {"도서관에서": "도서관", "학교에서는": "학교", "집으로": "집", "친구에게": "친구",\n        "책을": "책", "고양이": "고양이", "가을": "가을", "나무가": "나무", "이": "이"}\n\ndef strip_josa(eojeol):\n    # 여기에 작성\n    return None\n\nerrors = None  # 여기에 작성\nprint(errors)\n',
        "solution": 'JOSA = ["은", "는", "이", "가", "을", "를", "의", "에", "로", "도", "와", "과", "에서", "에게", "으로", "에서는"]\n\nGOLD = {"도서관에서": "도서관", "학교에서는": "학교", "집으로": "집", "친구에게": "친구",\n        "책을": "책", "고양이": "고양이", "가을": "가을", "나무가": "나무", "이": "이"}\n\ndef strip_josa(eojeol):\n    for j in sorted(JOSA, key=len, reverse=True):\n        if eojeol.endswith(j) and len(eojeol) > len(j):\n            return eojeol[:-len(j)]\n    return eojeol\n\nerrors = [w for w in GOLD if strip_josa(w) != GOLD[w]]\nprint(errors)\n',
        "check": 'check("학교에서는", strip_josa("학교에서는"), "학교")\ncheck("집으로", strip_josa("집으로"), "집")\ncheck("이", strip_josa("이"), "이")\ncheck("조사 없음", strip_josa("오늘"), "오늘")\ncheck("errors", errors, ["고양이", "가을"])\n',
        "explain": "`sorted(JOSA, key=len, reverse=True)`로 `에서는`(3글자) → `에서`·`에게`·`으로`(2글자) → 한 글자 조사 순으로 확인합니다. 목록 순서 그대로 쓰면 `학교에서는`이 `는`에서 먼저 걸려 `학교에서`, `집으로`가 `로`에서 걸려 `집으`가 됩니다. `len(eojeol) > len(j)` 조건이 없으면 `이`가 빈 문자열이 됩니다. 규칙을 다 지켜도 `고양이` → `고양`, `가을` → `가`는 틀립니다. 조사 모양으로 끝나는 낱말인지 알려면 **낱말 사전**이 필요하다는 것, 이것이 형태소 분석기가 필요한 이유입니다.",
        "hints": [
            "`for j in sorted(JOSA, key=len, reverse=True):` 안에서 `eojeol.endswith(j)`이고 줄기가 남으면 `eojeol[:-len(j)]`를 돌려주세요. `errors`는 `GOLD`를 도는 리스트 컴프리헨션입니다.",
            "`if eojeol.endswith(j) and len(eojeol) > len(j): return eojeol[:-len(j)]`, 반복이 끝나면 `return eojeol`. `errors = [w for w in GOLD if strip_josa(w) != GOLD[w]]`",
        ],
    },
]
