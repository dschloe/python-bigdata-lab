"""작업형1: 병합·피벗·교차표 (창작 문제)"""
import numpy as np
import pandas as pd

SLUG = "t1_06_merge_pivot"
TITLE = "작업형1 · 6세트. 병합·피벗·교차표"
INTRO = """\
**유형:** 작업형1 (데이터 전처리·집계) · **도구:** pandas
**진행 방식:**
1. 문제의 **제공된 데이터**를 읽고 **Instructions**(소문항)를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 사용자 코딩` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다. 실제 시험은 구한 값을 답안 제출 페이지에 입력합니다.

> 모든 데이터는 직접 만든 **가상 자료**이며 실제 시험 문제가 아닙니다.
> `orders.csv`에는 수량 결측(4%)과 상품 목록에 없는 상품코드(3%)가 일부러 들어 있습니다. **예상 시간:** 35분"""


def generate(outdir):
    rng = np.random.default_rng(1010)
    codes = [f"P{i:02d}" for i in range(1, 13)]
    cats = ["문구", "전자", "생활"]
    products = pd.DataFrame(
        {
            "상품코드": codes,
            "상품명": [f"상품{i:02d}" for i in range(1, 13)],
            "카테고리": [cats[i % 3] for i in range(12)],
            "단가": (rng.integers(10, 900, 12) * 100),
        }
    )
    customers = pd.DataFrame(
        {
            "고객ID": [f"C{i:03d}" for i in range(1, 81)],
            "등급": rng.choice(["일반", "우수", "VIP"], 80, p=[0.6, 0.3, 0.1]),
            "지역": rng.choice(["서울", "경기", "부산", "대전"], 80),
        }
    )
    n = 600
    code = rng.choice(codes, n)
    code[rng.choice(n, 18, replace=False)] = "P99"  # 상품 목록에 없는 코드 3%
    orders = pd.DataFrame(
        {
            "주문ID": np.arange(1, n + 1),
            "고객ID": rng.choice(customers["고객ID"], n),
            "상품코드": code,
            "수량": rng.integers(1, 6, n).astype(float),
        }
    )
    orders.loc[rng.choice(n, 24, replace=False), "수량"] = np.nan  # 수량 결측 4%
    orders.to_csv(outdir / "orders.csv", index=False, encoding="utf-8")
    products.to_csv(outdir / "products.csv", index=False, encoding="utf-8")
    customers.to_csv(outdir / "customers.csv", index=False, encoding="utf-8")


DATA_DESC = (
    "제공된 데이터는 가상의 온라인 상점 자료이다. `orders.csv`(주문 600건: 주문ID, 고객ID, 상품코드, 수량), "
    "`products.csv`(상품 12개: 상품코드, 상품명, 카테고리, 단가), `customers.csv`(고객 80명: 고객ID, 등급, 지역)."
)

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 표 합치기 `merge`
`left.merge(right, on=키, how=방식)`으로 두 표를 키로 이어 붙입니다.
- `how="inner"`: 양쪽에 모두 있는 키만 남김
- `how="left"`: 왼쪽 표는 전부 남기고, 오른쪽에 없으면 `NaN`

