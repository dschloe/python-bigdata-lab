"""이미지 1: 이미지는 숫자 배열 (창작 문제, numpy로 그린 그림)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _aidata import IMG_NOTE, mk  # noqa: E402

SLUG = "i01_arrays"
TITLE = "1. 이미지는 숫자 배열"
INTRO = f"""\
**목표:** 흑백 이미지가 밝기 숫자를 담은 2차원 배열이라는 것을 직접 그려 보며 확인합니다. (행, 열) 좌표, 자르기와 뒤집기, `uint8`의 넘침 함정, 0~1 실수로 바꾸기, `imshow`로 그리기를 다룹니다.
{IMG_NOTE}

**예상 시간:** 25분 · 처음 한 번 numpy·matplotlib 약 10MB를 받아요(그다음부터는 브라우저에 저장돼 빨라요)"""

HEAD = (
    'import numpy as np\n\n'
    '# 세로 60 × 가로 80 흑백 그림: 왼쪽 어둡고 오른쪽 밝은 그러데이션 + 밝은 네모 + 검은 점 하나\n'
    'yy, xx = np.mgrid[0:60, 0:80]\n'
    'scene = (xx * 2).astype(np.uint8)          # 0(왼쪽) ~ 158(오른쪽)\n'
    'scene[20:35, 50:70] = 230                  # 밝은 네모\n'
    'scene[10, 15] = 0                          # 검은 점\n'
)

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 흑백 이미지 = 밝기 표
흑백 이미지는 칸마다 밝기 숫자가 하나씩 든 **2차원 배열**입니다. 보통 0이 검정, 255가 흰색이고, 숫자 하나에 1바이트(`uint8`, 0~255)를 씁니다.

```
열(x) →   0    1    2
행(y) 0 [ 0,  40,  80 ]      img[0, 2] = 80
  ↓   1 [ 0,  40,  80 ]      (행, 열) 순서!
```
⚠️ 수학의 (x, y)와 순서가 반대입니다. `img[행, 열]`, 즉 **세로 위치를 먼저** 씁니다. 모양 `img.shape`도 (세로, 가로)입니다.""",
        "title": "모양과 좌표",
        "level": "하",
        "prompt": "세로 60 × 가로 80 흑백 그림 `scene`이 준비되어 있다(왼쪽에서 오른쪽으로 밝아지는 그러데이션, 밝은 네모, 검은 점 하나).\n- 그림의 세로·가로 크기를 `h`, `w`에 저장하시오. (빈칸 1개)\n- 가로 위치 x=40, 세로 위치 y=5인 칸의 밝기를 `v`에 저장하시오. (빈칸 1개)\n- 가장 어두운 칸이 여러 개라면 그중 첫 번째의 (행, 열)을 `dark`에 저장했다.",
        **mk(HEAD + 'h, w = scene.«shape»\nv = int(scene«[5, 40]»)\ndark = tuple(int(i) for i in np.unravel_index(scene.argmin(), scene.shape))\n'),
        "check": """\
check("h, w", (h, w), (60, 80))
check("자료형", str(scene.dtype), 'uint8')
check("v", v, 80)
check("dark", dark, (0, 0))""",
        "hints": ["배열의 크기는 `shape` 속성이고, 좌표는 `[행, 열]` = `[y, x]` 순서입니다.", "빈칸은 `shape`와 `[5, 40]`입니다."],
        "explain": "그림은 60행 × 80열이고, x=40 칸의 밝기는 40 × 2 = 80입니다. `scene[40, 5]`라고 쓰면 40행 5열, 즉 x=5인 칸을 읽어 10이 나옵니다. 행과 열이 바뀌어도 오류 없이 엉뚱한 값이 나오니 더 위험합니다. 가장 어두운 칸은 맨 왼쪽 열(밝기 0)의 첫 칸 (0, 0)입니다. 검은 점도 0이지만 첫 번째가 아닙니다.",
        "wrong": [HEAD + 'h, w = scene.shape\nv = int(scene[40, 5])\ndark = tuple(int(i) for i in np.unravel_index(scene.argmin(), scene.shape))\n'],
    },
    {
        "concept": """\
---
## 🔹 자르기와 뒤집기는 배열 조작
이미지 편집 프로그램의 기본 기능은 대부분 배열 한 줄로 끝납니다.

| 하고 싶은 것 | 코드 |
|---|---|
| 자르기 | `img[y1:y2, x1:x2]` |
| 좌우 뒤집기 | `img[:, ::-1]` 또는 `np.fliplr(img)` |
| 상하 뒤집기 | `img[::-1, :]` 또는 `np.flipud(img)` |
| 90도 회전(반시계) | `np.rot90(img)` |

자르기는 **끝 번호를 포함하지 않습니다**(`20:35`는 20~34행, 15줄).""",
        "title": "자르기와 뒤집기",
        "level": "하",
        "prompt": "- `scene`에서 밝은 네모(20~34행, 50~69열)만 잘라 `box`에 저장하시오. (빈칸 1개)\n- `scene`을 좌우로 뒤집은 `mirror`를 만드시오. (빈칸 1개)\n- 뒤집은 그림의 10행에서 밝기가 0인 첫 칸의 열 번호(검은 점이 옮겨 간 곳)를 `dot_col`에 저장했다.",
        **mk('box = scene«[20:35, 50:70]»\nmirror = scene«[:, ::-1]»\ndot_col = int(np.flatnonzero(mirror[10] == 0)[0])\n'),
        "check": """\
check("box 모양", box.shape, (15, 20))
check("box가 모두 230인가", bool((box == 230).all()), True)
check("뒤집은 그림 왼쪽 끝 열의 밝기", int(mirror[0, 0]), 158)
check("dot_col", dot_col, 64)""",
        "hints": ["자르기는 `[행 범위, 열 범위]`, 열 방향으로 거꾸로 읽으려면 `::-1`을 열 자리에 씁니다.", "빈칸은 `[20:35, 50:70]`과 `[:, ::-1]`입니다."],
        "explain": "네모는 15행 × 20열입니다. 좌우로 뒤집으면 원래 가장 밝던 오른쪽 끝(158)이 왼쪽 끝으로 오고, 열 15에 있던 검은 점은 열 80 − 1 − 15 = 64로 옮겨 갑니다(원래 밝기 0이던 왼쪽 끝 열은 오른쪽 끝 79열로 갑니다). 행 자리에 `::-1`을 쓰면 상하로 뒤집혀 점이 49행으로 가고, 10행에서 밝기 0인 첫 칸은 왼쪽 끝 0열이 됩니다.",
        "wrong": ['box = scene[20:35, 50:70]\nmirror = scene[::-1, :]\ndot_col = int(np.flatnonzero(mirror[10] == 0)[0])\n'],
    },
    {
        "concept": """\
---
## 🔹 uint8의 함정: 255를 넘으면 0부터 다시
`uint8`은 0~255만 담습니다. 200에 100을 더하면 300이 아니라 **300 − 256 = 44**가 됩니다(넘침). 밝게 하려다 가장 밝은 곳이 오히려 시커멓게 변하는 사고가 납니다.

```python
np.array([200], dtype=np.uint8) + 100      # array([44], dtype=uint8)
```
안전하게 하려면 **더 큰 자료형으로 바꿔 계산하고, 0~255로 자른 뒤(clip), 다시 uint8로** 돌립니다.

```python
bright = np.clip(img.astype(int) + 100, 0, 255).astype(np.uint8)
```""",
        "title": "밝게 하기와 넘침",
        "level": "중",
        "prompt": "- `scene`의 모든 칸을 100만큼 밝게 한 `bright`를 만들되, 255를 넘는 칸은 255로 자르시오(결과는 `uint8`). (빈칸 2개)\n- 비교를 위해 그냥 더한 `naive = scene + 100`도 만들었다.\n- 네모 안 한 칸(25, 60)의 밝기를 `bright`와 `naive`에서 각각 `b_box`, `n_box`에 저장하시오.",
        **mk('bright = np.clip(scene.«astype(int)» + 100, 0, «255»).astype(np.uint8)\nnaive = scene + 100\nb_box = int(bright[25, 60])\nn_box = int(naive[25, 60])\n'),
        "check": """\
check("bright 자료형", str(bright.dtype), 'uint8')
check("b_box", b_box, 255)
check("n_box", n_box, 74)
check("bright 가장 어두운 값", int(bright.min()), 100)""",
        "hints": ["먼저 넉넉한 정수형으로 바꾸고, 위쪽 한계는 255입니다.", "빈칸은 `astype(int)`와 `255`입니다."],
        "explain": "네모(230)는 330이 되어야 하지만 255로 잘려 하얗게 됩니다. 그냥 더한 `naive`에서는 330 − 256 = 74로 넘쳐 네모가 오히려 어두워집니다. 형 변환 없이 `np.clip(scene + 100, ...)`처럼 쓰면 이미 넘친 값을 자르는 것이라 소용이 없습니다.",
        "wrong": ['bright = np.clip(scene + 100, 0, 255).astype(np.uint8)\nnaive = scene + 100\nb_box = int(bright[25, 60])\nn_box = int(naive[25, 60])\n'],
    },
    {
        "concept": """\
---
## 🔹 0~1 실수로 바꾸기
필터나 신경망에 넣을 때는 밝기를 **0~1 실수**로 바꿔 쓰는 일이 많습니다. 255로 나누면 됩니다. 실수로 바꾸면 넘침 걱정 없이 더하고 곱할 수 있고, 마지막에 다시 0~255로 돌립니다.

```python
f = scene / 255            # float64, 0.0 ~ 1.0
(f * 255).round().astype(np.uint8)    # 되돌리기
```
⚠️ `scene // 255`(몫)으로 나누면 255가 아닌 칸은 모두 0이 됩니다.""",
        "title": "0~1로 바꾸고 대비 늘리기",
        "level": "중",
        "prompt": "- `scene`을 0~1 실수 배열 `f`로 바꾸시오. (빈칸 1개)\n- 대비를 늘리기 위해 `f`의 가장 어두운 값을 0, 가장 밝은 값을 1로 늘린 `stretched`를 만드시오(최소-최대 늘이기). (빈칸 1개)\n- 그러데이션 한 칸(0, 40)의 값을 소수 셋째 자리까지 `f_40`, `s_40`에 저장하시오.",
        **mk('f = scene «/» 255\nstretched = (f - f.min()) / (f.max() «- f.min()»)\nf_40 = round(float(f[0, 40]), 3)\ns_40 = round(float(stretched[0, 40]), 3)\n'),
        "check": """\
check("f 범위", (round(float(f.min()), 3), round(float(f.max()), 3)), (0.0, 0.902))
check("f_40", f_40, 0.314)
check("s_40", s_40, 0.348)
check("stretched 범위", (float(stretched.min()), float(stretched.max())), (0.0, 1.0))""",
        "hints": ["실수 나눗셈은 `/` 하나입니다. 늘이기의 분모는 '가장 밝은 값 − 가장 어두운 값'입니다.", "빈칸은 `/`와 `- f.min()`입니다."],
        "explain": "가장 밝은 칸이 230이라 `f`는 0~0.902입니다. 최소-최대 늘이기를 하면 0~1을 꽉 채워, 밝기 80인 칸은 0.314에서 0.348로 조금 밝아집니다. 분모를 `f.max()`로만 쓰면 이 그림에서는 최솟값이 0이라 우연히 같은 값이 나오지만, 최솟값이 0이 아닌 그림에서는 틀립니다. 몫 나눗셈 `//`을 쓰면 가장 밝은 칸이 230인 이 그림은 모든 칸이 0이 되고, 늘이기는 0 ÷ 0이 되어 값이 전부 NaN(숫자 아님)으로 나옵니다.",
        "wrong": ['f = scene // 255\nstretched = (f - f.min()) / (f.max() - f.min())\nf_40 = round(float(f[0, 40]), 3)\ns_40 = round(float(stretched[0, 40]), 3)\n'],
    },
    {
        "concept": """\
---
## 🔹 imshow로 그리기
`imshow`는 2차원 배열을 그림으로 그립니다. 흑백 그림은 `cmap="gray"`를 줘야 회색조로 보입니다(기본값은 보라-초록-노랑으로 이어지는 viridis 색지도). `vmin`, `vmax`로 검정과 흰색이 될 값을 고정할 수 있습니다. 고정하지 않으면 그림마다 가장 어두운 값이 검정, 가장 밝은 값이 흰색으로 **자동 늘이기**가 됩니다.

```python
ax.imshow(img, cmap="gray", vmin=0, vmax=255)
```""",
        "title": "나란히 그려 보기",
        "level": "하",
        "prompt": "- 1행 2열 그림(`fig5`, `(ax_a, ax_b)`)의 왼쪽에 `scene`, 오른쪽에 `bright`를 회색조로 그리시오. 두 그림 모두 `vmin=0`, `vmax=255`로 고정한다. (빈칸 2개)\n- 제목은 `original`, `bright`로 다시오.",
        **mk('import matplotlib.pyplot as plt\n\nfig5, (ax_a, ax_b) = plt.subplots(1, 2, figsize=(7, 3))\nax_a.«imshow»(scene, cmap="gray", vmin=0, vmax=255)\nax_a.set_title("original")\nax_b.imshow(bright, cmap=«"gray"», vmin=0, vmax=255)\nax_b.set_title("bright")\n'),
        "check": """\
check("그림 칸 수", len(fig5.axes), 2)
check("색지도", [ax.images[0].get_cmap().name for ax in fig5.axes], ['gray', 'gray'])
check("밝기 범위 고정", [ax.images[0].get_clim() for ax in fig5.axes], [(0.0, 255.0), (0.0, 255.0)])
check("제목", [ax.get_title() for ax in fig5.axes], ['original', 'bright'])""",
        "hints": ["배열을 그림으로 그리는 함수는 `imshow`, 회색조 색지도 이름은 `\"gray\"`입니다.", "빈칸은 `imshow`와 `\"gray\"`입니다."],
        "explain": "오른쪽 그림은 전체가 밝아지고 네모는 흰색으로 날아갔습니다. `vmin`, `vmax`를 고정했기 때문에 두 그림의 밝기를 그대로 비교할 수 있습니다. `cmap`을 빼면 기본 색지도(viridis)로 칠해져 밝기가 색으로 보입니다.",
        "wrong": ['import matplotlib.pyplot as plt\n\nfig5, (ax_a, ax_b) = plt.subplots(1, 2, figsize=(7, 3))\nax_a.imshow(scene, cmap="gray", vmin=0, vmax=255)\nax_a.set_title("original")\nax_b.imshow(bright, vmin=0, vmax=255)\nax_b.set_title("bright")\n'],
    },
]
