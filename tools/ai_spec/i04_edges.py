"""이미지 4: 가장자리 찾기 (창작 문제, numpy로 그린 그림)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _aidata import IMG_NOTE, mk  # noqa: E402

SLUG = "i04_edges"
TITLE = "4. 가장자리 찾기: 차이, 소벨, 캐니"
INTRO = f"""\
**목표:** 가장자리는 '밝기가 갑자기 바뀌는 곳'입니다. 이웃 칸끼리 빼기로 시작해 소벨 커널로 가로·세로 변화와 세기를 재고, 잡음이 섞인 그림에서는 흐림과 얇게 다듬기를 묶은 캐니 검출기가 왜 필요한지 확인합니다.
{IMG_NOTE}

**예상 시간:** 30분 · 처음 한 번 numpy·scipy·scikit-image·matplotlib 약 25MB를 받아요(그다음부터는 브라우저에 저장돼 빨라요)"""

HEAD = (
    'import numpy as np\nfrom scipy import ndimage as ndi\n\n'
    '# 40×40 그림: 검은 바탕에 흰 네모(10~29행, 10~29열). noisy는 같은 그림에 잡음(표준편차 0.2)을 더한 것\n'
    'clean = np.zeros((40, 40))\nclean[10:30, 10:30] = 1.0\n'
    'rng = np.random.default_rng(11)\nnoisy = clean + rng.normal(0, 0.2, clean.shape)\n'
)

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 가장자리 = 이웃과의 차이
한 줄의 밝기를 왼쪽에서 오른쪽으로 읽으면, 네모의 경계에서 0 → 1로 뛰고 반대쪽 경계에서 1 → 0으로 떨어집니다. **오른쪽 칸 − 왼쪽 칸**을 계산하면 평평한 곳은 0, 경계에서만 ±1이 남습니다.

```
밝기:  0 0 0 1 1 1 1 0 0
차이:   0 0 1 0 0 0 −1 0
```
```python
dx = img[:, 1:] - img[:, :-1]     # 가로 방향 차이, 가로 길이가 1 줄어듦
```""",
        "title": "이웃 칸 빼기",
        "level": "하",
        "prompt": "40×40 그림 `clean`(검은 바탕에 흰 네모)과 잡음을 더한 `noisy`가 준비되어 있다.\n- `clean`의 가로 방향 차이 `dx`(오른쪽 칸 − 왼쪽 칸)를 만드시오. (빈칸 1개)\n- `dx`가 0이 아닌 열 번호를 정렬해 `cols`에 담으시오. (빈칸 1개)",
        **mk(HEAD + 'dx = clean[:, 1:] - clean«[:, :-1]»\ncols = sorted(set(np.«nonzero»(dx)[1].tolist()))\n'),
        "check": """\
check("dx 모양", dx.shape, (40, 39))
check("cols", cols, [9, 29])
check("값의 종류", sorted(np.unique(dx).tolist()), [-1.0, 0.0, 1.0])""",
        "hints": ["왼쪽 칸은 마지막 열을 뺀 부분이고, 0이 아닌 자리는 `np.nonzero`가 (행들, 열들)로 줍니다.", "빈칸은 `[:, :-1]`과 `nonzero`입니다."],
        "explain": "차이는 9열(9→10, 검정→흰색, +1)과 29열(29→30, 흰색→검정, −1)에만 생깁니다. 네모의 왼쪽·오른쪽 변입니다. 가로 차이만 봤기 때문에 위·아래 변은 보이지 않습니다. 이것이 세로 차이도 함께 보는 소벨이 필요한 이유입니다. 빼는 순서를 거꾸로 하면 부호만 바뀌지만, `clean[:, 1:] - clean[:, 1:]`처럼 같은 것을 빼면 0만 남습니다.",
        "wrong": [HEAD + 'dx = clean[:, 1:] - clean[:, 1:]\ncols = sorted(set(np.nonzero(dx)[1].tolist()))\n'],
    },
    {
        "concept": """\
---
## 🔹 소벨: 가로·세로 변화와 세기
소벨 커널은 '오른쪽 − 왼쪽'을 세 줄에 걸쳐 하되, 가운데 줄에 두 배 가중치를 줘서 잡음에 덜 흔들리게 합니다.

```
가로 변화 kx        세로 변화 ky = kx를 눕힌 것
−1  0  1           −1 −2 −1
−2  0  2            0  0  0
−1  0  1            1  2  1
```
두 결과 gx, gy를 피타고라스로 합치면 방향과 상관없는 **가장자리 세기**가 됩니다.

> 세기 = √(gx² + gy²)   → `np.hypot(gx, gy)`""",
        "title": "소벨 커널 손으로",
        "level": "중",
        "prompt": "- 가로 소벨 커널 `kx`를 `clean`에 `ndi.correlate`로 적용한 `gx`, 그것을 전치한 커널(`kx.T`)로 적용한 `gy`를 만드시오. (빈칸 1개)\n- 세기 `mag`를 만드시오. (빈칸 1개)\n- 왼쪽 변(20, 10), 위쪽 변(10, 20), 모서리(10, 10)의 세기를 소수 셋째 자리까지 `m_left`, `m_top`, `m_corner`에 저장하시오.",
        **mk('kx = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]], dtype=float)\ngx = ndi.correlate(clean, kx)\ngy = ndi.correlate(clean, «kx.T»)\nmag = «np.hypot(gx, gy)»\nm_left, m_top, m_corner = (round(float(mag[p]), 3) for p in [(20, 10), (10, 20), (10, 10)])\n'),
        "check": """\
check("gx 왼쪽 변·오른쪽 변", (float(gx[20, 10]), float(gx[20, 29])), (4.0, -4.0))
check("m_left, m_top, m_corner", (m_left, m_top, m_corner), (4.0, 4.0, 4.243))""",
        "hints": ["세로 커널은 가로 커널의 전치(`.T`), 세기는 `np.hypot`입니다.", "빈칸은 `kx.T`와 `np.hypot(gx, gy)`입니다."],
        "explain": "왼쪽 변에서 gx는 +4, 오른쪽 변에서 −4입니다(밝아짐/어두워짐). 세기는 방향을 잊고 크기만 남겨 왼쪽 변과 위쪽 변 모두 4입니다. 모서리에서는 가로·세로 변화가 모두 3이라 √18 ≈ 4.243으로 가장 큽니다. gy를 `kx`로 다시 만들면 위쪽 변의 세기가 0이 되어 가로 변을 놓칩니다.",
        "wrong": ['kx = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]], dtype=float)\ngx = ndi.correlate(clean, kx)\ngy = ndi.correlate(clean, kx)\nmag = np.hypot(gx, gy)\nm_left, m_top, m_corner = (round(float(mag[p]), 3) for p in [(20, 10), (10, 20), (10, 10)])\n'],
    },
    {
        "concept": """\
---
## 🔹 scikit-image의 sobel
`skimage.filters.sobel`은 같은 계산을 하고 세기를 0~1 근처로 줄여(나누기) 돌려줍니다. 세기 그림에 문턱값을 주면 '가장자리인 칸'만 참인 마스크가 됩니다.

```python
from skimage.filters import sobel
edges = sobel(img) > 0.1
```
네모의 둘레를 한 칸 두께로 세면 20 × 4 − 4 = 76칸입니다(네 모서리 칸은 두 변에 겹치니 한 번만 셉니다). 그런데 소벨은 경계 **양쪽** 칸이 모두 반응해서 띠가 두 칸 두께로 나옵니다.""",
        "title": "문턱값으로 가장자리 마스크",
        "level": "중",
        "prompt": "- `sobel`로 `clean`과 `noisy`의 세기 그림 `s_clean`, `s_noisy`를 만드시오. (빈칸 1개)\n- 세기가 0.1보다 큰 칸 수를 각각 `n_clean`, `n_noisy`에 저장하시오. (빈칸 1개)",
        **mk('from skimage.filters import sobel\n\ns_clean = «sobel»(clean)\ns_noisy = sobel(noisy)\nn_clean = int((s_clean «>» 0.1).sum())\nn_noisy = int((s_noisy > 0.1).sum())\n'),
        "check": """\
check("n_clean", n_clean, 160)
check("n_noisy", n_noisy, 1215)""",
        "hints": ["함수 이름은 `sobel`, 문턱값보다 '큰' 칸입니다.", "빈칸은 `sobel`과 `>`입니다."],
        "explain": "깨끗한 그림에서는 네모 둘레의 두 칸 두께 띠 160칸이 잡힙니다. 네모 안쪽 테두리 76칸과 그 바로 바깥 테두리 84칸(22 × 4 − 4)을 합친 수입니다. 잡음 그림에서는 1,215칸으로 일곱 배 넘게 늘어납니다. 소벨은 이웃과의 차이를 재니, 칸마다 들쭉날쭉한 잡음도 모두 '작은 가장자리'로 잡아 버립니다. 문턱값을 '보다 작은'(`<`)으로 쓰면 가장자리가 아닌 칸을 세게 됩니다.",
        "wrong": ['from skimage.filters import sobel\n\ns_clean = sobel(clean)\ns_noisy = sobel(noisy)\nn_clean = int((s_clean < 0.1).sum())\nn_noisy = int((s_noisy > 0.1).sum())\n'],
    },
    {
        "concept": """\
---
## 🔹 캐니: 흐리고, 가늘게, 이어 붙이기
캐니 검출기는 잡음 문제를 단계로 풉니다.

1. **가우시안으로 흐려** 잡음을 누른다 (`sigma`)
2. 소벨로 세기와 방향을 잰다
3. 경계를 가로지르는 방향에서 가장 센 칸만 남겨 **한 칸 두께**로 깎는다
4. 센 문턱값을 넘은 칸에서 출발해, 약한 문턱값을 넘는 이웃을 **이어 붙인다**

```python
from skimage.feature import canny
edges = canny(img, sigma=2)     # 참/거짓 배열
```
`sigma`가 크면 잡음 가장자리가 사라지지만, 작은 구조나 날카로운 모서리도 함께 뭉개집니다.""",
        "title": "캐니와 sigma",
        "level": "상",
        "prompt": "- `sigma` 1, 2, 3마다 `noisy`에 `canny`를 적용해 가장자리 칸 수를 `n_canny`(사전, 키는 sigma)에 담으시오. (빈칸 2개)",
        **mk('from skimage.feature import canny\n\nn_canny = {}\nfor s in [1, 2, 3]:\n    e = «canny»(noisy, sigma=«s»)\n    n_canny[s] = int(e.sum())\n'),
        "check": """\
check("n_canny", n_canny, {1: 463, 2: 104, 3: 77})
check("sigma 3이 둘레 76칸에 가까운가", abs(n_canny[3] - 76) < 10, True)""",
        "hints": ["함수 이름은 `canny`, 흐림 폭에 반복 변수를 줍니다.", "빈칸은 `canny`와 `s`입니다."],
        "explain": "sigma 1에서는 잡음까지 이어 붙여 463칸, 2에서 104칸, 3에서 77칸입니다. sigma 3의 77칸은 한 칸 두께 네모 테두리 76칸과 거의 같고, 소벨과 달리 한 칸 두께입니다. 다만 칸 수가 같다고 모양까지 똑같은 것은 아닙니다. 흐림 때문에 네 모서리는 직각이 아니라 둥글게 깎여 있습니다. sigma를 하나로 고정하면 세 값이 같습니다.",
        "wrong": ['from skimage.feature import canny\n\nn_canny = {}\nfor s in [1, 2, 3]:\n    e = canny(noisy, sigma=1)\n    n_canny[s] = int(e.sum())\n'],
    },
    {
        "concept": """\
---
## 🔹 세 가지를 나란히
잡음 그림, 소벨 세기, 캐니 결과를 나란히 놓으면 차이가 한눈에 보입니다. 소벨은 회색 얼룩 속에 굵은 테두리가, 캐니는 깨끗한 한 줄 테두리가 남습니다.

```python
fig, axes = plt.subplots(1, 3, figsize=(8, 3))
for ax, im, name in zip(axes, [a, b, c], ["noisy", "sobel", "canny"]):
    ax.imshow(im, cmap="gray")
    ax.set_title(name)
```""",
        "title": "비교 그림",
        "level": "하",
        "prompt": "- 1행 3열 그림(`fig5`, `axes5`)에 `noisy`, `s_noisy`, 그리고 sigma 3의 캐니 결과 `e3`를 회색조로 그리고, 제목을 `noisy`, `sobel`, `canny`로 다시오. (빈칸 2개)",
        **mk('import matplotlib.pyplot as plt\n\ne3 = canny(noisy, sigma=«3»)\nfig5, axes5 = plt.subplots(1, 3, figsize=(8, 3))\nfor ax, im, name in zip(axes5, [noisy, s_noisy, e3], ["noisy", "sobel", "canny"]):\n    ax.imshow(im, cmap="gray")\n    ax.«set_title»(name)\n    ax.axis("off")\n'),
        "check": """\
check("그림 칸 수", len(fig5.axes), 3)
check("제목", [ax.get_title() for ax in fig5.axes], ['noisy', 'sobel', 'canny'])
check("캐니 그림의 흰 칸 수", int(fig5.axes[2].images[0].get_array().sum()), 77)""",
        "hints": ["앞 문제에서 둘레에 가장 가까웠던 sigma, 제목을 다는 메서드는 `set_title`입니다.", "빈칸은 `3`과 `set_title`입니다."],
        "explain": "가운데 소벨 그림은 잡음 때문에 바탕 전체가 지글거리고, 오른쪽 캐니 그림은 네모 테두리 한 줄만 남습니다. 다음 수업에서는 가장자리 대신 **영역**(물체 덩어리)을 찾아 개수를 세고 크기를 잽니다. sigma 1로 그리면 테두리 주변에 잡음 선이 많이 남습니다.",
        "wrong": ['import matplotlib.pyplot as plt\n\ne3 = canny(noisy, sigma=1)\nfig5, axes5 = plt.subplots(1, 3, figsize=(8, 3))\nfor ax, im, name in zip(axes5, [noisy, s_noisy, e3], ["noisy", "sobel", "canny"]):\n    ax.imshow(im, cmap="gray")\n    ax.set_title(name)\n    ax.axis("off")\n'],
    },
]
