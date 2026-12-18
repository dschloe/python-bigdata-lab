SLUG = "np04_linear_algebra"
TITLE = "4. 선형대수 맛보기"
INTRO = """\
**목표:** 벡터의 내적과 노름, 행렬의 전치·곱·단위행렬·역행렬을 numpy로 계산하고, `np.linalg.solve`로 연립일차방정식을 풉니다. 선형대수 첫 학기에 손으로 하던 계산을 코드로 확인하는 수업입니다.
**진행 방식 (DataCamp 스타일):**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. 코드 셀의 `____` 빈칸을 채워 완성합니다. (상 난이도는 처음부터 직접 작성)
3. 바로 아래 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 계속 틀리면 힌트가 더 구체적이 됩니다.

**예상 시간:** 45분"""

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 내적: `np.dot`과 `@`
두 벡터 $u, v$의 내적은 **같은 자리끼리 곱해서 모두 더한 값**입니다.

$$u \\cdot v = u_1 v_1 + u_2 v_2 + \\cdots + u_n v_n$$

내적은 두 벡터의 길이와 사잇각을 함께 반영하는 수로, 양수면 사잇각이 예각, 0이면 **수직(직교)**, 음수면 둔각입니다. 방향만 따로 재는 코사인 유사도는 이 수업 마지막 문제에서 다룹니다. numpy에서는 `np.dot(u, v)` 또는 `u @ v`로 씁니다.

