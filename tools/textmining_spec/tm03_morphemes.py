SLUG = "tm03_morphemes"
TITLE = "3. 한국어 토큰화 ②: 형태소 표와 통계로 단어 찾기"
INTRO = """\
**목표:** 형태소 분석 결과인 `(형태, 품사)` 표에서 명사·용언을 골라 빈도와 문서 빈도를 세고, 사전 없이 말뭉치 통계만으로 단어 경계를 찾는 **응집 점수(cohesion)** 를 직접 계산하고, 새 문장의 **미등록어(OOV) 비율**을 잽니다. 표준 라이브러리만 씁니다.
**데이터 안내:** 형태소 분석기(kiwipiepy 등)는 브라우저 파이썬에서 돌리기에 너무 무겁습니다. 그래서 이 수업은 분석기가 낸 결과 모양을 흉내 내어 **직접 만든 작은 형태소 표**(문장도 새로 쓴 것)를 씁니다. 실제 분석기는 받침 `ㄴ`을 종성 자모 `ᆫ`으로 적지만, 여기서는 읽기 쉽게 `ㄴ`으로 적었습니다.
**진행 방식 (DataCamp 스타일):**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. 코드 셀의 `____` 빈칸을 채워 완성합니다. (상 난이도는 처음부터 직접 작성)
3. 바로 아래 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 계속 틀리면 힌트가 더 구체적이 됩니다.

**예상 시간:** 55분"""

MORPHS_SRC = '''MORPHS = [
    [("민지", "NNP"), ("는", "JX"), ("책", "NNG"), ("소개", "NNG"), ("를", "JKO"), ("읽", "VV"), ("고", "EC"),
     ("책", "NNG"), ("두", "MM"), ("권", "NNB"), ("을", "JKO"), ("빌리", "VV"), ("었", "EP"), ("다", "EF"), (".", "SF")],
    [("민지", "NNP"), ("는", "JX"), ("주말", "NNG"), ("마다", "JX"), ("동네", "NNG"), ("도서관", "NNG"), ("에서", "JKB"),
     ("책", "NNG"), ("을", "JKO"), ("읽", "VV"), ("어", "EC"), ("보", "VX"), ("ㄴ다", "EF"), (".", "SF")],
    [("새로", "MAG"), ("생기", "VV"), ("ㄴ", "ETM"), ("카페", "NNG"), ("는", "JX"), ("조용", "XR"), ("하", "XSA"),
     ("고", "EC"), ("커피", "NNG"), ("가", "JKS"), ("맛있", "VA"), ("다", "EF"), (".", "SF")],
    [("도서관", "NNG"), ("카페", "NNG"), ("에서", "JKB"), ("민지", "NNP"), ("가", "JKS"), ("친구", "NNG"), ("를", "JKO"),
     ("만나", "VV"), ("았", "EP"), ("다", "EF"), (".", "SF")],
    [("책값", "NNG"), ("이", "JKS"), ("비싸", "VA"), ("어서", "EC"), ("도서관", "NNG"), ("을", "JKO"), ("자주", "MAG"),
     ("이용", "NNG"), ("하", "XSV"), ("ㄴ다", "EF"), (".", "SF")],
    [("열람실", "NNG"), ("자리", "NNG"), ("가", "JKS"), ("넓", "VA"), ("어서", "EC"), ("공부", "NNG"), ("하", "XSV"),
     ("기", "ETN"), ("좋", "VA"), ("다", "EF"), (".", "SF")],
]
'''

EOJ_SRC = '''# 짧은 가게 후기들을 어절로 나눈 것 (직접 쓴 문장)
EOJEOLS = ["가성비가", "좋아요", "가성비는", "최고예요", "가격은", "조금", "비싸도", "가성비를", "따지면", "만족",
           "가게가", "넓고", "가성비도", "괜찮아요", "가방을", "두고", "가도", "가성비가", "정말", "좋아요"]
'''

PREFIX_FN = '''def prefix_counts(eojeols):
    c = Counter()
    for w in eojeols:
        for i in range(1, len(w) + 1):
            c[w[:i]] += 1
    return c
'''

