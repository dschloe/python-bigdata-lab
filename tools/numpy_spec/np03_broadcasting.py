SLUG = "np03_broadcasting"
TITLE = "3. 벡터 연산과 브로드캐스팅"
INTRO = """\
**목표:** 반복문 없이 배열 전체를 한 번에 계산하는 원소별 연산을 익히고, 모양이 다른 배열이 맞춰지는 브로드캐스팅 규칙과 `axis` 인자를 이해해 정규화까지 해 봅니다.
**진행 방식 (DataCamp 스타일):**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. 코드 셀의 `____` 빈칸을 채워 완성합니다. (상 난이도는 처음부터 직접 작성)
3. 바로 아래 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 계속 틀리면 힌트가 더 구체적이 됩니다.

**예상 시간:** 45분"""

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 원소별 연산 (벡터화)
모양이 같은 두 배열에 `+ - * / **`를 쓰면 **같은 자리끼리** 계산합니다. 파이썬 리스트였다면 `for`문이 필요했던 일을 한 줄로 끝내고, 속도도 훨씬 빠릅니다.

```python
import numpy as np

a = np.array([1, 2, 3])
b = np.array([10, 20, 30])
a + b      # [11 22 33]
a * b      # [10 40 90]
```
리스트에서 `[1, 2] * 2`는 `[1, 2, 1, 2]`(이어 붙이기)이지만, 배열에서는 `[2 4]`(곱하기)라는 점이 다릅니다.""",
        "title": "단가 × 수량 = 금액",
        "level": "하",
        "prompt": "- `price`는 상품 세 개의 단가, `qty`는 산 개수입니다.\n- 상품별 금액 배열을 `amount`에 저장하세요. (빈칸 1개)\n- 총액을 `total`에 저장하세요. (빈칸 1개)",
        "stub": "import numpy as np\n\nprice = np.array([1200, 800, 3000])\nqty = np.array([3, 5, 2])\namount = price ____ qty\ntotal = amount.____()\n",
        "solution": "import numpy as np\n\nprice = np.array([1200, 800, 3000])\nqty = np.array([3, 5, 2])\namount = price * qty\ntotal = amount.sum()\n",
        "check": 'check("amount", amount.tolist(), [3600, 4000, 6000])\ncheck("total", int(total), 13600)\n',
        "explain": "`price * qty`는 같은 자리끼리 곱해 `[1200×3, 800×5, 3000×2]`를 만듭니다. 이것을 더하면 총액이고, 사실 이 계산(곱해서 더하기)은 numpy 4. 선형대수 맛보기에서 배울 **내적**과 같습니다.",
        "hints": [
            "같은 자리끼리 곱하는 연산자와 모두 더하는 메서드를 쓰세요.",
            "빈칸은 차례로 `*`, `sum`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 스칼라와 배열, 그리고 유니버설 함수
배열과 숫자 하나(스칼라)를 계산하면 그 숫자가 **모든 원소에 적용**됩니다. 이것이 가장 단순한 브로드캐스팅입니다. `np.sqrt`, `np.exp`, `np.abs` 같은 함수도 원소마다 적용되며, 이런 함수를 유니버설 함수(ufunc)라고 부릅니다.

```python
r = np.array([1.0, 2.0])
r ** 2               # [1. 4.]
np.sqrt([9, 16])     # [3. 4.]
```""",
        "title": "반지름 배열로 원의 넓이와 둘레",
        "level": "하",
        "prompt": "- `radius`의 각 반지름에 대해 원의 넓이(π r²)를 `area`에 저장하세요. (빈칸 2개)\n- 둘레(2π r)를 `circum`에 저장하세요. (빈칸 1개)\n- 원주율은 `np.pi`를 씁니다.",
        "stub": "radius = np.array([1.0, 2.0, 3.0])\narea = np.____ * radius ** ____\ncircum = 2 * np.pi * ____\n",
        "solution": "radius = np.array([1.0, 2.0, 3.0])\narea = np.pi * radius ** 2\ncircum = 2 * np.pi * radius\n",
        "check": 'check("area", np.round(area, 2).tolist(), [3.14, 12.57, 28.27])\ncheck("circum", np.round(circum, 2).tolist(), [6.28, 12.57, 18.85])\n',
        "explain": "`radius ** 2`가 원소마다 제곱하고, 스칼라 `np.pi`가 모든 원소에 곱해집니다. 반지름이 2일 때 넓이와 둘레가 모두 4π ≈ 12.57로 같은 것은 우연이 아니라 πr² = 2πr의 양수 해가 r = 2이기 때문입니다.",
        "hints": [
            "원주율 상수는 `np.pi`, 제곱은 `** 2`입니다. 둘레는 반지름 배열 자체에 2π를 곱합니다.",
            "빈칸은 차례로 `pi`, `2`, `radius`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 브로드캐스팅 규칙
모양이 다른 두 배열도 다음 규칙을 만족하면 계산됩니다.

1. 두 모양을 **오른쪽 끝부터** 한 축씩 비교합니다.
2. 각 축의 길이가 **같거나, 한쪽이 1이면** 통과입니다. (축이 모자란 쪽은 앞에 1이 있다고 봅니다.)
3. 길이 1인 축은 상대 길이만큼 **복제된 것처럼** 계산됩니다.

```python
col = np.array([[1], [2]])      # (2, 1)
row = np.array([10, 20, 30])    # (3,)  → (1, 3)으로 봄
(col + row).shape               # (2, 3)
```
`(2, 3)`과 `(2,)`는 오른쪽 끝이 3과 2로 달라 **오류**가 납니다.""",
        "title": "열 벡터 × 행 벡터로 곱셈표",
        "level": "중",
        "prompt": "- 1~4를 담은 **열 벡터**(모양 `(4, 1)`) `left`를 만드세요. (빈칸 1개)\n- 1~6을 담은 1차원 배열 `top`과 곱해 4행 6열 곱셈표 `table`을 만드세요. (빈칸 1개)",
        "stub": "left = np.arange(1, 5).reshape(____, 1)\ntop = np.arange(1, 7)\ntable = left ____ top\n",
        "solution": "left = np.arange(1, 5).reshape(4, 1)\ntop = np.arange(1, 7)\ntable = left * top\n",
        "check": 'check("table 모양", table.shape, (4, 6))\ncheck("table 마지막 행", table[-1].tolist(), [4, 8, 12, 16, 20, 24])\ncheck("table[2, 4]", int(table[2, 4]), 15)\n',
        "explain": "`(4, 1)`과 `(6,)`을 오른쪽부터 비교하면 1과 6(한쪽이 1 → 통과), 그다음 4와 '없음'(1로 봄 → 통과)이라 결과는 `(4, 6)`입니다. `table[i, j]`는 (i+1)×(j+1)이므로 `table[2, 4]`는 3×5 = 15입니다.",
        "hints": [
            "열 벡터는 행이 여러 개이고 열이 1개입니다. 1~4는 4개입니다. 곱셈표이니 연산자는 곱하기입니다.",
            "빈칸은 차례로 `4`, `*`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 `axis` 인자: 어느 방향으로 접을까
`sum`, `mean`, `max` 같은 집계 함수에 `axis`를 주면 **그 축을 없애며** 계산합니다.

- `axis=0`: 위아래로 접기 → 행이 사라지고 **열마다** 하나씩 남음
- `axis=1`: 좌우로 접기 → 열이 사라지고 **행마다** 하나씩 남음

```python
m = np.array([[1, 2, 3], [4, 5, 6]])   # (2, 3)
m.sum(axis=0)    # [5 7 9]   모양 (3,)
m.sum(axis=1)    # [ 6 15]   모양 (2,)
```
"axis=k를 주면 shape에서 k번째 숫자가 빠진다"로 기억하면 헷갈리지 않습니다.""",
        "title": "매장별·주별 판매량",
        "level": "중",
        "prompt": "- `sales`는 매장 3곳(행) × 4주(열)의 판매량입니다.\n- 매장별 4주 합계를 `per_store`에 저장하세요. (빈칸 1개)\n- 주별 세 매장 합계를 `per_week`에 저장하세요. (빈칸 1개)\n- 매장별 주 평균을 `store_avg`에 저장하세요. (빈칸 1개)",
        "stub": "sales = np.array([[12, 15, 11, 18],\n                  [20, 22, 19, 25],\n                  [ 8,  9, 14, 10]])\nper_store = sales.sum(axis=____)\nper_week = sales.sum(axis=____)\nstore_avg = sales.mean(axis=____)\n",
        "solution": "sales = np.array([[12, 15, 11, 18],\n                  [20, 22, 19, 25],\n                  [ 8,  9, 14, 10]])\nper_store = sales.sum(axis=1)\nper_week = sales.sum(axis=0)\nstore_avg = sales.mean(axis=1)\n",
        "check": 'check("per_store", per_store.tolist(), [56, 86, 41])\ncheck("per_week", per_week.tolist(), [40, 46, 44, 53])\ncheck("store_avg", store_avg.tolist(), [14.0, 21.5, 10.25])\n',
        "explain": "매장은 행이므로 매장마다 하나씩 남기려면 열을 없애는 `axis=1`입니다(모양 `(3, 4)` → `(3,)`). 주는 열이므로 행을 없애는 `axis=0`입니다(→ `(4,)`). 결과 길이가 3인지 4인지로 방향을 맞게 골랐는지 확인할 수 있습니다.",
        "hints": [
            "매장(행)마다 값 하나 → 열 축을 없앤다 → axis는 1. 주(열)마다 값 하나 → 행 축을 없앤다 → axis는 0.",
            "빈칸은 차례로 `1`, `0`, `1`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 `keepdims=True`로 행별 나누기
행마다 구한 합으로 그 행을 나누고 싶을 때, `m.sum(axis=1)`의 모양은 `(행수,)`라서 `(행수, 열수)`와 오른쪽 끝이 맞지 않습니다. `keepdims=True`를 주면 없어질 축을 길이 1로 남겨 `(행수, 1)`이 되고, 브로드캐스팅이 행 방향으로 맞아떨어집니다.

```python
m = np.array([[1, 3], [2, 2]])
s = m.sum(axis=1, keepdims=True)   # [[4] [4]], 모양 (2, 1)
m / s                              # [[0.25 0.75] [0.5 0.5]]
```""",
        "title": "행마다 비율로 바꾸기",
        "level": "중",
        "prompt": "- `votes`는 두 반(행)이 후보 세 명(열)에게 준 표입니다.\n- 반별 총 표수를 모양 `(2, 1)`로 구해 `row_total`에 저장하세요. (빈칸 2개)\n- 각 칸을 그 반의 총 표수로 나눈 득표율 `share`를 만드세요. (빈칸 1개)",
        "stub": "votes = np.array([[30, 50, 20],\n                  [12, 18, 30]])\nrow_total = votes.sum(axis=____, keepdims=____)\nshare = votes / ____\n",
        "solution": "votes = np.array([[30, 50, 20],\n                  [12, 18, 30]])\nrow_total = votes.sum(axis=1, keepdims=True)\nshare = votes / row_total\n",
        "check": 'check("row_total 모양", row_total.shape, (2, 1))\ncheck("share", np.round(share, 3).tolist(), [[0.3, 0.5, 0.2], [0.2, 0.3, 0.5]])\ncheck("행 합이 1", bool(np.allclose(share.sum(axis=1), 1)), True)\n',
        "explain": "`row_total`이 `(2, 1)`이라 `(2, 3)`과 나눌 때 각 행에 자기 합이 복제되어 나뉩니다. `keepdims` 없이 `(2,)`로 나누면 오른쪽 끝 3과 2가 맞지 않아 오류가 나고, 배열이 정사각(예: 3×3)이었다면 오류 없이 **열 방향으로 잘못** 나뉘는 더 위험한 일이 생깁니다.",
        "hints": [
            "반(행)마다 합을 구하니 axis는 1이고, 축을 길이 1로 남기는 옵션은 `keepdims=True`입니다. 나눌 대상은 방금 만든 합입니다.",
            "빈칸은 차례로 `1`, `True`, `row_total`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 열별 최소-최대 정규화
단위가 다른 특성(키 cm, 몸무게 kg)을 비교하려면 범위를 0~1로 맞춥니다.

$$x' = \\frac{x - \\min}{\\max - \\min}$$

열마다 최솟값·최댓값을 `axis=0`으로 구하면 모양이 `(열수,)`라서, `(행수, 열수)` 배열과 오른쪽 끝이 맞아 **열마다** 자기 최솟값·최댓값으로 계산됩니다.

```python
X = np.array([[0, 10], [5, 30], [10, 20]])
lo, hi = X.min(axis=0), X.max(axis=0)   # [0 10], [10 30]
(X - lo) / (hi - lo)                    # [[0. 0.] [0.5 1.] [1. 0.5]]
```""",
        "title": "키와 몸무게를 0~1로",
        "level": "중",
        "prompt": "- `body`는 4명(행)의 키·몸무게(열)입니다.\n- 열별 최솟값 `col_min`, 최댓값 `col_max`를 구하세요. (빈칸 2개)\n- 최소-최대 정규화한 배열을 `scaled`에 저장하세요. (빈칸 2개)",
        "stub": "body = np.array([[160, 50],\n                 [175, 72],\n                 [170, 65],\n                 [155, 48]])\ncol_min = body.min(axis=____)\ncol_max = body.max(axis=____)\nscaled = (body - ____) / (col_max - ____)\n",
        "solution": "body = np.array([[160, 50],\n                 [175, 72],\n                 [170, 65],\n                 [155, 48]])\ncol_min = body.min(axis=0)\ncol_max = body.max(axis=0)\nscaled = (body - col_min) / (col_max - col_min)\n",
        "check": 'check("col_min", col_min.tolist(), [155, 48])\ncheck("col_max", col_max.tolist(), [175, 72])\ncheck("scaled", np.round(scaled, 4).tolist(), [[0.25, 0.0833], [1.0, 1.0], [0.75, 0.7083], [0.0, 0.0]])\n',
        "explain": "열별 통계는 `axis=0`이고 모양 `(2,)`가 `(4, 2)`의 각 행에 맞춰 복제됩니다. 키 열은 범위 20cm로, 몸무게 열은 범위 24kg으로 나뉘어 둘 다 0~1이 되고, 가장 작은 사람(마지막 행)이 0, 가장 큰 사람(둘째 행)이 1이 됩니다.",
        "hints": [
            "열마다 하나씩 구하니 axis는 0입니다. 식은 (x − 최솟값) / (최댓값 − 최솟값)입니다.",
            "빈칸은 차례로 `0`, `0`, `col_min`, `col_min`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 종합: 열별 표준화(z-점수)
표준화는 각 열에서 평균을 빼고 표준편차로 나눠, **열마다 평균 0·표준편차 1**이 되게 합니다.

$$z = \\frac{x - \\bar{x}}{\\sigma}$$

정규화와 같은 브로드캐스팅 구조이고, 함수만 `mean`·`std`로 바뀝니다. 여기서는 numpy 기본값(`ddof=0`) 표준편차를 씁니다. 결과가 정말 평균 0·표준편차 1인지는 `np.allclose`로 확인합니다(실수 계산에는 아주 작은 오차가 남기 때문).""",
        "title": "두 과목 점수 표준화",
        "level": "상",
        "prompt": "- `exam`은 5명(행)의 두 과목(열) 점수입니다. (처음부터 직접 작성)\n- ① 열별 평균 `mu`와 열별 표준편차 `sd`(numpy 기본값)를 구하세요.\n- ② 표준화한 배열 `z`를 만드세요.\n- ③ `z`의 열별 평균이 모두 0에 가깝고 표준편차가 모두 1에 가까운지를 하나의 참·거짓 값 `is_standard`로 저장하세요. (`np.allclose` 두 개를 `and`로 묶으세요.)",
        "stub": "exam = np.array([[ 2, 10],\n                 [ 4, 14],\n                 [ 6, 12],\n                 [ 8, 20],\n                 [10, 14]])\n# 직접 작성\nmu = None\nsd = None\nz = None\nis_standard = None\n",
        "solution": "exam = np.array([[ 2, 10],\n                 [ 4, 14],\n                 [ 6, 12],\n                 [ 8, 20],\n                 [10, 14]])\nmu = exam.mean(axis=0)\nsd = exam.std(axis=0)\nz = (exam - mu) / sd\nis_standard = np.allclose(z.mean(axis=0), 0) and np.allclose(z.std(axis=0), 1)\n",
        "check": 'check("① mu", mu.tolist(), [6.0, 14.0])\ncheck("① sd", np.round(sd, 4).tolist(), [2.8284, 3.3466])\ncheck("① mu·sd 배열", (type(mu).__name__, type(sd).__name__), ("ndarray", "ndarray"))\ncheck("② z 전체", np.round(z, 4).tolist(), [[-1.4142, -1.1952], [-0.7071, 0.0], [0.0, -0.5976], [0.7071, 1.7928], [1.4142, 0.0]])\ncheck("③ z로 계산한 값과 일치", bool(is_standard), bool(np.allclose(z.mean(axis=0), 0) and np.allclose(z.std(axis=0), 1)))\ncheck("③ is_standard", bool(is_standard), True)\n',
        "explain": "`exam.mean(axis=0)`과 `exam.std(axis=0)`은 모양 `(2,)`라 그대로 빼고 나눌 수 있습니다. 첫째 과목은 평균 6, 표준편차 √8 ≈ 2.8284이므로 첫 학생의 z는 (2 − 6)/2.8284 ≈ −1.4142입니다. 표준화 뒤의 평균은 0.0이 아니라 1e-17 같은 아주 작은 수일 수 있어서 `==` 대신 `np.allclose`로 비교합니다.",
        "hints": [
            "① `exam.mean(axis=0)`, `exam.std(axis=0)`. ② `(exam - mu) / sd`. ③ `z.mean(axis=0)`이 0에, `z.std(axis=0)`이 1에 가까운지 각각 `np.allclose`로 확인합니다.",
            "`mu = exam.mean(axis=0)`, `sd = exam.std(axis=0)`, `z = (exam - mu) / sd`, `is_standard = np.allclose(z.mean(axis=0), 0) and np.allclose(z.std(axis=0), 1)`",
        ],
    },
]