```python
a.merge(b, on="key", how="inner")
a.merge(b, on="key", how="left")
```""",
        "title": "inner와 left 병합",
        "level": "하",
        "prompt": DATA_DESC + "\n- `orders`와 `products`를 `상품코드`로 병합합니다. (빈칸 2개)\n- ① `inner` 병합 결과의 행 수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ② `left` 병합 결과에서 `단가`가 결측인 행의 수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)",
        "stub": 'import pandas as pd\n\norders = pd.read_csv("data/orders.csv")\nproducts = pd.read_csv("data/products.csv")\nm_inner = orders.merge(products, on="____", how="inner")\nm_left = orders.merge(products, on="상품코드", how="____")\nans1_inner = int(m_inner.shape[0])\nans1_left_null = int(m_left["단가"].isna().sum())\n',
        "solution": 'import pandas as pd\n\norders = pd.read_csv("data/orders.csv")\nproducts = pd.read_csv("data/products.csv")\nm_inner = orders.merge(products, on="상품코드", how="inner")\nm_left = orders.merge(products, on="상품코드", how="left")\nans1_inner = int(m_inner.shape[0])\nans1_left_null = int(m_left["단가"].isna().sum())\n',
        "check": 'check("① inner 병합 행 수", ans1_inner, {a})\ncheck("② left 병합 후 단가 결측 수", ans1_left_null, {b})\n',
        "explain": "상품 목록에 없는 코드 `P99`가 18건(3%) 있어서 `inner`는 600 − 18 = 582행, `left`는 600행에 단가 결측이 18개 생깁니다.",
        "hints": [
            "두 표를 이어 주는 공통 컬럼 이름이 첫 빈칸입니다. 둘째 빈칸은 '왼쪽 표를 모두 남기는' 방식입니다.",
            "첫 번째 빈칸은 `상품코드`, 두 번째 빈칸은 `left`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 병합 후 그룹별 합계
병합한 뒤 `수량 × 단가`로 `금액` 열을 만들고, `groupby(기준)["금액"].sum()`으로 그룹별 합계를 구합니다. 합계는 결측을 건너뜁니다.

```python
m["금액"] = m["수량"] * m["단가"]
m.groupby("카테고리")["금액"].sum()
```""",
        "title": "카테고리별 매출",
        "level": "중",
        "prompt": DATA_DESC + "\n- `orders`와 `products`를 `상품코드`로 `inner` 병합하고 `금액 = 수량 × 단가` 열을 만듭니다.\n- 카테고리별 `금액` 합계를 `sales`에 저장합니다. (빈칸 2개)\n- ① `문구` 카테고리의 매출 합계를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 카테고리별 매출 합계 중 가장 큰 값을 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)",
        "stub": 'import pandas as pd\n\norders = pd.read_csv("data/orders.csv")\nproducts = pd.read_csv("data/products.csv")\nm = orders.merge(products, on="상품코드", how="inner")\nm["금액"] = m["수량"] * m["단가"]\nsales = m.groupby("____")["금액"].____()\nans2_stationery = int(sales["문구"])\nans2_top = int(sales.max())\n',
        "solution": 'import pandas as pd\n\norders = pd.read_csv("data/orders.csv")\nproducts = pd.read_csv("data/products.csv")\nm = orders.merge(products, on="상품코드", how="inner")\nm["금액"] = m["수량"] * m["단가"]\nsales = m.groupby("카테고리")["금액"].sum()\nans2_stationery = int(sales["문구"])\nans2_top = int(sales.max())\n',
        "check": 'check("① 문구 매출 합계", ans2_stationery, {a})\ncheck("② 가장 큰 카테고리 매출", ans2_top, {b})\n',
        "explain": "수량이 결측인 24행(4%)은 `금액`도 `NaN`이 되어 합계에서 자동으로 빠집니다. `groupby` 결과는 카테고리를 인덱스로 하는 Series라 `sales[\"문구\"]`로 꺼낼 수 있습니다.",
        "hints": [
            "첫 빈칸은 묶을 기준 컬럼(문구·전자·생활이 들어 있는 컬럼), 둘째 빈칸은 합계를 구하는 집계 함수입니다.",
            "첫 번째 빈칸은 `카테고리`, 두 번째 빈칸은 `sum`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 피벗 테이블 `pivot_table`
행·열 두 기준으로 값을 집계해 표로 펼칩니다. 해당하는 데이터가 없는 칸은 `fill_value`로 채웁니다.

```python
pt = m.pivot_table(values="금액", index="지역", columns="카테고리",
                   aggfunc="sum", fill_value=0)
pt.loc["서울", "전자"]
```""",
        "title": "지역×카테고리 피벗",
        "level": "중",
        "prompt": DATA_DESC + "\n- `orders`, `products`, `customers`를 모두 병합하고 `금액 = 수량 × 단가` 열을 만든 뒤, 지역(행)×카테고리(열)별 `금액` 합계 피벗 `pt`를 만듭니다. (빈칸 2개)\n- ① `서울` 지역의 `전자` 카테고리 매출 합계를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ② 피벗 전체 칸의 합계를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)",
        "stub": 'import pandas as pd\n\norders = pd.read_csv("data/orders.csv")\nproducts = pd.read_csv("data/products.csv")\ncustomers = pd.read_csv("data/customers.csv")\nm = orders.merge(products, on="상품코드").merge(customers, on="고객ID")\nm["금액"] = m["수량"] * m["단가"]\npt = m.pivot_table(values="금액", index="____", columns="카테고리", aggfunc="____", fill_value=0)\nans3_seoul_elec = int(pt.loc["서울", "전자"])\nans3_total = int(pt.sum().sum())\n',
        "solution": 'import pandas as pd\n\norders = pd.read_csv("data/orders.csv")\nproducts = pd.read_csv("data/products.csv")\ncustomers = pd.read_csv("data/customers.csv")\nm = orders.merge(products, on="상품코드").merge(customers, on="고객ID")\nm["금액"] = m["수량"] * m["단가"]\npt = m.pivot_table(values="금액", index="지역", columns="카테고리", aggfunc="sum", fill_value=0)\nans3_seoul_elec = int(pt.loc["서울", "전자"])\nans3_total = int(pt.sum().sum())\n',
        "check": 'check("① 서울×전자 매출", ans3_seoul_elec, {a})\ncheck("② 피벗 전체 합계", ans3_total, {b})\n',
        "explain": "`merge`의 기본 방식은 `inner`라서 상품 목록에 없는 `P99` 주문은 빠집니다. 피벗 전체 합계는 카테고리별 매출 합계의 총합과 같습니다.",
        "hints": [
            "첫 빈칸은 행으로 삼을 컬럼(서울·경기·부산·대전이 들어 있는 컬럼), 둘째 빈칸은 합계를 뜻하는 집계 이름입니다.",
            "첫 번째 빈칸은 `지역`, 두 번째 빈칸은 `sum`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 교차표 `pd.crosstab`
두 범주형 컬럼의 **빈도(건수)** 표를 만듭니다. 결과는 행·열 이름으로 `loc`을 쓸 수 있고, `values.max()`는 가장 큰 칸입니다.

```python
ct = pd.crosstab(m["등급"], m["카테고리"])
ct.loc["VIP", "전자"]   # 한 칸
ct.loc["VIP"].sum()     # 한 행의 합
ct.values.max()         # 가장 큰 칸
```""",
        "title": "등급×카테고리 교차표",
        "level": "상",
        "prompt": DATA_DESC + "\n- `orders`, `products`, `customers`를 모두 병합(`inner`)한 뒤, 고객 `등급`(행)×상품 `카테고리`(열)의 주문 건수 교차표를 만듭니다.\n- ① `VIP` 등급이 `전자` 카테고리를 주문한 건수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ② `우수` 등급의 전체 주문 건수를 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)\n- ③ 교차표에서 가장 큰 칸의 값을 구하시오.  \n  ☞ **【제출 형식】** 정수(integer)",
        "stub": 'import pandas as pd\n\norders = pd.read_csv("data/orders.csv")\nproducts = pd.read_csv("data/products.csv")\ncustomers = pd.read_csv("data/customers.csv")\n# 사용자 코딩\nans4_vip_elec = None   # ① 여기에 작성\nans4_good_total = None # ② 여기에 작성\nans4_max = None        # ③ 여기에 작성\n',
        "solution": 'import pandas as pd\n\norders = pd.read_csv("data/orders.csv")\nproducts = pd.read_csv("data/products.csv")\ncustomers = pd.read_csv("data/customers.csv")\nm = orders.merge(products, on="상품코드").merge(customers, on="고객ID")\nct = pd.crosstab(m["등급"], m["카테고리"])\nans4_vip_elec = int(ct.loc["VIP", "전자"])\nans4_good_total = int(ct.loc["우수"].sum())\nans4_max = int(ct.values.max())\n',
        "check": 'check("① VIP×전자 건수", ans4_vip_elec, {a})\ncheck("② 우수 등급 전체 주문 건수", ans4_good_total, {b})\ncheck("③ 가장 큰 칸", ans4_max, {c})\n',
        "explain": "병합으로 `P99` 주문 18건이 빠져 총 582건이 교차표에 들어갑니다. 수량 결측은 건수 계산에 영향을 주지 않습니다(행 자체는 남음).",
        "hints": [
            "먼저 세 표를 이어 붙인 `m`을 만들고, `pd.crosstab(행으로 쓸 열, 열로 쓸 열)`로 교차표를 만드세요. 각 칸은 `ct.loc[행, 열]`입니다.",
            "`m = orders.merge(products, on='상품코드').merge(customers, on='고객ID')`, `ct = pd.crosstab(m['등급'], m['카테고리'])` 다음 `ct.loc['VIP','전자']`, `ct.loc['우수'].sum()`, `ct.values.max()`",
        ],
    },
]

# <EXP> (tools 스크립트가 정답 코드를 실행해 자동으로 채우는 기대값)
_EXP = [
    {'a': 582, 'b': 18},
    {'a': 27878000, 'b': 41139600},
    {'a': 4978900, 'b': 85425600},
    {'a': 24, 'b': 179, 'c': 125},
]
# </EXP>
for _p, _e in zip(PROBLEMS, _EXP):
    _p["check"] = _p["check"].format(**{k: repr(v) for k, v in _e.items()})