COHESION_FN = '''def cohesion(w):
    return (pc[w] / pc[w[0]]) ** (1 / (len(w) - 1))
'''

NEW_SRC = '''NEW = [
    [("민지", "NNP"), ("는", "JX"), ("갓생", "NNG"), ("루틴", "NNG"), ("을", "JKO"), ("도서관", "NNG"), ("에서", "JKB"),
     ("시작", "NNG"), ("하", "XSV"), ("었", "EP"), ("다", "EF"), (".", "SF")],
    [("스터디", "NNG"), ("카페", "NNG"), ("는", "JX"), ("갓생", "NNG"), ("러", "XSN"), ("에게", "JKB"), ("좋", "VA"),
     ("다", "EF"), ("!", "SF")],
]
'''

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 형태소와 품사 표
**형태소(morpheme)** 는 뜻을 가진 가장 작은 단위입니다. `책을`은 `책`(명사) + `을`(조사), `읽었다`는 `읽`(동사 어간) + `었`(과거) + `다`(끝)입니다. 형태소 분석기는 문장을 형태소로 나누고 **품사 태그**를 붙여 `(형태, 품사)` 목록을 돌려줍니다. 한국어 분석기들은 대부분 세종 말뭉치 품사 체계를 씁니다.

| 태그 | 뜻 | 태그 | 뜻 |
|---|---|---|---|
| NNG | 일반 명사 | JKS / JKO / JKB | 주격 / 목적격 / 부사격 조사 |
| NNP | 고유 명사 | JX | 보조사(은·는·도·마다) |
| NNB | 의존 명사(권, 개, 것) | EP / EC / EF | 선어말 / 연결 / 종결 어미 |
| VV | 동사 | ETM / ETN | 관형형 / 명사형 전성 어미 |
| VA | 형용사 | XSV / XSA | 동사·형용사 파생 접미사(하) |
| VX | 보조 용언(읽어 **보**다) | MAG / MM | 일반 부사 / 관형사 |
| XR | 어근 | SF | 마침표·물음표·느낌표 |

