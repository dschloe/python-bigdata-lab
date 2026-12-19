"""이미지 5: 임계값, 라벨, 윤곽선 (창작 문제, numpy로 그린 그림)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _aidata import IMG_NOTE, mk  # noqa: E402

SLUG = "i05_segment"
TITLE = "5. 물체 세기: 임계값, 라벨, 윤곽선"
INTRO = f"""\
**목표:** 어두운 바탕 위 밝은 동전 그림에서 오츠 방법으로 문턱값을 자동으로 정해 물체와 바탕을 가르고, 붙어 있는 칸끼리 번호를 매겨(라벨) 물체 수를 세고, 작은 티끌을 걸러 크기와 위치를 잰 뒤 윤곽선을 그립니다.
{IMG_NOTE}

**예상 시간:** 35분 · 처음 한 번 numpy·scipy·scikit-image·matplotlib 약 25MB를 받아요(그다음부터는 브라우저에 저장돼 빨라요)"""

HEAD = (
    'import numpy as np\n\n'
    '# 80×80 그림: 왼쪽이 조금 더 어두운 바탕 위에 밝은 동전 5개, 작은 티끌 2개, 그리고 잡음\n'
    'yy, xx = np.mgrid[0:80, 0:80]\n'
    'img = 0.15 + 0.15 * xx / 79\n'
    'coins = [(18, 20, 9, 0.85), (20, 58, 6, 0.75), (45, 40, 7, 0.9), (62, 15, 5, 0.8), (63, 62, 8, 0.7)]   # (행, 열, 반지름, 밝기)\n'
    'for cy, cx, r, b in coins:\n    img[(yy - cy) ** 2 + (xx - cx) ** 2 <= r ** 2] = b\n'
    'img[40:42, 70:72] = 0.9          # 티끌\nimg[5:7, 45:47] = 0.85           # 티끌\n'
    'rng = np.random.default_rng(21)\nimg = np.clip(img + rng.normal(0, 0.05, img.shape), 0, 1)\n'
)

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 오츠 방법: 문턱값을 자동으로
물체와 바탕을 가르는 가장 쉬운 방법은 **문턱값** t보다 밝으면 물체, 어두우면 바탕으로 나누는 것입니다. 문제는 t를 어떻게 정하느냐입니다.

밝기 히스토그램이 '바탕 산'과 '물체 산' 두 개로 나뉘어 있다면, **두 무리 각각의 안쪽 흩어짐이 가장 작아지는** 자리에서 자르는 것이 자연스럽습니다. 군집에서 본 K-평균(k=2)을 밝기 한 줄에서 하는 셈이고, 이것이 오츠(Otsu) 방법입니다.

```
화소 수  ▂▅█▅▂          ▂▄▆▄▂
        바탕       ↑t      물체
```
```python
from skimage.filters import threshold_otsu
t = threshold_otsu(img)
binary = img > t
```""",
        "title": "오츠 문턱값",
        "level": "중",
        "prompt": "80×80 그림 `img`가 준비되어 있다(밝은 동전 5개, 작은 티끌 2개, 잡음).\n- `threshold_otsu`로 문턱값 `t`를 구하시오. (빈칸 1개)\n- `t`보다 밝은 칸이 참인 `binary`를 만들고, 그 비율을 소수 셋째 자리까지 `fg`에 저장하시오. (빈칸 1개)",
        **mk(HEAD + 'from skimage.filters import threshold_otsu\n\nt = «threshold_otsu»(img)\nbinary = img «>» t\nfg = round(float(binary.mean()), 3)\n'),
        "check": """\
check("t", round(float(t), 3), 0.471)
check("fg", fg, 0.125)""",
        "hints": ["함수 이름은 `threshold_otsu`, 물체는 문턱값보다 '밝은' 칸입니다.", "빈칸은 `threshold_otsu`와 `>`입니다."],
        "explain": "오츠 문턱값은 0.471로, 바탕(0.15~0.30)과 가장 어두운 동전(0.7)의 한가운데쯤입니다. 그림의 12.5%가 물체입니다. 부등호를 반대로 쓰면 바탕이 물체가 되어 87.5%가 나옵니다.",
        "wrong": [HEAD + 'from skimage.filters import threshold_otsu\n\nt = threshold_otsu(img)\nbinary = img < t\nfg = round(float(binary.mean()), 3)\n'],
    },
    {
        "concept": """\
---
## 🔹 라벨: 붙어 있는 칸끼리 번호 매기기
`binary`는 칸마다 참/거짓일 뿐, '물체가 몇 개인지'는 모릅니다. 서로 **이어져 있는** 참 칸들을 한 덩어리로 보고 1, 2, 3, … 번호를 매기는 것이 라벨링입니다. 바탕은 0번입니다.

```
binary            label 결과
1 1 0 0 1         1 1 0 0 2
1 0 0 1 1    →    1 0 0 2 2
0 0 0 0 0         0 0 0 0 0
```
```python
from skimage.measure import label
lab = label(binary)
lab.max()          # 덩어리 수
```""",
        "title": "덩어리 세기",
        "level": "중",
        "prompt": "- `binary`에 라벨을 매긴 `lab`을 만드시오. (빈칸 1개)\n- 덩어리 수를 `n_obj`에, 덩어리마다 칸 수(넓이)를 작은 것부터 정렬해 `areas`에 저장하시오. (빈칸 1개)",
        **mk('from skimage.measure import label\n\nlab = «label»(binary)\nn_obj = int(lab.«max()»)\nareas = sorted(int((lab == i).sum()) for i in range(1, n_obj + 1))\n'),
        "check": """\
check("n_obj", n_obj, 8)
check("areas", areas, [1, 4, 4, 81, 113, 149, 197, 253])""",
        "hints": ["함수 이름은 `label`, 번호가 1부터 차례로 붙으니 가장 큰 번호가 덩어리 수입니다.", "빈칸은 `label`과 `max()`입니다."],
        "explain": "동전은 5개인데 덩어리는 8개입니다. 넓이 4인 티끌 두 개와, 잡음 때문에 문턱값을 넘은 바탕 한 칸(넓이 1)이 함께 세어졌습니다. 이처럼 실제 그림에서는 라벨링 뒤에 작은 덩어리를 거르는 단계가 거의 늘 필요합니다. `len(np.unique(lab))`으로 세면 바탕 0번까지 들어가 9가 됩니다.",
        "wrong": ['from skimage.measure import label\n\nlab = label(binary)\nn_obj = len(np.unique(lab))\nareas = sorted(int((lab == i).sum()) for i in range(1, n_obj + 1))\n'],
    },
    {
        "concept": """\
---
## 🔹 regionprops: 덩어리마다 잰 값
`regionprops`는 덩어리마다 넓이(`area`), 무게중심(`centroid`, (행, 열)), 둘레, 테두리 상자 같은 값을 계산해 줍니다. 넓이 기준으로 작은 덩어리를 거르고, 남은 것을 동전으로 봅니다.

```python
from skimage.measure import regionprops
props = regionprops(lab)
big = [p for p in props if p.area >= 20]
```
동전이 원이라면 넓이 = π r² 이니, 넓이에서 반지름을 거꾸로 구할 수 있습니다: r = √(넓이 ÷ π).""",
        "title": "티끌 거르고 동전 재기",
        "level": "중",
        "prompt": "- `regionprops`로 덩어리 정보를 얻고, 넓이 20 이상인 것만 `big`에 남기시오. (빈칸 1개)\n- 동전 수를 `n_coins`에, 넓이에서 구한 반지름을 작은 것부터 소수 첫째 자리까지 `radii`에 담으시오. (빈칸 1개)\n- 가장 큰 동전의 무게중심 (행, 열)을 소수 첫째 자리까지 `big_center`에 저장하시오.",
        **mk('from skimage.measure import regionprops\n\nprops = regionprops(lab)\nbig = [p for p in props if p.area «>= 20»]\nn_coins = len(big)\nradii = sorted(round(float(np.sqrt(p.area / «np.pi»)), 1) for p in big)\nlargest = max(big, key=lambda p: p.area)\nbig_center = tuple(round(float(v), 1) for v in largest.centroid)\n'),
        "check": """\
check("n_coins", n_coins, 5)
check("radii", radii, [5.1, 6.0, 6.9, 7.9, 9.0])
check("big_center", big_center, (18.0, 20.0))""",
        "hints": ["넓이가 20 '이상'인 것만 남기고, 원 넓이 공식의 π는 `np.pi`입니다.", "빈칸은 `>= 20`과 `np.pi`입니다."],
        "explain": "티끌과 잡음 점이 걸러져 동전 5개가 남고, 넓이에서 거꾸로 구한 반지름은 5.1, 6.0, 6.9, 7.9, 9.0으로 그린 반지름(5, 6, 7, 8, 9)과 거의 같습니다. 가장 큰 동전의 중심은 그린 자리 (18, 20)입니다. 문턱을 넓이 2 이상으로 낮추면 티끌 두 개가 동전으로 세어집니다.",
        "wrong": ['from skimage.measure import regionprops\n\nprops = regionprops(lab)\nbig = [p for p in props if p.area >= 2]\nn_coins = len(big)\nradii = sorted(round(float(np.sqrt(p.area / np.pi)), 1) for p in big)\nlargest = max(big, key=lambda p: p.area)\nbig_center = tuple(round(float(v), 1) for v in largest.centroid)\n'],
    },
    {
        "concept": """\
---
## 🔹 윤곽선: 같은 밝기를 잇는 선
지도에서 같은 높이를 이은 선이 등고선이듯, 그림에서 **같은 밝기를 이은 선**이 윤곽선입니다. `find_contours(img, level)`은 밝기가 `level`인 자리를 따라 선을 그어, 선마다 (행, 열) 좌표 목록을 돌려줍니다. 물체 하나를 한 바퀴 돌면 처음과 끝 점이 같은 **닫힌** 선이 됩니다.

잡음이 있으면 문턱값 근처에서 들쭉날쭉한 작은 선이 생기니, 먼저 살짝 흐려 둡니다.

```python
from skimage.measure import find_contours
from skimage.filters import gaussian
contours = find_contours(gaussian(img, sigma=1), level=t)
```""",
        "title": "윤곽선 찾기",
        "level": "상",
        "prompt": "- `img`를 sigma 1로 흐린 그림에서 밝기 `t`의 윤곽선 목록 `contours`를 구하시오. (빈칸 2개)\n- 윤곽선 수를 `n_cont`에, 그중 닫힌 선(처음 점과 끝 점이 같은 선) 수를 `n_closed`에 저장하시오.",
        **mk('from skimage.filters import gaussian\nfrom skimage.measure import find_contours\n\ncontours = «find_contours»(gaussian(img, sigma=1), level=«t»)\nn_cont = len(contours)\nn_closed = sum(bool(np.allclose(c[0], c[-1])) for c in contours)\n'),
        "check": """\
check("n_cont", n_cont, 7)
check("n_closed", n_closed, 7)
check("좌표 모양(열 수)", contours[0].shape[1], 2)""",
        "hints": ["함수 이름은 `find_contours`, 높이(level)에는 오츠 문턱값을 줍니다.", "빈칸은 `find_contours`와 `t`입니다."],
        "explain": "윤곽선은 7개로 모두 닫혀 있습니다. 동전 5개와 티끌 2개입니다. 흐림 덕분에 잡음 한 칸짜리 점은 문턱값 아래로 내려가 선이 생기지 않았습니다. 좌표는 (행, 열) 두 칸입니다. 흐리지 않은 `img`에 바로 `find_contours`를 쓰면 윤곽선이 8개가 됩니다. 오른쪽 가장자리 근처(30행, 77열)의 바탕 한 칸이 잡음 때문에 문턱값을 아주 조금 넘어, 그 칸만 감싸는 아주 작은 닫힌 선이 하나 더 생기기 때문입니다. 동전 경계선도 잡음을 따라 들쭉날쭉해져 조금씩 길어집니다.",
        "wrong": ['from skimage.filters import gaussian\nfrom skimage.measure import find_contours\n\ncontours = find_contours(img, level=t)\nn_cont = len(contours)\nn_closed = sum(bool(np.allclose(c[0], c[-1])) for c in contours)\n'],
    },
    {
        "concept": """\
---
## 🔹 동전만 윤곽선으로 표시하기
3번의 동전 덩어리만 남긴 마스크를 만들고, 그 마스크의 0.5 높이 윤곽선을 원래 그림 위에 겹쳐 그리면 '찾은 동전'이 표시됩니다. 윤곽선 좌표는 (행, 열)이므로 `plot(x, y)`에는 **열을 x, 행을 y**로 줍니다.

```python
keep = np.isin(lab, [p.label for p in big])     # 동전 덩어리만 참
for c in find_contours(keep.astype(float), 0.5):
    ax.plot(c[:, 1], c[:, 0], color="red")
```""",
        "title": "찾은 동전 표시",
        "level": "중",
        "prompt": "- 동전 덩어리만 참인 `keep`을 만드시오. (빈칸 1개)\n- `ax5`에 `img`를 회색조로 그리고, `keep`의 윤곽선을 빨간 선으로 겹쳐 그리시오(열이 x, 행이 y). (빈칸 1개)",
        **mk('import matplotlib.pyplot as plt\n\nkeep = np.isin(lab, [p.«label» for p in big])\nfig5, ax5 = plt.subplots()\nax5.imshow(img, cmap="gray")\nfor c in find_contours(keep.astype(float), 0.5):\n    ax5.plot(c[:, 1], «c[:, 0]», color="red")\n'),
        "check": """\
check("keep 칸 수", int(keep.sum()), 793)
check("빨간 선 수", len(ax5.lines), 5)
check("선마다 가운데 (x, y)", sorted((round(float(np.mean(ln.get_xdata()))), round(float(np.mean(ln.get_ydata())))) for ln in ax5.lines), [(15, 62), (20, 18), (40, 45), (58, 20), (62, 63)])""",
        "hints": ["덩어리 번호 속성은 `label`, y에는 행(0번 열)을 줍니다.", "빈칸은 `label`과 `c[:, 0]`입니다."],
        "explain": "빨간 원 다섯 개가 동전 테두리를 따라가고, 티끌에는 선이 없습니다. x와 y를 바꿔 그리면 그림이 대각선으로 뒤집힌 자리에 원이 그려져, 예를 들어 오른쪽 위 동전(행 20, 열 58)의 선이 왼쪽 아래 (x 20, y 58)에 놓입니다. 그림 좌표와 배열 좌표의 순서 차이는 이미지 작업에서 가장 흔한 실수입니다.",
        "wrong": ['import matplotlib.pyplot as plt\n\nkeep = np.isin(lab, [p.label for p in big])\nfig5, ax5 = plt.subplots()\nax5.imshow(img, cmap="gray")\nfor c in find_contours(keep.astype(float), 0.5):\n    ax5.plot(c[:, 0], c[:, 1], color="red")\n'],
    },
]
