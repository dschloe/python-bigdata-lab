"""이미지 3: 필터와 합성곱 (창작 문제, numpy로 그린 그림)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _aidata import IMG_NOTE, mk  # noqa: E402

SLUG = "i03_filters"
TITLE = "3. 필터와 합성곱"
INTRO = f"""\
**목표:** 작은 창(커널)을 그림 위로 미끄러뜨리며 곱해 더하는 **합성곱**을 손으로 한 칸 계산해 보고, `scipy.ndimage`로 그림 전체에 적용합니다. 가장자리 처리, 평균 필터와 중앙값 필터의 잡음 제거, 가우시안 흐림, 선명하게 하기를 비교합니다. 다음 수업의 가장자리 찾기와 마지막 수업의 CNN이 모두 이 계산 위에 서 있습니다.
{IMG_NOTE}

**예상 시간:** 35분 · 처음 한 번 numpy·scipy·scikit-image·matplotlib 약 25MB를 받아요(그다음부터는 브라우저에 저장돼 빨라요)"""

HEAD = (
    'import numpy as np\nfrom scipy import ndimage as ndi\n\n'
    'tiny = np.arange(25, dtype=float).reshape(5, 5)     # 0~24가 차례로 든 5×5\n'
    '# 40×40 그림: 검은 바탕에 흰 네모(10~29행, 10~29열), 그리고 소금·후추 잡음을 뿌린 판\n'
    'clean = np.zeros((40, 40))\nclean[10:30, 10:30] = 1.0\n'
    'rng = np.random.default_rng(11)\n_ = rng.normal(0, 0.2, clean.shape)      # (난수 순서 맞추기용)\n'
    'sp = clean.copy()\nm = rng.random(clean.shape)\nsp[m < 0.05] = 0.0                       # 후추(검은 점)\nsp[m > 0.95] = 1.0                       # 소금(흰 점)\n'
)

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 창 하나를 곱해 더하기
3×3 **커널**(가중치 표)을 그림의 3×3 부분에 겹쳐, 같은 자리끼리 곱한 뒤 모두 더하면 새 그림의 한 칸이 됩니다. 커널을 한 칸씩 옮기며 반복하면 새 그림 전체가 나옵니다.

```
그림 일부        커널(평균)          새 칸
 6  7  8        1/9 1/9 1/9
11 12 13   ×    1/9 1/9 1/9    →   (6+7+8+11+…+18) / 9 = 12
16 17 18        1/9 1/9 1/9
```
커널이 무엇이냐에 따라 흐리게(평균), 가장자리 찾기(차이), 선명하게 등 전혀 다른 일을 합니다.""",
        "title": "한 칸 손으로 계산",
        "level": "하",
        "prompt": "0~24가 든 5×5 배열 `tiny`가 있다.\n- 가운데 칸(2, 2)을 중심으로 한 3×3 부분 `win`을 잘라 내시오. (빈칸 1개)\n- 평균 커널 `k_mean`(모든 칸 1/9)과 좌우 차이 커널 `k_dx`를 `win`에 곱해 더한 값을 `v_mean`, `v_dx`에 저장하시오. (빈칸 1개)",
        **mk(HEAD + 'win = tiny«[1:4, 1:4]»\nk_mean = np.ones((3, 3)) / 9\nk_dx = np.array([[0, 0, 0], [-1, 0, 1], [0, 0, 0]], dtype=float)\nv_mean = round(float((win * k_mean).«sum()»), 3)\nv_dx = float((win * k_dx).sum())\n'),
        "check": """\
check("win", win.astype(int).tolist(), [[6, 7, 8], [11, 12, 13], [16, 17, 18]])
check("v_mean", v_mean, 12.0)
check("v_dx", v_dx, 2.0)""",
        "hints": ["가운데 칸 (2, 2)의 위아래·좌우 한 칸씩이면 행·열 모두 1~3입니다. 곱한 뒤 모두 더하는 것은 `sum()`입니다.", "빈칸은 `[1:4, 1:4]`와 `sum()`입니다."],
        "explain": "평균 커널은 아홉 칸의 평균 12를 줍니다. 좌우 차이 커널은 오른쪽 칸 13에서 왼쪽 칸 11을 빼 2를 줍니다. `tiny`는 오른쪽으로 갈 때마다 1씩 커지니, 두 칸 떨어진 차이가 2인 것이 맞습니다. `[2:5, 2:5]`로 자르면 중심이 (3, 3)으로 옮겨 갑니다.",
        "wrong": [HEAD + 'win = tiny[2:5, 2:5]\nk_mean = np.ones((3, 3)) / 9\nk_dx = np.array([[0, 0, 0], [-1, 0, 1], [0, 0, 0]], dtype=float)\nv_mean = round(float((win * k_mean).sum()), 3)\nv_dx = float((win * k_dx).sum())\n'],
    },
    {
        "concept": """\
---
## 🔹 그림 전체에: correlate와 convolve
`scipy.ndimage`가 모든 칸에 대해 이 계산을 해 줍니다. 두 함수가 있습니다.

- `ndi.correlate(img, k)`: 커널을 **그대로** 겹쳐 곱해 더함 (앞 문제의 손 계산)
- `ndi.convolve(img, k)`: 커널을 **상하좌우로 뒤집어** 겹침 (수학의 합성곱 정의)

평균 커널처럼 대칭인 커널은 둘의 결과가 같지만, 좌우 차이 커널은 부호가 반대로 나옵니다.

**가장자리 칸**은 창이 그림 밖으로 삐져나옵니다. 밖을 무엇으로 채울지 `mode`로 정합니다: `"constant"`(0으로), `"nearest"`(가장 가까운 칸 값으로), 기본값 `"reflect"`(거울처럼).""",
        "title": "그림 전체와 가장자리",
        "level": "중",
        "prompt": "- `ndi.correlate`로 `tiny`에 `k_dx`를 적용한 결과의 가운데 값을 `corr_c`에, `ndi.convolve`로 적용한 가운데 값을 `conv_c`에 저장하시오. (빈칸 1개)\n- 평균 커널을 `mode=\"constant\"`로 적용한 결과의 왼쪽 위 모서리 값을 소수 셋째 자리까지 `corner_const`에, `mode=\"nearest\"`일 때를 `corner_near`에 저장하시오. (빈칸 1개)",
        **mk('corr_c = float(ndi.correlate(tiny, k_dx)[2, 2])\nconv_c = float(ndi.«convolve»(tiny, k_dx)[2, 2])\ncorner_const = round(float(ndi.correlate(tiny, k_mean, mode=«"constant"»)[0, 0]), 3)\ncorner_near = round(float(ndi.correlate(tiny, k_mean, mode="nearest")[0, 0]), 3)\n'),
        "check": """\
check("corr_c, conv_c", (corr_c, conv_c), (2.0, -2.0))
check("corner_const", corner_const, 1.333)
check("corner_near", corner_near, 2.0)""",
        "hints": ["커널을 뒤집어 겹치는 함수는 `convolve`, 밖을 0으로 채우는 방식은 `\"constant\"`입니다.", "빈칸은 `convolve`와 `\"constant\"`입니다."],
        "explain": "correlate는 손 계산과 같은 2, convolve는 커널을 뒤집어 −2가 나옵니다. 모서리 (0, 0)에서 0으로 채우면 진짜 칸 네 개(0, 1, 5, 6)만 더해 9로 나누니 1.333으로 어두워집니다. 가장 가까운 값으로 채우면 밖이 0·0·1·5 같은 이웃 값으로 채워져 2.0입니다. 0으로 채우는 방식은 그림 가장자리에 검은 테두리를 만드는 흔한 원인입니다.",
        "wrong": ['corr_c = float(ndi.correlate(tiny, k_dx)[2, 2])\nconv_c = float(ndi.correlate(tiny, k_dx)[2, 2])\ncorner_const = round(float(ndi.correlate(tiny, k_mean)[0, 0]), 3)\ncorner_near = round(float(ndi.correlate(tiny, k_mean, mode="nearest")[0, 0]), 3)\n'],
    },
    {
        "concept": """\
---
## 🔹 잡음 지우기: 평균 vs 중앙값
**소금·후추 잡음**은 몇몇 칸이 갑자기 0이나 1로 튀는 잡음입니다.

- 평균 필터: 이웃 아홉 칸의 평균 → 튄 값이 이웃에 번져 얼룩이 남음
- 중앙값 필터: 이웃 아홉 칸을 줄 세워 **가운데 값** → 튄 값 한두 개는 무시됨

```python
ndi.median_filter(img, size=3)     # 합성곱이 아니라 '정렬'이라 커널이 없음
```
잘 지웠는지는 깨끗한 원본과의 평균 제곱 오차(MSE)로 잽니다.""",
        "title": "소금·후추 잡음 지우기",
        "level": "중",
        "prompt": "- 잡음 그림 `sp`에 평균 필터(`k_mean`, `mode=\"nearest\"`)와 3×3 중앙값 필터를 적용해 `f_mean`, `f_med`를 만드시오. (빈칸 1개)\n- 원본 `clean`과의 MSE를 소수 넷째 자리까지 `mse`(사전: `raw`, `mean`, `median`)에 담으시오. (빈칸 1개)",
        **mk('f_mean = ndi.correlate(sp, k_mean, mode="nearest")\nf_med = ndi.«median_filter»(sp, size=3)\n\n\ndef mse_to_clean(a):\n    return round(float(((a - «clean») ** 2).mean()), 4)\n\n\nmse = {"raw": mse_to_clean(sp), "mean": mse_to_clean(f_mean), "median": mse_to_clean(f_med)}\n'),
        "check": """\
check("잡음 칸 수", int((sp != clean).sum()), 73)
check("mse", mse, {'raw': 0.0456, 'mean': 0.019, 'median': 0.0025})""",
        "hints": ["중앙값 필터 함수는 `ndi.median_filter`, 비교 대상은 깨끗한 원본입니다.", "빈칸은 `median_filter`와 `clean`입니다."],
        "explain": "평균 필터는 오차를 절반 남짓 줄이지만, 중앙값 필터는 거의 다 지웁니다(0.0456 → 0.0025). 평균 필터는 튄 값을 이웃과 나눠 가져 희미한 얼룩이 넓게 남고, 네모 모서리까지 흐려 오차가 생깁니다. 중앙값 필터는 튄 값을 버리고 모서리도 비교적 지킵니다. 비교 대상을 `sp`로 두면 '원래 잡음과 얼마나 비슷한가'를 재는 엉뚱한 숫자가 됩니다.",
        "wrong": ['f_mean = ndi.correlate(sp, k_mean, mode="nearest")\nf_med = ndi.median_filter(sp, size=3)\n\n\ndef mse_to_clean(a):\n    return round(float(((a - sp) ** 2).mean()), 4)\n\n\nmse = {"raw": mse_to_clean(sp), "mean": mse_to_clean(f_mean), "median": mse_to_clean(f_med)}\n'],
    },
    {
        "concept": """\
---
## 🔹 가우시안 흐림
평균 필터는 아홉 칸에 똑같은 가중치를 줍니다. **가우시안 필터**는 가운데에 큰 가중치, 멀어질수록 작은 가중치(종 모양)를 줘서 더 자연스럽게 흐립니다. `sigma`가 종의 폭이라, 클수록 멀리까지 섞여 더 흐려집니다.

```
가중치  ▁▂▅█▅▂▁  (sigma 작음)      ▂▃▄▅▄▃▂  (sigma 큼)
```
```python
from skimage.filters import gaussian
gaussian(clean, sigma=2)
```""",
        "title": "sigma와 흐림",
        "level": "중",
        "prompt": "- `sigma` 1, 2, 4마다 `clean`에 가우시안 필터를 적용해, 네모 왼쪽 끝 칸(20, 10)과 네모 밖 다섯 칸 떨어진 칸(20, 5)의 값을 소수 셋째 자리까지 `edge_in`, `outside`(사전, 키는 sigma)에 담으시오. (빈칸 2개)",
        **mk('from skimage.filters import gaussian\n\nedge_in, outside = {}, {}\nfor s in [1, 2, 4]:\n    g = «gaussian»(clean, sigma=«s»)\n    edge_in[s] = round(float(g[20, 10]), 3)\n    outside[s] = round(float(g[20, 5]), 3)\n'),
        "check": """\
check("edge_in", edge_in, {1: 0.699, 2: 0.6, 4: 0.543})
check("outside", outside, {1: 0.0, 2: 0.011, 4: 0.128})""",
        "hints": ["함수 이름은 `gaussian`, 폭에는 반복 변수를 줍니다.", "빈칸은 `gaussian`과 `s`입니다."],
        "explain": "sigma가 커질수록 네모 안쪽 끝은 0.70 → 0.60 → 0.54로 어두워지고(밖의 검정이 섞여 들어옴), 다섯 칸 밖은 0 → 0.01 → 0.13으로 밝아집니다(네모의 흰색이 번져 나감). 경계가 점점 넓고 흐릿한 띠가 됩니다. sigma를 하나로 고정하면 세 값이 같습니다.",
        "wrong": ['from skimage.filters import gaussian\n\nedge_in, outside = {}, {}\nfor s in [1, 2, 4]:\n    g = gaussian(clean, sigma=1)\n    edge_in[s] = round(float(g[20, 10]), 3)\n    outside[s] = round(float(g[20, 5]), 3)\n'],
    },
    {
        "concept": """\
---
## 🔹 선명하게 하기
흐린 그림의 경계를 다시 또렷하게 만드는 커널도 있습니다.

```
 0 −1  0
−1  5 −1      가운데는 크게(5), 이웃은 빼기(−1)
 0 −1  0      합 = 1 → 평평한 곳은 밝기가 그대로
```
평평한 곳에서는 '5 × 값 − 4 × 같은 값 = 값'이라 그대로이고, 경계에서는 이웃과의 차이가 부풀려집니다. 결과가 0~1을 벗어날 수 있어 `np.clip`으로 자릅니다.""",
        "title": "흐림 → 선명",
        "level": "중",
        "prompt": "- `clean`을 sigma 1로 흐린 `blur`에 선명하게 하기 커널 `k_sharp`를 적용하고 0~1로 자른 `sharp`를 만드시오. (빈칸 1개)\n- 네모 왼쪽 경계의 밝기 차(`[20, 10]` − `[20, 9]`)를 `blur`, `sharp`에서 소수 셋째 자리까지 `jump_blur`, `jump_sharp`에 저장하시오.\n- 1행 3열 그림(`fig5`)에 `clean`, `blur`, `sharp`를 회색조로 그리시오. (빈칸 1개)",
        **mk('import matplotlib.pyplot as plt\n\nblur = gaussian(clean, sigma=1)\nk_sharp = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]], dtype=float)\nsharp = np.clip(ndi.correlate(blur, «k_sharp», mode="nearest"), 0, 1)\njump_blur = round(float(blur[20, 10] - blur[20, 9]), 3)\njump_sharp = round(float(sharp[20, 10] - sharp[20, 9]), 3)\nfig5, axes5 = plt.subplots(1, 3, figsize=(8, 3))\nfor ax, im, name in zip(axes5, [clean, blur, sharp], ["clean", "blur", "sharp"]):\n    ax.imshow(im, cmap=«"gray"», vmin=0, vmax=1)\n    ax.set_title(name)\n'),
        "check": """\
check("커널 합", float(k_sharp.sum()), 1.0)
check("jump_blur", jump_blur, 0.399)
check("jump_sharp", jump_sharp, 0.713)
check("그림 칸 수", len(fig5.axes), 3)
check("제목", [ax.get_title() for ax in fig5.axes], ['clean', 'blur', 'sharp'])""",
        "hints": ["흐린 그림에 적용할 커널은 `k_sharp`, 회색조 색지도는 `\"gray\"`입니다.", "빈칸은 `k_sharp`와 `\"gray\"`입니다."],
        "explain": "흐린 그림에서 경계의 밝기 차는 0.40이지만, 선명하게 하면 0.71로 커집니다. 커널 합이 1이라 네모 안쪽과 바깥 평평한 곳의 밝기는 그대로입니다. 평균 커널을 쓰면 한 번 더 흐려져 밝기 차가 더 작아집니다.",
        "wrong": ['import matplotlib.pyplot as plt\n\nblur = gaussian(clean, sigma=1)\nk_sharp = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]], dtype=float)\nsharp = np.clip(ndi.correlate(blur, k_mean, mode="nearest"), 0, 1)\njump_blur = round(float(blur[20, 10] - blur[20, 9]), 3)\njump_sharp = round(float(sharp[20, 10] - sharp[20, 9]), 3)\nfig5, axes5 = plt.subplots(1, 3, figsize=(8, 3))\nfor ax, im, name in zip(axes5, [clean, blur, sharp], ["clean", "blur", "sharp"]):\n    ax.imshow(im, cmap="gray", vmin=0, vmax=1)\n    ax.set_title(name)\n'],
    },
]
