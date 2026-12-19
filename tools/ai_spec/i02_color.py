"""이미지 2: 색 채널, 회색조, 마스크 (창작 문제, numpy로 그린 그림)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _aidata import IMG_NOTE, mk  # noqa: E402

SLUG = "i02_color"
TITLE = "2. 색 채널, 회색조, 마스크"
INTRO = f"""\
**목표:** 컬러 이미지가 빨강·초록·파랑 세 장의 밝기 표를 겹친 3차원 배열이라는 것을 보고, 사람 눈에 맞춘 회색조 변환, 조건으로 물체를 골라내는 마스크, 밝기 히스토그램, 한 물체만 색을 남기는 효과를 만듭니다.
{IMG_NOTE}

**예상 시간:** 30분 · 처음 한 번 numpy·scipy·scikit-image·matplotlib 약 25MB를 받아요(그다음부터는 브라우저에 저장돼 빨라요)"""

HEAD = (
    'import numpy as np\n\n'
    '# 세로 60 × 가로 80 컬러 그림: 하늘, 풀밭, 빨간 공, 노란 해\n'
    'yy, xx = np.mgrid[0:60, 0:80]\n'
    'img = np.zeros((60, 80, 3), dtype=np.uint8)\n'
    'img[:40] = [120, 170, 0]\n'
    'img[:40, :, 2] = 255 - yy[:40] * 2         # 하늘: 위로 갈수록 파랑이 진함\n'
    'img[40:] = [60, 150, 60]                   # 풀밭\n'
    'ball = (yy - 32) ** 2 + (xx - 25) ** 2 <= 8 ** 2\n'
    'img[ball] = [220, 40, 40]                  # 빨간 공\n'
    'sun = (yy - 10) ** 2 + (xx - 65) ** 2 <= 6 ** 2\n'
    'img[sun] = [250, 220, 50]                  # 노란 해\n'
)

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 컬러 = 밝기 표 세 장
컬러 이미지는 칸마다 숫자가 **세 개**(빨강 R, 초록 G, 파랑 B)입니다. 그래서 모양이 (세로, 가로, 3)인 3차원 배열이 됩니다. 세 번째 자리로 한 장씩 꺼낼 수 있습니다.

```
img[y, x]      → [R, G, B]  한 칸의 색, 예: [220, 40, 40] = 빨강
img[:, :, 0]   → 빨강 채널 (세로, 가로)
img[:, :, 1]   → 초록 채널
```
빛의 삼원색이라 [255, 255, 0]은 노랑, [255, 255, 255]는 흰색입니다.""",
        "title": "채널 꺼내기",
        "level": "하",
        "prompt": "세로 60 × 가로 80 컬러 그림 `img`가 준비되어 있다(하늘, 풀밭, 빨간 공, 노란 해).\n- 공의 중심 (32, 25) 칸의 색 [R, G, B]를 `ball_rgb` 목록에 저장하시오. (빈칸 1개)\n- 빨강 채널 `R`을 꺼내시오. (빈칸 1개)\n- 세 채널 각각의 평균을 소수 첫째 자리까지 `ch_mean`에 담으시오.",
        **mk(HEAD + 'ball_rgb = img«[32, 25]».tolist()\nR = img[:, :, «0»]\nch_mean = [round(float(v), 1) for v in img.mean(axis=(0, 1))]\n'),
        "check": """\
check("img 모양", img.shape, (60, 80, 3))
check("ball_rgb", ball_rgb, [220, 40, 40])
check("R 모양", R.shape, (60, 80))
check("R의 해 중심 값", int(R[10, 65]), 250)
check("채널 평균", ch_mean, [107.2, 159.2, 153.5])""",
        "hints": ["한 칸은 `[행, 열]`, 채널은 세 번째 자리이고 빨강이 0번입니다.", "빈칸은 `[32, 25]`와 `0`입니다."],
        "explain": "공의 중심은 [220, 40, 40]으로 빨강이 강합니다. 빨강 채널을 꺼내면 (60, 80) 흑백 표가 되고, 해(빨강 250)와 공(220)이 밝게 보입니다. 채널 평균은 초록(159)이 가장 크고 파랑(154)이 그다음입니다. 하늘(초록 170)과 풀밭(초록 150)이 모두 초록을 많이 담고 있기 때문입니다. 채널 번호를 2로 쓰면 파랑 채널이 나옵니다.",
        "wrong": [HEAD + 'ball_rgb = img[32, 25].tolist()\nR = img[:, :, 2]\nch_mean = [round(float(v), 1) for v in img.mean(axis=(0, 1))]\n'],
    },
    {
        "concept": """\
---
## 🔹 회색조: 눈은 초록에 민감하다
컬러를 흑백으로 바꿀 때 세 채널을 단순 평균하면 될 것 같지만, 사람 눈은 **초록을 가장 밝게, 파랑을 가장 어둡게** 느낍니다. 그래서 가중 평균을 씁니다.

> 밝기 = 0.2125 × R + 0.7154 × G + 0.0721 × B   (0~1 실수로)

scikit-image의 `rgb2gray`가 이 계산을 하고, 결과는 0~1 실수입니다.

```python
from skimage.color import rgb2gray
gray = rgb2gray(img)        # (60, 80), 0~1
```""",
        "title": "rgb2gray와 단순 평균",
        "level": "중",
        "prompt": "- `rgb2gray`로 `img`를 회색조 `gray`로 바꾸시오. (빈칸 1개)\n- 비교용 단순 평균 `avg`를 만드시오. 칸마다 채널 축을 따라 R, G, B 세 값을 평균한 뒤 255로 나눈다. (빈칸 1개)\n- 공 중심(32, 25)과 풀밭(50, 10)의 밝기를 두 방식으로 각각 소수 셋째 자리까지 `g_ball`, `g_grass`, `a_ball`, `a_grass`에 저장하시오.",
        **mk('from skimage.color import rgb2gray\n\ngray = «rgb2gray»(img)\navg = img.mean(axis=«2») / 255\ng_ball, g_grass = round(float(gray[32, 25]), 3), round(float(gray[50, 10]), 3)\na_ball, a_grass = round(float(avg[32, 25]), 3), round(float(avg[50, 10]), 3)\n'),
        "check": """\
check("gray 모양", gray.shape, (60, 80))
check("rgb2gray: 공, 풀밭", (g_ball, g_grass), (0.307, 0.488))
check("단순 평균: 공, 풀밭", (a_ball, a_grass), (0.392, 0.353))
check("수식과 같은가", g_ball, round((0.2125 * 220 + 0.7154 * 40 + 0.0721 * 40) / 255, 3))""",
        "hints": ["함수 이름은 `rgb2gray`, 채널은 세 번째 자리(axis=2)입니다.", "빈칸은 `rgb2gray`와 `2`입니다."],
        "explain": "단순 평균으로는 빨간 공(0.392)이 풀밭(0.353)보다 밝지만, 사람 눈 기준인 `rgb2gray`로는 풀밭(0.488)이 공(0.307)보다 훨씬 밝습니다. 빨강은 눈에 띄어도 '밝기'로는 어두운 색입니다. axis=0으로 평균하면 세로 방향(행)으로 평균이 되어 `avg`의 모양이 (60, 80)이 아니라 (80, 3)이 되고, `avg[32, 25]`를 읽는 순간 '열 번호 25가 크기 3을 넘는다'는 오류가 납니다.",
        "wrong": ['from skimage.color import rgb2gray\n\ngray = rgb2gray(img)\navg = img.mean(axis=0) / 255\ng_ball, g_grass = round(float(gray[32, 25]), 3), round(float(gray[50, 10]), 3)\na_ball, a_grass = round(float(avg[32, 25]), 3), round(float(avg[25, 10]), 3)\n'],
    },
    {
        "concept": """\
---
## 🔹 마스크: 조건으로 물체 골라내기
칸마다 조건을 따지면 참/거짓 배열(**마스크**)이 나옵니다. '빨강이 세고 초록·파랑은 약하다'로 빨간 공만 골라낼 수 있습니다.

```python
R, G, B = img[:, :, 0], img[:, :, 1], img[:, :, 2]
mask = (R > 150) & (G < 100) & (B < 100)    # 조건 셋 모두: &
mask.sum()                                   # 참인 칸 수 = 넓이
np.argwhere(mask).mean(axis=0)               # 참인 칸들의 평균 (행, 열) = 무게중심
```
⚠️ 조건을 여럿 묶을 때 `and`가 아니라 `&`를 쓰고, 조건마다 괄호를 칩니다.""",
        "title": "빨간 공 찾기",
        "level": "중",
        "prompt": "- 빨강 > 150, 초록 < 100, 파랑 < 100을 **모두** 만족하는 칸의 마스크 `mask`를 만드시오. (빈칸 1개)\n- 공의 넓이(칸 수)를 `area`에, 무게중심 (행, 열)을 소수 첫째 자리까지 `center`에 저장하시오. (빈칸 1개)",
        **mk('G, B = img[:, :, 1], img[:, :, 2]\nmask = (R > 150) «&» (G < 100) & (B < 100)\narea = int(mask.sum())\ncenter = tuple(round(float(v), 1) for v in np.«argwhere(mask)».mean(axis=0))\n'),
        "check": """\
check("area", area, 197)
check("center", center, (32.0, 25.0))
check("넓이 ≈ π × 8²", abs(area - np.pi * 64) < 10, True)""",
        "hints": ["조건을 모두 만족하려면 `&`, 참인 칸의 좌표 목록은 `np.argwhere`입니다.", "빈칸은 `&`와 `argwhere(mask)`입니다."],
        "explain": "공은 197칸으로, 반지름 8인 원의 넓이 π × 64 ≈ 201과 거의 같습니다. 무게중심은 공을 그린 중심 (32, 25)입니다. 첫 조건을 `|`(또는)로 묶으면 빨강이 250인 해까지 들어가 넓이와 중심이 틀어집니다.",
        "wrong": ['G, B = img[:, :, 1], img[:, :, 2]\nmask = (R > 150) | (G < 100) & (B < 100)\narea = int(mask.sum())\ncenter = tuple(round(float(v), 1) for v in np.argwhere(mask).mean(axis=0))\n'],
    },
    {
        "concept": """\
---
## 🔹 밝기 히스토그램
그림 전체에서 밝기가 어떻게 분포하는지 막대로 셉니다. 0~1을 같은 폭의 칸(bin)으로 나눠 칸마다 화소 수를 셉니다. 노출이 부족한 사진은 왼쪽에, 과다한 사진은 오른쪽에 쏠립니다.

```python
counts, edges = np.histogram(gray, bins=5, range=(0, 1))
```
`range=(0, 1)`을 주지 않으면 그림의 최솟값~최댓값을 나누기 때문에, 그림마다 칸 경계가 달라져 비교할 수 없습니다.""",
        "title": "히스토그램",
        "level": "중",
        "prompt": "- `gray`의 밝기를 0~1 구간 다섯 칸으로 나눠 센 `counts`(목록)를 만드시오. (빈칸 2개)\n- 화소가 가장 많은 칸의 왼쪽 경계를 `peak_left`에 저장하시오.",
        **mk('counts, edges = np.histogram(gray, bins=«5», range=«(0, 1)»)\ncounts = counts.tolist()\npeak_left = round(float(edges[int(np.argmax(counts))]), 1)\n'),
        "check": """\
check("counts", counts, [0, 197, 1599, 2891, 113])
check("총 화소 수", sum(counts), 4800)
check("peak_left", peak_left, 0.6)""",
        "hints": ["칸 수는 5, 구간은 튜플 `(0, 1)`입니다.", "빈칸은 `5`와 `(0, 1)`입니다."],
        "explain": "화소 4,800개 대부분이 0.4~0.8 사이에 있습니다. 하늘(0.6~0.8)이 2,891개로 가장 많고, 풀밭(0.49)이 0.4~0.6 칸, 공(0.31)이 0.2~0.4 칸, 해가 0.8~1 칸에 들어갑니다. 가장 어두운 칸(0~0.2)만 비어 있습니다. `range`를 주지 않으면 가장 어두운 값부터 가장 밝은 값까지(0.31~0.84)를 다섯으로 나눠 전혀 다른 숫자가 나옵니다.",
        "wrong": ['counts, edges = np.histogram(gray, bins=5)\ncounts = counts.tolist()\npeak_left = round(float(edges[int(np.argmax(counts))]), 1)\n'],
    },
    {
        "concept": """\
---
## 🔹 한 물체만 색 남기기
마스크는 **배열 인덱스**로도 쓸 수 있습니다. `out[mask] = img[mask]`는 마스크가 참인 칸에만 원래 색을 덮어씁니다. 회색조 그림을 세 채널로 쌓아 컬러 모양으로 만든 뒤, 공 자리만 원래 색을 넣으면 '공만 빨간' 그림이 됩니다.

```python
gray3 = np.stack([gray, gray, gray], axis=-1)   # (60, 80, 3), 0~1
out = gray3.copy()
out[mask] = img[mask] / 255
```""",
        "title": "색 남기기 효과",
        "level": "중",
        "prompt": "- `gray`를 세 채널로 쌓은 `gray3`를 만드시오. (빈칸 1개)\n- `gray3`를 복사한 `out`에서 **공 자리만** 원래 색(0~1로 바꾼)을 넣으시오. (빈칸 1개)\n- `ax5`에 `out`을 그리시오.",
        **mk('import matplotlib.pyplot as plt\n\ngray3 = np.stack([gray, gray, gray], axis=«-1»)\nout = gray3.copy()\nout[«mask»] = img[mask] / 255\nfig5, ax5 = plt.subplots()\nax5.imshow(out)\n'),
        "check": """\
check("out 모양", out.shape, (60, 80, 3))
check("공 중심 색", [round(float(v), 3) for v in out[32, 25]], [0.863, 0.157, 0.157])
check("해 중심은 회색", bool(np.allclose(out[10, 65, 0], out[10, 65, 2])), True)
check("그림 모양", ax5.images[0].get_array().shape, (60, 80, 3))""",
        "hints": ["채널을 마지막 자리에 쌓으려면 `axis=-1`, 원래 색을 넣을 자리는 공 마스크입니다.", "빈칸은 `-1`과 `mask`입니다."],
        "explain": "공만 빨갛고 하늘·풀밭·해는 회색인 그림이 됩니다. `axis=0`으로 쌓으면 (3, 60, 80)이 되어 컬러 그림으로 그릴 수 없습니다. `~mask`(마스크의 반대)를 쓰면 공만 회색이고 나머지가 컬러인 반대 효과가 납니다.",
        "wrong": ['import matplotlib.pyplot as plt\n\ngray3 = np.stack([gray, gray, gray], axis=-1)\nout = gray3.copy()\nout[~mask] = img[~mask] / 255\nfig5, ax5 = plt.subplots()\nax5.imshow(out)\n'],
    },
]