```python
import numpy as np

u = np.array([1, 2])
v = np.array([3, 4])
u @ v      # 1*3 + 2*4 = 11
```""",
        "title": "내적과 직교 판정",
        "level": "하",
        "prompt": "- `u`와 `v`의 내적을 `@`로 구해 `uv`에 저장하세요. (빈칸 1개)\n- `u`와 `w`의 내적을 `np.dot`으로 구해 `uw`에 저장하세요. (빈칸 1개)\n- `u`와 `w`가 직교하는지(내적이 0인지)를 `orth`에 저장하세요. (빈칸 1개)",
        "stub": "import numpy as np\n\nu = np.array([1, 2, 3])\nv = np.array([4, -5, 6])\nw = np.array([3, 0, -1])\nuv = u ____ v\nuw = np.____(u, w)\north = uw == ____\n",
        "solution": "import numpy as np\n\nu = np.array([1, 2, 3])\nv = np.array([4, -5, 6])\nw = np.array([3, 0, -1])\nuv = u @ v\nuw = np.dot(u, w)\north = uw == 0\n",
        "check": 'check("uv", int(uv), 12)\ncheck("uw", int(uw), 0)\ncheck("orth", bool(orth), True)\n',
        "explain": "`u @ v` = 1×4 + 2×(−5) + 3×6 = 12입니다. `u`와 `w`는 3 + 0 − 3 = 0이라 직교합니다. 같은 계산을 `(u * v).sum()`으로도 할 수 있는데, 이것이 numpy 3. 벡터 연산과 브로드캐스팅의 원소별 곱과 내적의 관계입니다.",
        "hints": [
            "내적 연산자는 `@`, 함수는 `np.dot`입니다. 직교는 내적이 몇일 때인가요?",
            "빈칸은 차례로 `@`, `dot`, `0`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 전치 `.T`
전치는 행과 열을 맞바꾸는 연산으로, $A$가 $m \\times n$이면 $A^T$는 $n \\times m$이고 $(A^T)_{ij} = A_{ji}$입니다. numpy에서는 `.T` 속성입니다.

```python
A = np.array([[1, 2, 3], [4, 5, 6]])
A.T          # [[1 4] [2 5] [3 6]]
```
주의: 1차원 배열 `np.array([1, 2, 3])`은 행·열 구분이 없어서 `.T`를 해도 그대로입니다. 열 벡터가 필요하면 `reshape(-1, 1)`을 씁니다.""",
        "title": "행과 열 맞바꾸기",
        "level": "하",
        "prompt": "- 2×4 행렬 `P`의 전치를 `Pt`에 저장하세요. (빈칸 1개)\n- `Pt`의 모양을 `Pt_shape`에 저장하세요. (빈칸 1개)\n- `Pt`의 넷째 행, 첫째 열 원소를 `Pt_41`에 저장하세요. (빈칸 2개)",
        "stub": "P = np.array([[1, 2, 3, 4],\n              [5, 6, 7, 8]])\nPt = P.____\nPt_shape = Pt.____\nPt_41 = Pt[____, ____]\n",
        "solution": "P = np.array([[1, 2, 3, 4],\n              [5, 6, 7, 8]])\nPt = P.T\nPt_shape = Pt.shape\nPt_41 = Pt[3, 0]\n",
        "check": 'check("Pt", Pt.tolist(), [[1, 5], [2, 6], [3, 7], [4, 8]])\ncheck("Pt_shape", Pt_shape, (4, 2))\ncheck("Pt_41", int(Pt_41), 4)\n',
        "explain": "전치하면 `(2, 4)`가 `(4, 2)`가 되고, `Pt[3, 0]`은 원래의 `P[0, 3]`인 4입니다. 첨자의 순서가 뒤바뀐다는 정의 $(A^T)_{ij} = A_{ji}$를 그대로 확인한 것입니다.",
        "hints": [
            "전치는 괄호 없이 쓰는 속성 `.T`입니다. 넷째 행은 인덱스 3, 첫째 열은 인덱스 0입니다.",
            "빈칸은 차례로 `T`, `shape`, `3`, `0`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 행렬 곱 `@`와 원소별 곱 `*`는 다르다
행렬 곱 $AB$의 $(i, j)$ 원소는 **$A$의 $i$행과 $B$의 $j$열의 내적**입니다. 그래서 $A$의 열 수와 $B$의 행 수가 같아야 하고, $(m \\times n)(n \\times p) = (m \\times p)$입니다. numpy의 `*`는 같은 자리끼리 곱하는 **원소별 곱**이니 섞어 쓰면 안 됩니다.

```python
A = np.array([[1, 2], [3, 4]])
A @ A      # [[ 7 10] [15 22]]  행렬 곱
A * A      # [[ 1  4] [ 9 16]]  원소별 곱
```
행렬 곱은 순서를 바꾸면 결과(심지어 모양)가 달라질 수 있습니다. $AB \\ne BA$.""",
        "title": "2×3 행렬과 3×2 행렬의 곱",
        "level": "중",
        "prompt": "- `A`(2×3)와 `B`(3×2)의 행렬 곱 `AB`를 구하세요. (빈칸 1개)\n- 순서를 바꾼 곱 `BA`의 모양을 `BA_shape`에 저장하세요. (빈칸 2개)\n- `A`와 `A`의 원소별 곱을 `A_sq`에 저장하세요. (빈칸 1개)",
        "stub": "A = np.array([[ 1, 0, 2],\n              [-1, 3, 1]])\nB = np.array([[3, 1],\n              [2, 1],\n              [1, 0]])\nAB = A ____ B\nBA_shape = (____ @ ____).shape\nA_sq = A ____ A\n",
        "solution": "A = np.array([[ 1, 0, 2],\n              [-1, 3, 1]])\nB = np.array([[3, 1],\n              [2, 1],\n              [1, 0]])\nAB = A @ B\nBA_shape = (B @ A).shape\nA_sq = A * A\n",
        "check": 'check("AB", AB.tolist(), [[5, 1], [4, 2]])\ncheck("BA_shape", BA_shape, (3, 3))\ncheck("A_sq", A_sq.tolist(), [[1, 0, 4], [1, 9, 1]])\n',
        "explain": "`AB[0, 0]`은 A의 0행 [1, 0, 2]와 B의 0열 [3, 2, 1]의 내적 3 + 0 + 2 = 5입니다. (2×3)(3×2)는 2×2이지만 (3×2)(2×3)은 3×3이라, 순서를 바꾸면 모양부터 달라집니다. `A * A`는 각 원소의 제곱일 뿐 행렬 곱이 아닙니다(그리고 2×3 행렬은 `A @ A`가 정의되지 않습니다).",
        "hints": [
            "행렬 곱은 `@`, 원소별 곱은 `*`입니다. `BA`는 `B`가 앞에 옵니다.",
            "빈칸은 차례로 `@`, `B`, `A`, `*`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 단위행렬 `np.eye`와 대각행렬 `np.diag`
단위행렬 $I_n$은 대각선이 1이고 나머지가 0인 정사각행렬로, 어떤 행렬에 곱해도 그대로 두는 '1' 역할을 합니다: $AI = IA = A$. 대각행렬은 대각선에만 값이 있어서, 벡터에 곱하면 **성분마다 따로 늘이거나 줄입니다.**

```python
np.eye(2)              # [[1. 0.] [0. 1.]]
np.diag([2, 5])        # [[2 0] [0 5]]
np.diag([2, 5]) @ np.array([1, 1])   # [2 5]
```""",
        "title": "곱해도 그대로, 성분별로 늘이기",
        "level": "중",
        "prompt": "- 3×3 단위행렬을 `I3`에 저장하세요. (빈칸 1개)\n- `M @ I3`가 `M`과 같은지를 `same`에 저장하세요. (빈칸 1개)\n- 대각선이 2, 3, 4인 대각행렬 `D`를 만들고, `D @ ones3`를 `stretched`에 저장하세요. (빈칸 2개)",
        "stub": "M = np.array([[2, -1, 0],\n              [1,  4, 3],\n              [0,  5, 1]])\nI3 = np.____(3)\nsame = np.array_equal(M @ I3, ____)\n\nD = np.____([2, 3, 4])\nones3 = np.ones(3)\nstretched = D ____ ones3\n",
        "solution": "M = np.array([[2, -1, 0],\n              [1,  4, 3],\n              [0,  5, 1]])\nI3 = np.eye(3)\nsame = np.array_equal(M @ I3, M)\n\nD = np.diag([2, 3, 4])\nones3 = np.ones(3)\nstretched = D @ ones3\n",
        "check": 'check("I3", I3.tolist(), [[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]])\ncheck("same", bool(same), True)\ncheck("D", D.tolist(), [[2, 0, 0], [0, 3, 0], [0, 0, 4]])\ncheck("stretched", stretched.tolist(), [2.0, 3.0, 4.0])\n',
        "explain": "`np.eye(3)`은 실수형 단위행렬이고, `M @ I3`는 값이 그대로라 `np.array_equal`이 True입니다(자료형이 정수·실수로 달라도 값만 비교합니다). 대각행렬 `D`를 곱하면 첫째 성분은 2배, 둘째는 3배, 셋째는 4배가 되어 [1, 1, 1]이 [2, 3, 4]로 바뀝니다.",
        "hints": [
            "단위행렬은 `np.eye`, 대각행렬은 `np.diag`입니다. 비교할 상대는 원래 행렬 `M`이고, 행렬과 벡터의 곱은 `@`입니다.",
            "빈칸은 차례로 `eye`, `M`, `diag`, `@`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 행렬식과 역행렬 `np.linalg.det`, `np.linalg.inv`
정사각행렬 $A$의 역행렬 $A^{-1}$은 $AA^{-1} = I$를 만족하는 행렬이며, **행렬식이 0이 아닐 때만** 존재합니다. 2×2에서는

$$\\begin{pmatrix} a & b \\\\ c & d \\end{pmatrix}^{-1} = \\frac{1}{ad - bc}\\begin{pmatrix} d & -b \\\\ -c & a \\end{pmatrix}$$

입니다. 컴퓨터의 실수 계산은 0.9999999999처럼 아주 작은 오차가 생기므로, $AA^{-1}$이 $I$인지 확인할 때는 `==` 대신 `np.allclose`를 씁니다.

```python
B = np.array([[4.0, 7.0], [2.0, 6.0]])
np.linalg.det(B)     # 10.000000000000002처럼 나올 수 있음 (실제로는 10)
np.linalg.inv(B)     # [[ 0.6 -0.7] [-0.2  0.4]]
```""",
        "title": "역행렬 구하고 확인하기",
        "level": "중",
        "prompt": "- `K`의 행렬식을 `det_K`에 저장하세요. (빈칸 1개)\n- `K`의 역행렬을 `K_inv`에 저장하세요. (빈칸 1개)\n- `K @ K_inv`가 2×2 단위행렬과 (오차 범위 안에서) 같은지를 `is_identity`에 저장하세요. (빈칸 2개)",
        "stub": "K = np.array([[2.0, 1.0],\n              [5.0, 3.0]])\ndet_K = np.linalg.____(K)\nK_inv = np.linalg.____(K)\nis_identity = np.____(K @ K_inv, np.eye(____))\n",
        "solution": "K = np.array([[2.0, 1.0],\n              [5.0, 3.0]])\ndet_K = np.linalg.det(K)\nK_inv = np.linalg.inv(K)\nis_identity = np.allclose(K @ K_inv, np.eye(2))\n",
        "check": 'check("det_K", round(float(det_K), 4), 1.0)\ncheck("K_inv", np.round(K_inv, 6).tolist(), [[3.0, -1.0], [-5.0, 2.0]])\ncheck("is_identity", bool(is_identity), True)\n',
        "explain": "행렬식은 2×3 − 1×5 = 1이므로 역행렬은 공식대로 [[3, −1], [−5, 2]]입니다. numpy가 내놓는 값은 2.9999999999999996처럼 보일 수 있어서 채점도 반올림해서 비교했습니다. 같은 이유로 `K @ K_inv == np.eye(2)`는 실패할 수 있고 `np.allclose`가 안전합니다.",
        "hints": [
            "행렬식은 determinant의 앞 세 글자, 역행렬은 inverse의 앞 세 글자입니다. 근사 비교는 `np.allclose`, 단위행렬 크기는 2입니다.",
            "빈칸은 차례로 `det`, `inv`, `allclose`, `2`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 연립일차방정식 $A\\mathbf{x} = \\mathbf{b}$와 `np.linalg.solve`
연립방정식은 계수행렬 $A$, 미지수 벡터 $\\mathbf{x}$, 상수 벡터 $\\mathbf{b}$로 $A\\mathbf{x} = \\mathbf{b}$라고 쓸 수 있습니다. 이론적으로는 $\\mathbf{x} = A^{-1}\\mathbf{b}$이지만, 실제 계산에서는 역행렬을 만들지 않고 `np.linalg.solve(A, b)`를 씁니다. 더 빠르고 오차도 작습니다.

```python
# 2x + y = 5,  x - y = 1
A = np.array([[2, 1], [1, -1]])
b = np.array([5, 1])
np.linalg.solve(A, b)    # [2. 1.]
```""",
        "title": "과일 세 가지의 가격 구하기",
        "level": "중",
        "prompt": "- 사과·배·귤 한 개 가격(천 원)을 x, y, z라 할 때 다음이 성립합니다.\n  - x + y + z = 6\n  - 2x − y + z = 3\n  - x + 2y − z = 2\n- 계수행렬 `coef`의 셋째 행과 상수 벡터 `rhs`를 완성하세요. (빈칸 2개)\n- `np.linalg.solve`로 해를 구해 `prices`에 저장하세요. (빈칸 1개)",
        "stub": "coef = np.array([[1,  1,  1],\n                 [2, -1,  1],\n                 ____])\nrhs = np.array(____)\nprices = np.linalg.____(coef, rhs)\n",
        "solution": "coef = np.array([[1,  1,  1],\n                 [2, -1,  1],\n                 [1,  2, -1]])\nrhs = np.array([6, 3, 2])\nprices = np.linalg.solve(coef, rhs)\n",
        "check": 'check("coef", coef.tolist(), [[1, 1, 1], [2, -1, 1], [1, 2, -1]])\ncheck("prices", np.round(prices, 6).tolist(), [1.0, 2.0, 3.0])\ncheck("검산 coef @ prices ≈ rhs", bool(np.allclose(coef @ prices, rhs)), True)\n',
        "explain": "방정식 하나가 계수행렬의 한 행이고, 우변이 `rhs`의 한 성분입니다. 해는 x = 1, y = 2, z = 3(천 원)이고, 마지막 채점처럼 `coef @ prices`를 다시 계산해 `rhs`와 비교하는 것이 가장 확실한 검산입니다.",
        "hints": [
            "셋째 방정식 x + 2y − z의 계수를 리스트로 쓰고, 우변 세 개를 순서대로 리스트로 쓰세요. 푸는 함수 이름은 `solve`입니다.",
            "빈칸은 차례로 `[1,  2, -1]`, `[6, 3, 2]`, `solve`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 종합: 노름, 단위벡터, 거리, 코사인 유사도
- 노름(길이): $\\|\\mathbf{a}\\| = \\sqrt{a_1^2 + \\cdots + a_n^2}$ → `np.linalg.norm(a)`
- 단위벡터: 길이로 나눠 길이를 1로 만든 벡터 $\\mathbf{a} / \\|\\mathbf{a}\\|$
- 두 점 사이 거리: 차이 벡터의 노름 $\\|\\mathbf{p} - \\mathbf{q}\\|$
- 코사인 유사도: $\\cos\\theta = \\dfrac{\\mathbf{a}\\cdot\\mathbf{b}}{\\|\\mathbf{a}\\|\\,\\|\\mathbf{b}\\|}$ (1이면 같은 방향, 0이면 직교, −1이면 반대 방향)

코사인 유사도는 추천 시스템이나 문서 비교에서 "두 벡터가 얼마나 비슷한 방향인가"를 재는 데 그대로 쓰입니다.""",
        "title": "길이, 거리, 방향의 닮음",
        "level": "상",
        "prompt": "- `a = [1, 2, 2]`, `b = [4, 4, 2]`, 점 `p = [1, 1]`, `q = [4, 5]`가 주어져 있습니다. (처음부터 직접 작성)\n- ① `a`의 노름을 `len_a`에 저장하세요.\n- ② `a` 방향의 단위벡터를 `unit_a`에 저장하세요.\n- ③ 두 점 `p`, `q` 사이의 거리를 `dist_pq`에 저장하세요.\n- ④ `a`와 `b`의 코사인 유사도를 `cos_ab`에 저장하세요.",
        "stub": "a = np.array([1, 2, 2])\nb = np.array([4, 4, 2])\np = np.array([1, 1])\nq = np.array([4, 5])\n# 직접 작성\nlen_a = None\nunit_a = None\ndist_pq = None\ncos_ab = None\n",
        "solution": "a = np.array([1, 2, 2])\nb = np.array([4, 4, 2])\np = np.array([1, 1])\nq = np.array([4, 5])\nlen_a = np.linalg.norm(a)\nunit_a = a / len_a\ndist_pq = np.linalg.norm(p - q)\ncos_ab = (a @ b) / (np.linalg.norm(a) * np.linalg.norm(b))\n",
        "check": 'check("① len_a", round(float(len_a), 4), 3.0)\ncheck("② unit_a", np.round(unit_a, 4).tolist(), [0.3333, 0.6667, 0.6667])\ncheck("② unit_a 길이 1", round(float(np.linalg.norm(unit_a)), 4), 1.0)\ncheck("③ dist_pq", round(float(dist_pq), 4), 5.0)\ncheck("④ cos_ab", round(float(cos_ab), 4), 0.8889)\n',
        "explain": "`a`의 길이는 √(1 + 4 + 4) = 3이므로 단위벡터는 [1/3, 2/3, 2/3]입니다. `p − q = [−3, −4]`의 길이는 5(3·4·5 직각삼각형)입니다. `a · b` = 4 + 8 + 4 = 16이고, `a`의 길이는 3, `b`의 길이는 √(16 + 16 + 4) = 6이라 코사인 유사도는 16/(3 × 6) = 8/9 ≈ 0.8889로, 꽤 비슷한 방향입니다. 분모에 두 노름을 **모두** 곱해야 합니다. `a`의 노름만 두 번 쓰면 16/9 ≈ 1.78처럼 1을 넘는 틀린 값이 나옵니다. `b`는 `[2, 2, 1]`을 두 배로 늘린 벡터라 길이가 달라도 코사인 유사도는 `[2, 2, 1]`과 같습니다. 코사인 유사도는 길이가 아니라 방향만 봅니다.",
        "hints": [
            "노름은 `np.linalg.norm(벡터)`입니다. 단위벡터는 벡터 ÷ 노름, 거리는 `norm(p - q)`, 코사인 유사도는 내적 ÷ (두 노름의 곱)입니다.",
            "`len_a = np.linalg.norm(a)`, `unit_a = a / len_a`, `dist_pq = np.linalg.norm(p - q)`, `cos_ab = (a @ b) / (np.linalg.norm(a) * np.linalg.norm(b))`",
        ],
    },
]
