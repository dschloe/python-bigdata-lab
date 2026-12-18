SLUG = "np02_indexing"
TITLE = "2. 인덱싱과 슬라이싱"
INTRO = """\
**목표:** 1·2차원 배열에서 원하는 원소·행·열·부분 블록을 꺼내고, 불리언 마스크와 팬시 인덱싱으로 조건에 맞는 값을 고르며, 복사와 뷰의 차이를 이해합니다.
**진행 방식 (DataCamp 스타일):**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. 코드 셀의 `____` 빈칸을 채워 완성합니다. (상 난이도는 처음부터 직접 작성)
3. 바로 아래 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 계속 틀리면 힌트가 더 구체적이 됩니다.

**예상 시간:** 40분"""

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 1차원 인덱싱과 간격 슬라이스
인덱스는 0부터 세고, `-1`은 마지막 원소입니다. 슬라이스 `a[시작:끝:간격]`은 끝을 포함하지 않으며, 생략한 자리는 "처음부터"·"끝까지"를 뜻합니다. 간격을 `-1`로 주면 뒤집힙니다.

```python
import numpy as np

a = np.array([5, 6, 7, 8, 9])
a[-2]       # 8
a[::2]      # [5 7 9]
a[::-1]     # [9 8 7 6 5]
```""",
        "title": "한 칸씩 건너뛰고 뒤집기",
        "level": "하",
        "prompt": "- `levels`는 10부터 100까지 10씩 커지는 배열입니다.\n- 뒤에서 두 번째 값을 `second_last`에 저장하세요. (빈칸 1개)\n- 처음부터 세 칸 간격으로 고른 값을 `every3`에 저장하세요. (빈칸 1개)\n- 순서를 뒤집은 배열을 `reversed_levels`에 저장하세요. (빈칸 1개)",
        "stub": "import numpy as np\n\nlevels = np.arange(10, 101, 10)\nsecond_last = levels[____]\nevery3 = levels[::____]\nreversed_levels = levels[::____]\n",
        "solution": "import numpy as np\n\nlevels = np.arange(10, 101, 10)\nsecond_last = levels[-2]\nevery3 = levels[::3]\nreversed_levels = levels[::-1]\n",
        "check": 'check("second_last", int(second_last), 90)\ncheck("every3", every3.tolist(), [10, 40, 70, 100])\ncheck("reversed_levels", reversed_levels.tolist(), [100, 90, 80, 70, 60, 50, 40, 30, 20, 10])\n',
        "explain": "음수 인덱스는 뒤에서 셉니다(`-1`이 마지막, `-2`가 그 앞). `[::3]`은 인덱스 0, 3, 6, 9를 고르므로 10, 40, 70, 100이고, `[::-1]`은 간격 -1로 끝에서부터 읽어 뒤집습니다.",
        "hints": [
            "뒤에서 두 번째는 음수 인덱스로 씁니다. 슬라이스의 셋째 자리는 간격이고, 음수 간격은 거꾸로 읽습니다.",
            "빈칸은 차례로 `-2`, `3`, `-1`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 2차원 인덱싱: `m[행, 열]`
2차원 배열은 쉼표로 행과 열을 함께 지정합니다. 각 자리에 슬라이스를 쓰면 **부분 블록**을 잘라 낼 수 있습니다.

```python
m = np.arange(1, 10).reshape(3, 3)   # [[1 2 3] [4 5 6] [7 8 9]]
m[2, 0]        # 7
m[:2, 1:]      # [[2 3] [5 6]]  앞 두 행, 둘째 열부터
```
`m[2][0]`처럼 써도 같은 값이 나오지만, `m[2, 0]`이 한 번에 찾아가는 numpy다운 표기입니다.""",
        "title": "원소 하나와 가운데 블록",
        "level": "하",
        "prompt": "- `board`는 1~20을 4행 5열로 놓은 배열입니다.\n- 셋째 행, 넷째 열의 원소를 `cell`에 저장하세요. (빈칸 2개)\n- 둘째·셋째 행과 둘째~넷째 열이 만나는 **2행 3열 블록**을 `center`에 저장하세요. (빈칸 2개)",
        "stub": "board = np.arange(1, 21).reshape(4, 5)\ncell = board[____, ____]\ncenter = board[____, ____]\n",
        "solution": "board = np.arange(1, 21).reshape(4, 5)\ncell = board[2, 3]\ncenter = board[1:3, 1:4]\n",
        "check": 'check("cell", int(cell), 14)\ncheck("center", center.tolist(), [[7, 8, 9], [12, 13, 14]])\n',
        "explain": "셋째 행은 인덱스 2, 넷째 열은 인덱스 3이라 `board[2, 3]`은 14입니다. 둘째·셋째 행은 `1:3`, 둘째~넷째 열은 `1:4`로, 슬라이스의 끝은 포함되지 않으니 '마지막 인덱스 + 1'을 씁니다.",
        "hints": [
            "사람이 세는 '셋째'는 인덱스 2입니다. 행 1~2를 고르는 슬라이스는 `1:3`처럼 끝을 하나 더 크게 씁니다.",
            "빈칸은 차례로 `2`, `3`, `1:3`, `1:4`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 불리언 마스크와 조건 결합 `&`, `|`, `~`
조건식은 원소마다 True/False를 담은 배열(마스크)을 만들고, `a[마스크]`는 True 자리의 값만 고릅니다. 조건을 여러 개 묶을 때는 `and`/`or`가 아니라 `&`(그리고), `|`(또는), `~`(아니다)를 쓰고, **각 조건을 괄호로 감쌉니다.**

```python
x = np.array([3, 12, 7, 20])
x[(x > 5) & (x < 15)]      # [12  7]
x[(x < 5) | (x > 15)]      # [ 3 20]
x[~(x > 10)]               # [3 7]
```""",
        "title": "범위 안과 범위 밖 고르기",
        "level": "중",
        "prompt": "- `readings`는 센서 측정값입니다.\n- 10 이상 25 이하인 값만 `inside`에 저장하세요. (빈칸 2개)\n- 5 미만이거나 30 초과인 값만 `outside`에 저장하세요. (빈칸 1개)",
        "stub": "readings = np.array([3, 18, 7, 25, 12, 31, 30, 40])\ninside = readings[(readings >= 10) ____ (readings <= ____)]\noutside = readings[(readings < 5) ____ (readings > 30)]\n",
        "solution": "readings = np.array([3, 18, 7, 25, 12, 31, 30, 40])\ninside = readings[(readings >= 10) & (readings <= 25)]\noutside = readings[(readings < 5) | (readings > 30)]\n",
        "check": 'check("inside", inside.tolist(), [18, 25, 12])\ncheck("outside", outside.tolist(), [3, 31, 40])\n',
        "explain": "`&`는 두 마스크가 모두 True인 자리, `|`는 하나라도 True인 자리를 고릅니다. `&`가 `>=`보다 먼저 계산되기 때문에 괄호를 빼면 `readings >= (10 & readings) <= 25`처럼 묶여, 배열의 참·거짓을 한 번에 판단할 수 없다는 오류(ValueError)가 납니다. 경계값도 확인하세요. 25는 '25 이하'라 `inside`에 들어가고, 30은 '30 초과'가 아니라 `outside`에 들어가지 않습니다. 결과는 원래 순서를 유지합니다.",
        "hints": [
            "'그리고'는 `&`, '또는'은 `|`입니다. 상한 값은 문제에 적힌 숫자를 넣습니다.",
            "빈칸은 차례로 `&`, `25`, `|`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 마스크로 값 바꾸기
마스크는 고를 때뿐 아니라 **대입할 때**도 씁니다. `a[조건] = 값`은 조건에 맞는 자리만 바꿉니다. 원본을 지키고 싶으면 먼저 `.copy()`로 복사본을 만듭니다.

```python
t = np.array([2, -1, 5, -3])
t2 = t.copy()
t2[t2 < 0] = 0     # t2 = [2 0 5 0], t는 그대로
```""",
        "title": "음수를 0으로, 원본은 그대로",
        "level": "중",
        "prompt": "- `changes`는 하루 재고 변화량입니다. 원본을 복사해 `clipped`를 만드세요. (빈칸 1개)\n- `clipped`에서 음수인 자리를 모두 0으로 바꾸세요. (빈칸 2개)",
        "stub": "changes = np.array([4, -2, 7, -5, 0, 3, -1])\nclipped = changes.____()\nclipped[clipped ____ 0] = ____\n",
        "solution": "changes = np.array([4, -2, 7, -5, 0, 3, -1])\nclipped = changes.copy()\nclipped[clipped < 0] = 0\n",
        "check": 'check("clipped", clipped.tolist(), [4, 0, 7, 0, 0, 3, 0])\ncheck("changes 원본 유지", changes.tolist(), [4, -2, 7, -5, 0, 3, -1])\n',
        "explain": "`clipped < 0`이 음수 자리만 True인 마스크이고, 거기에 0을 대입하면 그 자리만 바뀝니다. `.copy()` 없이 `clipped = changes`라고 쓰면 같은 배열에 이름만 하나 더 붙은 것이라 원본도 함께 바뀝니다.",
        "hints": [
            "복사본을 만드는 메서드는 `copy`입니다. 음수는 '0보다 작다'입니다.",
            "빈칸은 차례로 `copy`, `<`, `0`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 팬시 인덱싱: 위치 목록으로 고르기
대괄호 안에 **인덱스 리스트**를 넣으면 그 위치의 값을 원하는 순서대로 모읍니다. 같은 인덱스를 여러 번 써도 됩니다. 2차원 배열에서 `m[[0, 2]]`는 0행과 2행을 고릅니다.

```python
a = np.array([10, 20, 30, 40])
a[[3, 0, 0]]       # [40 10 10]
m = np.arange(6).reshape(3, 2)
m[[2, 0]]          # [[4 5] [0 1]]
```""",
        "title": "번호표로 물건 꺼내기",
        "level": "중",
        "prompt": "- `stock`은 창고 칸 0~5에 든 상품 개수입니다. 주문서 `order`의 순서대로 개수를 꺼내 `picked`에 저장하세요. (빈칸 1개)\n- `shelf`는 3행 4열 진열대입니다. 셋째 행과 첫째 행을 이 순서로 고른 배열을 `rows_31`에 저장하세요. (빈칸 1개)",
        "stub": "stock = np.array([12, 0, 7, 33, 5, 18])\norder = [3, 5, 3, 0]\npicked = stock[____]\n\nshelf = np.arange(12).reshape(3, 4)\nrows_31 = shelf[____]\n",
        "solution": "stock = np.array([12, 0, 7, 33, 5, 18])\norder = [3, 5, 3, 0]\npicked = stock[order]\n\nshelf = np.arange(12).reshape(3, 4)\nrows_31 = shelf[[2, 0]]\n",
        "check": 'check("picked", picked.tolist(), [33, 18, 33, 12])\ncheck("rows_31", rows_31.tolist(), [[8, 9, 10, 11], [0, 1, 2, 3]])\n',
        "explain": "인덱스 리스트를 넣으면 결과는 리스트의 순서·길이를 그대로 따릅니다. 그래서 3번 칸을 두 번 고르면 33이 두 번 나옵니다. `shelf[[2, 0]]`처럼 대괄호가 두 겹인 것에 주의하세요. `shelf[2, 0]`은 원소 하나(8)입니다.",
        "hints": [
            "첫 빈칸에는 이미 만들어 둔 인덱스 리스트 변수를, 둘째 빈칸에는 행 번호를 담은 리스트를 넣습니다.",
            "빈칸은 차례로 `order`, `[2, 0]`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 복사(copy)와 뷰(view)
**슬라이스는 원본 메모리를 함께 쓰는 뷰**입니다. 뷰를 고치면 원본도 바뀝니다. 반대로 **마스크·팬시 인덱싱은 새 배열(복사본)** 을 만듭니다. 메모리를 공유하는지는 `np.shares_memory(a, b)`로 확인할 수 있습니다.

```python
a = np.arange(5)
s = a[1:3]
s[0] = 99          # a = [ 0 99  2  3  4]  원본이 바뀜
f = a[[1, 2]]
f[0] = -1          # a는 그대로
```
큰 배열을 슬라이스할 때 메모리를 아끼려고 이렇게 설계되어 있습니다.""",
        "title": "뷰를 고치면 원본도 바뀐다",
        "level": "중",
        "prompt": "- `src`의 앞 세 칸 슬라이스를 `view_part`로 두고, 그 첫 원소를 100으로 바꾸세요. 이때 `src`가 어떻게 되는지 예상해 보세요. (빈칸 1개)\n- `keep`의 앞 세 칸을 **복사본**으로 떼어 `copy_part`로 두고, 그 첫 원소를 100으로 바꾸세요. (빈칸 1개)\n- `src`와 `view_part`가 메모리를 공유하는지를 `shared`에 저장하세요. (빈칸 1개)",
        "stub": "src = np.arange(6)\nview_part = src[:3]\nview_part[0] = 100\n\nkeep = np.arange(6)\ncopy_part = keep[:3].____()\ncopy_part[0] = 100\n\nshared = np.____(src, ____)\n",
        "solution": "src = np.arange(6)\nview_part = src[:3]\nview_part[0] = 100\n\nkeep = np.arange(6)\ncopy_part = keep[:3].copy()\ncopy_part[0] = 100\n\nshared = np.shares_memory(src, view_part)\n",
        "check": 'check("src (뷰를 고친 뒤)", src.tolist(), [100, 1, 2, 3, 4, 5])\ncheck("keep (복사본을 고친 뒤)", keep.tolist(), [0, 1, 2, 3, 4, 5])\ncheck("shared", bool(shared), True)\n',
        "explain": "`src[:3]`은 뷰라서 `view_part[0] = 100`이 `src[0]`을 바꿉니다. `.copy()`로 떼어 낸 `copy_part`는 독립된 배열이라 `keep`은 그대로입니다. 함수 안에서 받은 배열의 일부를 고칠 때 이 차이 때문에 원본이 망가지는 일이 흔합니다.",
        "hints": [
            "독립된 배열을 만드는 메서드는 `copy`, 메모리 공유를 확인하는 함수는 `np.shares_memory`입니다. 셋째 빈칸에는 비교할 다른 배열 이름을 씁니다.",
            "빈칸은 차례로 `copy`, `shares_memory`, `view_part`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 종합: 조건으로 행 고르고, 열 고르고, 원본 지키기
- `np.flatnonzero(마스크)`는 True인 자리의 **인덱스 배열**을 줍니다.
- 행을 고른 뒤 열을 고르려면 `m[행들][:, 열들]`처럼 두 번에 나눠 쓰면 헷갈리지 않습니다.

```python
m = np.array([[5, 1], [8, 2], [3, 9]])
idx = np.flatnonzero(m[:, 0] > 4)    # [0 1]
m[idx][:, [1]]                       # [[1] [2]]
```""",
        "title": "성적표에서 조건 학생 고르기",
        "level": "상",
        "prompt": "- `scores`는 학생 4명(행) × 과목 5개(열) 점수입니다. (처음부터 직접 작성)\n- ① 첫째 과목이 60점 이상인 학생의 행 번호를 `ok_rows`에 배열(리스트도 됨)로 저장하세요.\n- ② 그 학생들의 둘째·넷째 과목 점수만 담은 배열을 `ok_sub`에 저장하세요.\n- ③ `scores`의 복사본 `floored`를 만들고, 60점 미만을 모두 60으로 올리세요. `scores`는 바뀌면 안 됩니다.",
        "stub": "scores = np.array([[55, 80, 72, 90, 64],\n                   [60, 52, 61, 58, 70],\n                   [88, 91, 79, 85, 93],\n                   [67, 59, 74, 70, 62]])\n# 직접 작성\nok_rows = None\nok_sub = None\nfloored = None\n",
        "solution": "scores = np.array([[55, 80, 72, 90, 64],\n                   [60, 52, 61, 58, 70],\n                   [88, 91, 79, 85, 93],\n                   [67, 59, 74, 70, 62]])\nok_rows = np.flatnonzero(scores[:, 0] >= 60)\nok_sub = scores[ok_rows][:, [1, 3]]\nfloored = scores.copy()\nfloored[floored < 60] = 60\n",
        "check": 'check("① ok_rows", np.asarray(ok_rows).tolist(), [1, 2, 3])\ncheck("② ok_sub", ok_sub.tolist(), [[52, 58], [91, 85], [59, 70]])\ncheck("③ floored", floored.tolist(), [[60, 80, 72, 90, 64], [60, 60, 61, 60, 70], [88, 91, 79, 85, 93], [67, 60, 74, 70, 62]])\ncheck("③ scores 원본 합", int(scores.sum()), 1430)\n',
        "explain": "첫째 열은 `scores[:, 0]`이고 60 이상인 학생은 인덱스 1·2·3인 행(둘째~넷째 학생)입니다. 둘째 학생은 딱 60점이라 '이상'에 들어갑니다(`> 60`으로 쓰면 빠집니다). 그 행들에서 열 1과 3을 팬시 인덱싱으로 고르면 `[[52, 58], [91, 85], [59, 70]]`입니다. 마지막으로 복사본에만 마스크 대입을 해서 60 미만 4개 값(모두 합쳐 16점)이 올라가고 원본 합 1430은 그대로입니다.",
        "hints": [
            "① 첫째 열 `scores[:, 0] >= 60`을 `np.flatnonzero`에 넣으세요. ② `scores[ok_rows]`로 행을 고른 뒤 `[:, [1, 3]]`. ③ `.copy()` 후 `floored[floored < 60] = 60`.",
            "`ok_rows = np.flatnonzero(scores[:, 0] >= 60)`, `ok_sub = scores[ok_rows][:, [1, 3]]`, `floored = scores.copy()`, `floored[floored < 60] = 60`",
        ],
    },
]
