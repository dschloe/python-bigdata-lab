"""이미지 6: CNN 한 층을 손으로 (창작 문제, numpy로 그린 그림)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _aidata import IMG_NOTE, mk  # noqa: E402

SLUG = "i06_cnn"
TITLE = "6. CNN 한 층을 손으로"
INTRO = f"""\
**목표:** 합성곱 신경망(CNN)의 한 층을 라이브러리 없이 numpy로 직접 만듭니다. 합성곱 → ReLU → 최대 풀링 → 특징 → 완전연결 + 소프트맥스 순서로, 세로 막대와 가로 막대 그림을 가르는 작은 신경망을 손으로 조립하고 매개변수 수를 세어 봅니다. 학습(가중치를 스스로 찾기)은 하지 않고, 커널을 사람이 정해 줍니다.
{IMG_NOTE}

**예상 시간:** 40분 · 처음 한 번 numpy 약 8MB를 받아요(그다음부터는 브라우저에 저장돼 빨라요)"""

HEAD = (
    'import numpy as np\n\n'
    '# 6×6 그림 20장: 짝수 번째는 세로 막대, 홀수 번째는 가로 막대(세로 막대는 열 1·3, 가로 막대는 행 2·4), 잡음 표준편차 0.15\n'
    'rng = np.random.default_rng(31)\n'
    'X, y = [], []\n'
    'for i in range(20):\n'
    '    x = np.zeros((6, 6))\n'
    '    if i % 2 == 0:\n        x[:, 1 + i % 4] = 1.0     # 세로 막대\n'
    '    else:\n        x[1 + i % 4, :] = 1.0     # 가로 막대\n'
    '    X.append(x + rng.normal(0, 0.15, (6, 6)))\n'
    '    y.append(i % 2)                # 0 = 세로, 1 = 가로\n'
    'X, y = np.array(X), np.array(y)\n'
    'k_v = np.array([[-1, 2, -1], [-1, 2, -1], [-1, 2, -1]], dtype=float)   # 세로 선 찾기 커널\n'
    'k_h = k_v.T                                                              # 가로 선 찾기 커널\n'
    'bar = np.zeros((6, 6))\nbar[:, 2] = 1.0                    # 잡음 없는 세로 막대(열 2)\n'
)

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 합성곱 층 = 3수업의 커널을 미끄러뜨리기
CNN의 첫 층은 3수업에서 한 일과 똑같습니다. 3×3 커널을 그림 위로 한 칸씩 옮기며 곱해 더합니다. 다른 점은 두 가지입니다.

- 그림 밖으로 나가지 않는 자리만 계산합니다(**valid**). 6×6 그림에 3×3 커널이면 결과는 (6 − 3 + 1) × (6 − 3 + 1) = **4×4**.
- 커널 숫자를 사람이 정하지 않고 **학습으로 찾습니다**. (이 수업에서는 사람이 정해 줍니다.)

참고로 딥러닝에서 말하는 '합성곱'은 수학 교과서의 합성곱과 달리 커널을 뒤집지 않습니다. 3수업의 `correlate`와 같은 계산입니다.

```
k_v (세로 선 찾기)      세로 선 위: 2+2+2 = 6
 −1  2 −1              선 옆:    −1−1−1 = −3
 −1  2 −1              빈 곳:     0
 −1  2 −1
```""",
        "title": "합성곱 함수 만들기",
        "level": "중",
        "prompt": "6×6 그림 20장 `X`(짝수 번째 세로 막대, 홀수 번째 가로 막대, 잡음 포함), 정답 `y`(0 세로, 1 가로), 커널 `k_v`, `k_h`, 잡음 없는 세로 막대 `bar`가 준비되어 있다.\n- 그림 밖으로 나가지 않는 자리만 계산하는 `conv2d(x, k)`를 완성하시오. (빈칸 2개)\n- `bar`에 `k_v`를 적용한 결과를 `z_bar`에 저장하시오.",
        **mk(HEAD + '\n\ndef conv2d(x, k):\n    kh, kw = k.shape\n    H, W = x.shape[0] - kh «+ 1», x.shape[1] - kw + 1\n    out = np.zeros((H, W))\n    for i in range(H):\n        for j in range(W):\n            out[i, j] = (x«[i:i + kh, j:j + kw]» * k).sum()\n    return out\n\n\nz_bar = conv2d(bar, k_v)\n'),
        "check": """\
check("z_bar 모양", z_bar.shape, (4, 4))
check("z_bar 첫 행", z_bar[0].tolist(), [-3.0, 6.0, -3.0, 0.0])
check("가로 커널로는", conv2d(bar, k_h)[0].tolist(), [0.0, 0.0, 0.0, 0.0])""",
        "hints": ["결과 크기는 '그림 크기 − 커널 크기 + 1', 창은 i행부터 커널 높이만큼, j열부터 커널 너비만큼입니다.", "빈칸은 `+ 1`과 `[i:i + kh, j:j + kw]`입니다."],
        "explain": "결과는 4×4이고, 각 행이 [−3, 6, −3, 0]입니다. 창이 막대 한가운데에 올 때(j=1, 열 1~3) 6, 막대가 창의 가장자리 열에 걸리면 −3, 막대가 창 밖이면 0입니다. 가로 선 커널로는 세로 막대에서 0만 나옵니다(위·아래·가운데 줄이 같은 값이라 2 − 1 − 1 = 0). `+ 1`을 빼면 결과가 3×3으로 줄어 오른쪽 끝 열과 맨 아래 행을 빠뜨립니다.",
        "wrong": [HEAD + '\n\ndef conv2d(x, k):\n    kh, kw = k.shape\n    H, W = x.shape[0] - kh, x.shape[1] - kw\n    out = np.zeros((H, W))\n    for i in range(H):\n        for j in range(W):\n            out[i, j] = (x[i:i + kh, j:j + kw] * k).sum()\n    return out\n\n\nz_bar = conv2d(bar, k_v)\n'],
    },
    {
        "concept": """\
---
## 🔹 ReLU: 음수는 0으로
합성곱 결과에는 음수(−3)도 나옵니다. CNN은 다음 단계로 넘기기 전에 **ReLU**를 씌웁니다.

> ReLU(z) = max(0, z)   — 양수는 그대로, 음수는 0

'이 자리에 세로 선이 있다'는 **양의 증거**만 남기고, '선이 아니다'라는 음의 신호는 버리는 셈입니다. 이 단순한 꺾임이 있어야 층을 여러 개 쌓았을 때 직선 하나보다 복잡한 경계를 만들 수 있습니다.

```python
np.maximum(0, z)
```""",
        "title": "ReLU",
        "level": "하",
        "prompt": "- `relu(z)`를 완성하시오. (빈칸 1개)\n- 잡음이 있는 첫 그림 `X[0]`(세로 막대)에 `k_v`로 합성곱한 뒤 ReLU를 씌운 `a0`을 만들고, 0보다 큰 칸 수를 `n_pos`에 저장하시오. (빈칸 1개)",
        **mk('def relu(z):\n    return np.«maximum»(0, z)\n\n\na0 = relu(conv2d(«X[0]», k_v))\nn_pos = int((a0 > 0).sum())\n'),
        "check": """\
check("relu([-3, 0, 6])", relu(np.array([-3.0, 0.0, 6.0])).tolist(), [0.0, 0.0, 6.0])
check("a0 모양", a0.shape, (4, 4))
check("a0 최솟값", float(a0.min()), 0.0)
check("n_pos", n_pos, 9)""",
        "hints": ["두 값 중 큰 것을 칸마다 고르는 함수는 `np.maximum`, 첫 그림은 `X[0]`입니다.", "빈칸은 `maximum`과 `X[0]`입니다."],
        "explain": "ReLU 뒤에는 음수가 사라져 최솟값이 0입니다. 잡음 때문에 막대가 지나는 열 말고도 몇몇 칸이 작은 양수가 되어 살아남습니다. 절댓값(`np.abs`)을 쓰면 '선 옆'의 −3이 +3이 되어, 선이 없는 자리까지 강한 증거로 둔갑합니다.",
        "wrong": ['def relu(z):\n    return np.abs(z)\n\n\na0 = relu(conv2d(X[0], k_v))\nn_pos = int((a0 > 0).sum())\n'],
    },
    {
        "concept": """\
---
## 🔹 최대 풀링: 2×2마다 가장 큰 값
합성곱 결과를 2×2 칸씩 묶어 **가장 큰 값 하나만** 남기면 크기가 가로·세로 절반이 됩니다(4×4 → 2×2).

```
 1  5 | 2  7          5  7
 3  0 | 6  4    →
 ─────┼─────          9  8
 9  2 | 8  1
 4  6 | 3  0
```
- 계산할 양이 줄고
- 선이 한 칸 옆으로 움직여도 같은 2×2 안이면 결과가 같아 **위치가 조금 바뀌어도 덜 흔들립니다.**

numpy에서는 (h, w)를 (h/2, 2, w/2, 2)로 접고 두 '2' 축에서 최댓값을 구하면 한 줄로 됩니다.""",
        "title": "최대 풀링",
        "level": "중",
        "prompt": "- 2×2 최대 풀링 `maxpool(a)`를 완성하시오. (빈칸 1개)\n- `a0`을 풀링한 결과를 `p0`에 저장하시오. (빈칸 1개)",
        **mk('def maxpool(a):\n    h, w = a.shape\n    return a.reshape(h // 2, 2, w // 2, 2).max(axis=«(1, 3)»)\n\n\np0 = «maxpool(a0)»\n'),
        "check": """\
check("예시", maxpool(np.array([[1, 5, 2, 7], [3, 0, 6, 4], [9, 2, 8, 1], [4, 6, 3, 0]])).tolist(), [[5, 7], [9, 8]])
check("p0 모양", p0.shape, (2, 2))
check("p0 합(반올림)", round(float(p0.sum()), 2), 14.38)""",
        "hints": ["접은 모양 (h/2, 2, w/2, 2)에서 '2' 자리는 1번과 3번 축입니다. 풀링할 대상은 ReLU 결과 `a0`입니다.", "빈칸은 `(1, 3)`과 `maxpool(a0)`입니다."],
        "explain": "예시 4×4는 [[5, 7], [9, 8]]이 됩니다. `a0`은 2×2로 줄어듭니다. 축을 (0, 2)로 고르면 '같은 2×2 묶음'이 아니라 멀리 떨어진 칸끼리 비교하게 되어 예시가 [[9, 7], [6, 6]]처럼 틀린 값이 나옵니다.",
        "wrong": ['def maxpool(a):\n    h, w = a.shape\n    return a.reshape(h // 2, 2, w // 2, 2).max(axis=(0, 2))\n\n\np0 = maxpool(a0)\n'],
    },
    {
        "concept": """\
---
## 🔹 특징 두 개로 가르기
커널 두 개(세로 선, 가로 선)마다 **합성곱 → ReLU → 풀링 → 합**을 하면, 그림 한 장이 숫자 두 개(특징)로 요약됩니다.

```
그림 6×6 ─┬─ k_v → ReLU → 풀링 → 합 → f_v  (세로 선 증거)
          └─ k_h → ReLU → 풀링 → 합 → f_h  (가로 선 증거)
```
이제 '가로 증거가 세로 증거보다 크면 가로 막대'라는 규칙 하나로 분류할 수 있습니다. 실제 CNN은 이런 커널을 수십~수백 개 두고, 그 숫자들을 학습으로 찾습니다.""",
        "title": "특징 뽑고 분류하기",
        "level": "상",
        "prompt": "- 그림 한 장에서 특징 [f_v, f_h]를 만드는 `features(x)`를 완성하시오. (빈칸 1개)\n- 20장 전체의 특징 `F`(20 × 2)를 만들고, 가로 증거가 더 크면 1(가로), 아니면 0(세로)으로 예측한 `pred`의 정확도를 `acc`에 저장하시오. (빈칸 1개)\n- 세로 막대 그림들의 f_v 평균을 소수 둘째 자리까지 `fv_mean_v`에 저장하시오.",
        **mk('def features(x):\n    return np.array([maxpool(relu(conv2d(x, k))).sum() for k in «(k_v, k_h)»])\n\n\nF = np.array([features(x) for x in X])\npred = (F[:, 1] «>» F[:, 0]).astype(int)\nacc = float((pred == y).mean())\nfv_mean_v = round(float(F[y == 0, 0].mean()), 2)\n'),
        "check": """\
check("F 모양", F.shape, (20, 2))
check("acc", acc, 1.0)
check("fv_mean_v", fv_mean_v, 13.43)
check("세로 그림의 f_h 평균(반올림)", round(float(F[y == 0, 1].mean()), 2), 2.5)""",
        "hints": ["커널 두 개를 세로 → 가로 순서로 돌리고, 가로 증거(1번 열)가 '더 크면' 가로입니다.", "빈칸은 `(k_v, k_h)`와 `>`입니다."],
        "explain": "20장 모두 맞힙니다. 세로 막대 그림에서 세로 증거는 평균 13.4이지만 가로 증거는 잡음이 남긴 2.5뿐입니다. 커널 순서를 (k_h, k_v)로 바꾸면 특징 열의 뜻이 뒤바뀌어 예측이 모두 반대로 나옵니다.",
        "wrong": ['def features(x):\n    return np.array([maxpool(relu(conv2d(x, k))).sum() for k in (k_h, k_v)])\n\n\nF = np.array([features(x) for x in X])\npred = (F[:, 1] > F[:, 0]).astype(int)\nacc = float((pred == y).mean())\nfv_mean_v = round(float(F[y == 0, 0].mean()), 2)\n'],
    },
    {
        "concept": """\
---
## 🔹 완전연결 층과 소프트맥스, 그리고 매개변수 수
CNN의 마지막은 특징에 가중치를 곱해 클래스마다 점수(logit)를 내고, **소프트맥스**로 확률로 바꿉니다.

> 확률ᵢ = e^(점수ᵢ) ÷ Σ e^(점수ⱼ)     (모두 양수, 합 1)

```python
logits = F @ W.T + b              # (20, 2)
e = np.exp(logits - logits.max(axis=1, keepdims=True))   # 큰 수 넘침 방지
probs = e / e.sum(axis=1, keepdims=True)
```
**매개변수 수**도 세어 봅니다. 커널 하나는 3×3 = 9개 + 편향 1개(실제 CNN 층에는 커널마다 편향이 하나 붙으므로 함께 셉니다. 이 수업의 `conv2d`에는 편향이 없습니다), 완전연결은 (특징 2 × 클래스 2) + 편향 2. 그림 36칸을 바로 완전연결에 넣으면 36 × 2 + 2개가 필요합니다. 합성곱은 **같은 커널을 그림 전체에 돌려 쓰기** 때문에 그림이 커져도 매개변수가 늘지 않습니다.""",
        "title": "확률로 바꾸기",
        "level": "상",
        "prompt": "- 가중치 `W = [[0.2, -0.2], [-0.2, 0.2]]`, 편향 `b = [0, 0]`으로 점수 `logits`를 구하고, 소프트맥스 확률 `probs`를 만드시오. (빈칸 2개)\n- 정답 클래스의 확률 평균을 소수 셋째 자리까지 `p_correct`에 저장하시오.\n- CNN(커널 2개 + 완전연결)의 매개변수 수를 `n_cnn`에, 그림을 바로 완전연결에 넣을 때의 수를 `n_dense`에 저장했다.",
        **mk('W = np.array([[0.2, -0.2], [-0.2, 0.2]])\nb = np.zeros(2)\nlogits = F @ W.T + b\ne = np.«exp»(logits - logits.max(axis=1, keepdims=True))\nprobs = e / e.«sum(axis=1, keepdims=True)»\np_correct = round(float(probs[np.arange(20), y].mean()), 3)\nn_cnn = 2 * (3 * 3 + 1) + (2 * 2 + 2)\nn_dense = 36 * 2 + 2\n'),
        "check": """\
check("probs 행 합", np.round(probs.sum(axis=1), 6).tolist(), [1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0])
check("p_correct", p_correct, 0.984)
check("n_cnn, n_dense", (n_cnn, n_dense), (26, 74))""",
        "hints": ["지수 함수는 `np.exp`, 확률은 행마다 합으로 나눕니다(`axis=1`, 모양 유지).", "빈칸은 `exp`와 `sum(axis=1, keepdims=True)`입니다."],
        "explain": "확률은 행마다 합이 1이고, 정답 클래스의 확률은 평균 0.984입니다. 두 특징의 차이가 11 안팎이라 두 점수의 차이가 0.4 × 11 ≈ 4.4, 확률로는 e^4.4 ≈ 80 대 1이 되어서입니다. 매개변수는 CNN 26개, 바로 완전연결은 74개입니다. 100×100 그림이라면 완전연결은 2만 개를 넘지만 커널은 여전히 9개 + 편향입니다. 모든 칸의 합(`e.sum()`)으로 나누면 20장의 확률을 한꺼번에 나눠 가져 행 합이 1이 되지 않습니다.",
        "wrong": ['W = np.array([[0.2, -0.2], [-0.2, 0.2]])\nb = np.zeros(2)\nlogits = F @ W.T + b\ne = np.exp(logits - logits.max(axis=1, keepdims=True))\nprobs = e / e.sum()\np_correct = round(float(probs[np.arange(20), y].mean()), 3)\nn_cnn = 2 * (3 * 3 + 1) + (2 * 2 + 2)\nn_dense = 36 * 2 + 2\n'],
    },
]