텍스트 분석에서 내용을 가장 잘 나타내는 것은 보통 **명사**입니다. 이 트랙에서 '명사'는 **일반 명사(NNG)와 고유 명사(NNP)** 로 정합니다. 의존 명사(NNB)는 혼자 뜻이 약해서 뺍니다.""",
        "title": "한 문장에서 명사 고르기",
        "level": "하",
        "prompt": "- `MORPHS[0]`(첫 문장)에서 품사가 `NOUN_TAGS`에 들어 있는 형태만 차례대로 `nouns`에 담으세요. (빈칸 2개)",
        "stub": MORPHS_SRC + '\nNOUN_TAGS = {"NNG", "NNP"}\n\nnouns = [form for form, tag in MORPHS[0] if ____ in ____]\nprint(nouns)\n',
        "solution": MORPHS_SRC + '\nNOUN_TAGS = {"NNG", "NNP"}\n\nnouns = [form for form, tag in MORPHS[0] if tag in NOUN_TAGS]\nprint(nouns)\n',
        "check": 'check("nouns", nouns, ["민지", "책", "소개", "책"])\n',
        "explain": "첫 문장(민지는 책 소개를 읽고 책 두 권을 빌렸다.)의 명사는 `민지`(NNP), `책`, `소개`, `책`(NNG)입니다. `tag == \"NNG\"`만 쓰면 고유 명사 `민지`가 빠지고, `tag.startswith(\"NN\")`으로 쓰면 의존 명사 `권`(NNB)까지 들어옵니다. 어떤 품사를 남길지는 분석 목적에 따라 **집합으로 명시**해 두는 편이 안전합니다.",
        "hints": [
            "`for form, tag in ...`로 튜플을 풀었으니, 품사 `tag`가 명사 태그 집합 안에 있는지 확인하세요.",
            "빈칸은 차례로 `tag`, `NOUN_TAGS`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 용언의 기본형 만들기
동사(VV)와 형용사(VA)를 묶어 **용언**이라고 합니다. 분석기는 용언의 **어간**만 형태로 돌려줍니다. `읽었다`는 `읽` + `었` + `다`, `좋다`는 `좋` + `다`입니다. 사전에 실리는 모양(**기본형**)은 어간 뒤에 `다`를 붙인 것입니다.

```python
("읽", "VV")  →  "읽다"
("맛있", "VA") →  "맛있다"
```
보조 용언(VX, `읽어 보다`의 `보`)은 앞 동사에 기대는 말이라 여기서는 뺍니다. 또 `이용하다`처럼 **명사 + 하(XSV)** 로 분석되는 말은 VV가 아니라서 이 규칙으로는 나오지 않습니다. 분석기 결과를 쓸 때는 이런 **태그 규칙의 경계**를 알고 있어야 합니다.""",
        "title": "동사·형용사의 기본형 목록",
        "level": "하",
        "prompt": "- 모든 문장을 돌며 품사가 `VV` 또는 `VA`인 형태에 `\"다\"`를 붙인 기본형을, **처음 나온 순서대로 중복 없이** `predicates`에 담으세요. (빈칸 2개)",
        "stub": MORPHS_SRC + '\npredicates = []\nfor sent in MORPHS:\n    for form, tag in sent:\n        if tag in ____:\n            base = form + "다"\n            if base not in ____:\n                predicates.append(base)\nprint(predicates)\n',
        "solution": MORPHS_SRC + '\npredicates = []\nfor sent in MORPHS:\n    for form, tag in sent:\n        if tag in ("VV", "VA"):\n            base = form + "다"\n            if base not in predicates:\n                predicates.append(base)\nprint(predicates)\n',
        "check": 'check("predicates", predicates, ["읽다", "빌리다", "생기다", "맛있다", "만나다", "비싸다", "넓다", "좋다"])\n',
        "explain": "8개의 기본형이 나옵니다. `tag.startswith(\"V\")`로 쓰면 보조 용언 `보다`(VX)가 끼어들고, 중복 검사를 빼면 `읽다`가 두 번 들어갑니다. `set`으로 중복을 없애면 순서가 사라지므로, 순서가 필요할 때는 이렇게 리스트에 `not in`으로 확인하며 넣거나 `dict.fromkeys(...)`를 씁니다. `이용하다`, `공부하다`가 빠진 것은 태그 규칙(NNG + XSV)의 결과입니다.",
        "hints": [
            "첫 빈칸은 동사·형용사 태그 두 개를 담은 튜플이에요. 두 번째 빈칸은 지금까지 모은 리스트입니다.",
            "빈칸은 차례로 `(\"VV\", \"VA\")`, `predicates`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 말뭉치 전체의 품사 분포
품사 분포를 보면 말뭉치의 성격을 짐작할 수 있습니다. 명사 비율이 높으면 정보 전달형 글(기사, 보고서), 어미·조사 비율이 높으면 대화체에 가깝습니다. 한국어는 낱말마다 조사·어미가 붙으므로 **형태소 수가 어절 수보다 훨씬 많습니다.**

중첩 리스트(문장 → 형태소)를 한 번에 세려면 두 겹 컴프리헨션을 씁니다.

```python
Counter(tag for sent in MORPHS for form, tag in sent)
```""",
        "title": "품사 빈도와 명사 비율",
        "level": "중",
        "prompt": "- 모든 문장의 품사를 센 `Counter`를 `tag_counts`에 저장하세요. (빈칸 2개)\n- 전체 형태소 수 `n_morphs`와, 명사(NNG·NNP) 비율을 소수 셋째 자리로 반올림한 `noun_ratio`를 구하세요. (빈칸 1개)",
        "stub": 'from collections import Counter\n\n' + MORPHS_SRC + '\ntag_counts = Counter(tag for sent in ____ for form, tag in ____)\nn_morphs = sum(tag_counts.values())\nnoun_ratio = round((tag_counts["NNG"] + tag_counts[____]) / n_morphs, 3)\nprint(n_morphs, noun_ratio, tag_counts.most_common(3))\n',
        "solution": 'from collections import Counter\n\n' + MORPHS_SRC + '\ntag_counts = Counter(tag for sent in MORPHS for form, tag in sent)\nn_morphs = sum(tag_counts.values())\nnoun_ratio = round((tag_counts["NNG"] + tag_counts["NNP"]) / n_morphs, 3)\nprint(n_morphs, noun_ratio, tag_counts.most_common(3))\n',
        "check": 'check("n_morphs", n_morphs, 75)\ncheck("NNG", tag_counts["NNG"], 18)\ncheck("noun_ratio", noun_ratio, 0.28)\n',
        "explain": "6문장의 어절은 36개인데 형태소는 75개로 두 배가 넘습니다. 일반 명사 18개와 고유 명사 3개를 합친 21개가 75개 중 28%입니다. `for form, tag in MORPHS`처럼 한 겹만 돌면 문장 리스트를 `(form, tag)`로 풀려다 오류가 납니다. 바깥은 문장, 안쪽은 그 문장의 형태소입니다.",
        "hints": [
            "바깥 `for`는 문장 리스트 전체, 안쪽 `for`는 문장 하나 `sent`를 돕니다. 명사는 NNG와 고유 명사 태그예요.",
            "빈칸은 차례로 `MORPHS`, `sent`, `\"NNP\"`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 단어 빈도(TF)와 문서 빈도(DF)
같은 '빈도'라도 두 가지를 구분해야 합니다.

- **단어 빈도(term frequency, TF):** 말뭉치 전체에서 그 단어가 **나온 횟수**
- **문서 빈도(document frequency, DF):** 그 단어가 **들어 있는 문서(여기서는 문장)의 수**

한 문장에 `책`이 두 번 나오면 TF는 2 늘지만 DF는 1만 늘어납니다. DF는 나중에 TF-IDF에서 "여러 문서에 두루 나오는 흔한 단어"를 깎는 데 씁니다. DF를 셀 때는 문장마다 **집합(set)** 으로 중복을 없앤 뒤 세면 됩니다.""",
        "title": "명사의 TF와 DF",
        "level": "중",
        "prompt": "- 명사(NNG·NNP)의 단어 빈도 `tf`는 이미 작성되어 있습니다.\n- 문장마다 명사를 **집합으로** 모아 센 문서 빈도 `df`를 완성하세요. (빈칸 2개)\n- `tf`와 `df`가 **다른** 명사만 가나다순으로 `diff`에 담으세요. (빈칸 1개)",
        "stub": 'from collections import Counter\n\n' + MORPHS_SRC + '\nNOUN_TAGS = {"NNG", "NNP"}\n\ntf = Counter(form for sent in MORPHS for form, tag in sent if tag in NOUN_TAGS)\ndf = Counter()\nfor sent in MORPHS:\n    nouns_here = ____(form for form, tag in sent if tag in NOUN_TAGS)\n    df.____(nouns_here)\ndiff = sorted(w for w in tf if ____)\nprint(tf["책"], df["책"], diff)\n',
        "solution": 'from collections import Counter\n\n' + MORPHS_SRC + '\nNOUN_TAGS = {"NNG", "NNP"}\n\ntf = Counter(form for sent in MORPHS for form, tag in sent if tag in NOUN_TAGS)\ndf = Counter()\nfor sent in MORPHS:\n    nouns_here = set(form for form, tag in sent if tag in NOUN_TAGS)\n    df.update(nouns_here)\ndiff = sorted(w for w in tf if tf[w] != df[w])\nprint(tf["책"], df["책"], diff)\n',
        "check": 'check("tf[\'책\']", tf["책"], 3)\ncheck("df[\'책\']", df["책"], 2)\ncheck("df[\'도서관\']", df["도서관"], 3)\ncheck("diff", diff, ["책"])\n',
        "explain": "`책`은 첫 문장에 두 번, 둘째 문장에 한 번 나와 TF는 3이지만, 들어 있는 문장은 두 개라 DF는 2입니다. `도서관`은 세 문장에 한 번씩이라 TF와 DF가 모두 3입니다. `Counter.update`는 받은 원소마다 1씩 더하므로, 집합으로 넘기면 한 문장 안의 중복이 한 번만 세어집니다. 집합 대신 리스트를 넘기면 DF가 TF와 같아져 `diff`가 빈 리스트가 됩니다.",
        "hints": [
            "중복을 없애는 자료형으로 감싸고, `Counter`에 여러 원소를 한꺼번에 더하는 메서드를 쓰세요. 마지막은 두 빈도가 다르다는 조건입니다.",
            "빈칸은 차례로 `set`, `update`, `tf[w] != df[w]`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 사전 없이 단어 찾기 ①: 어절 앞부분(L) 빈도
형태소 분석기의 사전에 없는 **신조어**(예: `가성비`가 처음 나왔을 때)는 어떻게 찾을까요? 한국어 어절은 대체로 **낱말(L) + 조사·어미(R)** 모양이라는 점을 이용합니다. 낱말이 진짜 한 단위라면, 그 낱말까지는 늘 같이 나오고 **그 뒤에 오는 글자는 제각각**입니다(`가성비가`, `가성비는`, `가성비를`, `가성비도`).

이를 재려면 먼저 모든 어절의 **앞부분(prefix)** 을 셉니다. 어절 `가성비가`의 앞부분은 `가`, `가성`, `가성비`, `가성비가`입니다. 가운데나 끝 조각(`성비`, `비가`)은 세지 않는다는 점에 주의하세요. 낱말은 어절의 **앞**에 오기 때문입니다.""",
        "title": "어절 앞부분 빈도 세기",
        "level": "중",
        "prompt": "- `prefix_counts(eojeols)`가 모든 어절의 앞부분(길이 1부터 어절 전체까지)을 센 `Counter`를 돌려주도록 완성하세요. (빈칸 2개)",
        "stub": 'from collections import Counter\n\n' + EOJ_SRC + '\ndef prefix_counts(eojeols):\n    c = Counter()\n    for w in eojeols:\n        for i in range(1, ____):\n            c[____] += 1\n    return c\n\npc = prefix_counts(EOJEOLS)\nprint(pc["가"], pc["가성"], pc["가성비"], pc["가성비가"])\n',
        "solution": 'from collections import Counter\n\n' + EOJ_SRC + '\n' + PREFIX_FN + '\npc = prefix_counts(EOJEOLS)\nprint(pc["가"], pc["가성"], pc["가성비"], pc["가성비가"])\n',
        "check": 'check("가", pc["가"], 9)\ncheck("가성·가성비·가성비가", (pc["가성"], pc["가성비"], pc["가성비가"]), (5, 5, 2))\ncheck("어절 전체도 앞부분", pc["좋아요"], 2)\ncheck("가운데 조각은 세지 않음", pc["성비"], 0)\n',
        "explain": "`가`로 시작하는 어절은 9개, `가성`과 `가성비`로 시작하는 어절은 5개씩, `가성비가`는 2개입니다. `range(1, len(w) + 1)`이어야 어절 전체(`좋아요`)까지 세어집니다. `len(w)`에서 멈추면 전체 어절이 빠집니다. 모든 부분 문자열을 세면 `가`가 12번(가성비**가**, 가게**가** 같은 끝 글자까지)이 되어 다음 문제의 점수가 달라집니다.",
        "hints": [
            "길이 i인 앞부분은 `w[:i]`입니다. i는 1부터 어절 길이까지 포함해야 해요(range의 끝은 포함되지 않음).",
            "빈칸은 차례로 `len(w) + 1`, `w[:i]`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 사전 없이 단어 찾기 ②: 응집 점수(cohesion)
앞부분 `w`(길이 n)의 **응집 점수**는 다음과 같습니다.

> cohesion(w) = ( count(w) ÷ count(w의 첫 글자) ) ^ (1 ÷ (n − 1))

말로 풀면 이렇습니다. 첫 글자로 시작한 어절 중 `w`까지 이어진 비율을 구하고, 글자를 하나 늘릴 때마다 **평균적으로 얼마나 이어졌는지**(n − 1번 늘렸으니 n − 1제곱근, 즉 기하평균)를 봅니다. 1에 가까울수록 글자들이 늘 붙어 다니는 덩어리입니다.

- `가성`: 5/9를 1번 늘림 → 0.556
- `가성비`: 5/9를 2번에 나눠 늘림 → √(5/9) ≈ 0.745
- `가성비가`: 2/9를 3번에 나눠 늘림 → 0.606

점수가 `가성비`에서 가장 높습니다. **응집 점수가 최대인 앞부분을 낱말로 본다**는 것이 이 방법의 핵심입니다. 점수가 같으면 더 긴 앞부분을 고르기로 합니다.""",
        "title": "응집 점수로 낱말 경계 고르기",
        "level": "상",
        "prompt": "- `cohesion(w)`를 위 식대로 작성하세요. (`pc`는 5번의 앞부분 빈도, 길이 2 이상의 `w`만 들어옵니다)\n- `best_word(eojeol)`를 작성하세요: 길이 2부터 어절 전체까지의 앞부분 중 응집 점수가 가장 큰 것을 돌려주고, 점수가 같으면 **더 긴** 앞부분을 고릅니다.",
        "stub": 'from collections import Counter\n\n' + EOJ_SRC + '\n' + PREFIX_FN + '\npc = prefix_counts(EOJEOLS)\n\ndef cohesion(w):\n    # 여기에 작성\n    return None\n\ndef best_word(eojeol):\n    # 여기에 작성\n    return None\n\nprint(best_word("가성비가"), best_word("좋아요"))\n',
        "solution": 'from collections import Counter\n\n' + EOJ_SRC + '\n' + PREFIX_FN + '\npc = prefix_counts(EOJEOLS)\n\n' + COHESION_FN + '\ndef best_word(eojeol):\n    candidates = [eojeol[:i] for i in range(2, len(eojeol) + 1)]\n    return max(candidates, key=lambda w: (cohesion(w), len(w)))\n\nprint(best_word("가성비가"), best_word("좋아요"))\n',
        "check": 'check("cohesion 가성비", round(cohesion("가성비"), 3), 0.745)\ncheck("cohesion 가성비가", round(cohesion("가성비가"), 3), 0.606)\ncheck("가성비가", best_word("가성비가"), "가성비")\ncheck("동점이면 긴 쪽", best_word("좋아요"), "좋아요")\ncheck("가게가", best_word("가게가"), "가게가")\n',
        "explain": "`가성비가`의 후보 점수는 `가성` 0.556, `가성비` 0.745, `가성비가` 0.606이라 `가성비`가 낱말로 뽑힙니다. 지수를 `1 / len(w)`로 쓰면 값이 모두 커지고(`가성비` 0.822) 비교도 달라지니 '늘린 횟수 n − 1'임을 기억하세요. `좋아요`는 `좋아`, `좋아요` 모두 1.0이라 동점 규칙(더 긴 것)으로 `좋아요`가 됩니다. `max`는 같은 값이면 **먼저 나온 것**을 돌려주므로 키에 `len(w)`를 함께 넣었습니다. `가게가`는 말뭉치에 한 번뿐이라 통계가 부족해 통째로 뽑힙니다. 이 방법은 **자주 나온 말일수록 정확**하다는 한계가 있습니다.",
        "hints": [
            "`cohesion`은 `(pc[w] / pc[w[0]]) ** (1 / (len(w) - 1))` 모양입니다. `best_word`는 후보 리스트를 만들고 `max(..., key=...)`로 고르세요. 키를 튜플 (점수, 길이)로 주면 동점일 때 긴 쪽이 이깁니다.",
            "`return (pc[w] / pc[w[0]]) ** (1 / (len(w) - 1))` / `candidates = [eojeol[:i] for i in range(2, len(eojeol) + 1)]`, `return max(candidates, key=lambda w: (cohesion(w), len(w)))`",
        ],
    },
    {
        "concept": """\
---
## 🔹 미등록어(OOV) 비율
분석기나 모형이 아는 형태의 목록을 **어휘(vocabulary)** 라고 합니다. 새 문장에 어휘에 없는 형태가 나오면 **미등록어(out-of-vocabulary, OOV)** 입니다. OOV가 많으면 분석 결과를 믿기 어렵습니다. 신조어(`갓생`)뿐 아니라 **평범하지만 우리 말뭉치에 없던 말**(`시작`)도 OOV입니다. 말뭉치가 작을수록 OOV가 많아집니다.

OOV 비율은 보통 **토큰 기준**으로 잽니다.

> OOV 비율 = 어휘에 없는 토큰 수 ÷ 전체 토큰 수

같은 OOV가 두 번 나오면 두 번 셉니다. 문장부호(품사가 `S`로 시작)는 분석 대상이 아니므로 **분자와 분모 모두에서 뺍니다.**

다음 수업의 BPE는 이 OOV 문제를 "낱말을 더 작은 조각으로 쪼개서" 해결하는 방법입니다.""",
        "title": "새 문장의 OOV 비율",
        "level": "상",
        "prompt": "- `MORPHS`에서 문장부호(품사가 `S`로 시작)를 뺀 모든 형태의 집합 `vocab`을 만드세요.\n- `NEW`의 토큰 중 문장부호를 뺀 토큰들로 OOV 비율을 소수 셋째 자리로 반올림해 `oov_rate`에 저장하세요.\n- OOV 형태를 **처음 나온 순서대로 중복 없이** `oov_forms`에 담으세요. (모두 처음부터 직접 작성)",
        "stub": MORPHS_SRC + '\n' + NEW_SRC + '\nvocab = None       # 여기에 작성\noov_rate = None\noov_forms = None\nprint(oov_rate, oov_forms)\n',
        "solution": MORPHS_SRC + '\n' + NEW_SRC + '\nvocab = {form for sent in MORPHS for form, tag in sent if not tag.startswith("S")}\ntokens = [form for sent in NEW for form, tag in sent if not tag.startswith("S")]\noov = [form for form in tokens if form not in vocab]\noov_rate = round(len(oov) / len(tokens), 3)\noov_forms = list(dict.fromkeys(oov))\nprint(oov_rate, oov_forms)\n',
        "check": 'check("vocab 크기", len(vocab), 45)\ncheck("oov_rate", oov_rate, 0.368)\ncheck("oov_forms", oov_forms, ["갓생", "루틴", "시작", "스터디", "러", "에게"])\n',
        "explain": "문장부호를 뺀 새 토큰은 19개이고, 그중 `갓생`(2번), `루틴`, `시작`, `스터디`, `러`, `에게`가 어휘에 없어 OOV 토큰은 7개, 비율은 7/19 ≈ 0.368입니다. 서로 다른 형태(6개)로 나누면 토큰 기준이 아니게 되고, 문장부호를 분모에 넣으면 `.`, `!`까지 OOV로 잡혀 9/21 ≈ 0.429가 됩니다. `dict.fromkeys`는 순서를 지키며 중복을 없애는 관용구입니다. 조사 `에게`처럼 흔한 기능어도 작은 말뭉치에서는 OOV가 된다는 점이 눈여겨볼 부분입니다.",
        "hints": [
            "세 줄이면 됩니다: 문장부호를 뺀 `vocab` 집합, 문장부호를 뺀 새 토큰 리스트, 그중 `vocab`에 없는 것. 비율은 OOV 토큰 수 ÷ 새 토큰 수입니다.",
            '`vocab = {form for sent in MORPHS for form, tag in sent if not tag.startswith("S")}`, `tokens = [form for sent in NEW for form, tag in sent if not tag.startswith("S")]`, `oov = [f for f in tokens if f not in vocab]`, `oov_rate = round(len(oov) / len(tokens), 3)`, `oov_forms = list(dict.fromkeys(oov))`',
        ],
    },
]
