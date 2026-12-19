"""통계 트랙 1: 기술통계, 가운데와 퍼짐 (창작 문제, 가상 자료)"""
import re

SLUG = "st01_descriptive"
TITLE = "1. 기술통계: 가운데와 퍼짐"
PACKAGES = ["numpy"]
INTRO = """\
**목표:** 자료 한 묶음을 숫자 몇 개로 요약합니다. 가운데(평균·중앙값)와 퍼짐(분산·표준편차·사분위범위)을 numpy로 직접 계산하고, 표본분산을 n이 아니라 n − 1로 나누는 이유를 시뮬레이션으로 확인합니다. 1.5·IQR 규칙으로 튀는 값을 찾고, z점수로 단위가 다른 두 점수를 비교합니다.
**유형:** 통계 트랙 · **도구:** numpy
**진행 방식:**
1. 개념 설명을 읽고 **Instructions**를 따라 합니다.
2. `____` 빈칸을 채워 완성합니다. (상 난이도는 `# 직접 작성` 아래에 직접 작성)
3. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다.

> numpy 트랙 5강(난수와 기술통계)에서 `mean`, `median`, `percentile`, `std(ddof=1)`을 한 번씩 써 봤습니다. 이 수업은 그 함수들이 **무엇을 계산하는지** 식으로 풀어 보고, 언제 어느 쪽을 써야 하는지 정합니다.
> 데이터는 직접 만든 **가상 자료**이고, 난수는 seed를 고정해 언제 실행해도 같습니다.

**예상 시간:** 40분"""


def _mk(t):
    return {"solution": re.sub(r"«(.*?)»", r"\1", t), "stub": re.sub(r"«(.*?)»", "____", t)}


def _wrong(t, a, b):
    """정답 코드에서 한 곳을 바꾼 그럴듯한 오답."""
    s = re.sub(r"«(.*?)»", r"\1", t)
    assert a in s, a
    return s.replace(a, b, 1)


P1 = 'import numpy as np\n\ncommute = np.array([12, 15, 9, 22, 18, 14, 11, 16, 13, 95])   # 학생 10명의 통학 시간(분)\nn1 = len(commute)\n\nc_mean = commute.«mean»()\ns1 = np.sort(commute)\nmed_hand = (s1[n1 // 2 - 1] + s1[«n1 // 2»]) / «2»\nc_median = np.median(commute)\n'
P2 = 'import numpy as np\n\nx2 = np.array([4, 8, 6, 5, 7])\nn2 = len(x2)\n\nss = ((x2 - x2.mean()) «** 2»).sum()      # 편차 제곱합\nvar_pop = ss / n2\nvar_samp = ss / («n2 - 1»)\nsd_samp = np.«sqrt»(var_samp)\nsame_as_numpy = bool(np.isclose(var_samp, x2.var(ddof=«1»)))\n'
P3 = 'import numpy as np\n\nrng3 = np.random.default_rng(301)\nsamples3 = rng3.normal(0, 2, size=(20000, 5))   # 모분산 4인 분포에서 크기 5인 표본 2만 개 (한 행 = 표본 하나)\n\nv0 = samples3.var(axis=«1», ddof=0).mean()\nv1 = samples3.var(axis=1, ddof=«1»).mean()\nratio3 = v0 / v1\n'
P4 = 'import numpy as np\n\ndeliv = np.array([28, 31, 25, 35, 30, 27, 33, 29, 26, 32, 34, 30, 58, 12, 31])   # 배달 15건의 걸린 시간(분)\n\nq1_4, q3_4 = np.percentile(deliv, [«25», «75»])\niqr4 = q3_4 - q1_4\nlow4 = q1_4 - «1.5» * iqr4\nhigh4 = q3_4 + 1.5 * iqr4\noutliers4 = np.sort(deliv[(deliv < low4) «|» (deliv > high4)])\n'
P5 = 'import numpy as np\n\nstat_sc = np.array([62, 70, 75, 58, 81, 66, 73, 69, 77, 64])   # 통계 시험\neng_sc = np.array([88, 79, 92, 85, 90, 83, 95, 81, 87, 80])    # 영어 시험 (같은 학생 순서)\n\nz_stat = (stat_sc - stat_sc.«mean»()) / stat_sc.«std»()\nz_eng = (eng_sc - eng_sc.mean()) / eng_sc.std()\n\nmj_stat = float(z_stat[«4»])   # 민지는 다섯 번째 학생\nmj_eng = float(z_eng[4])\nbetter = "stat" if mj_stat «>» mj_eng else "eng"\n'
P6_SOL = 'import numpy as np\n\nrng6 = np.random.default_rng(606)\nwaits6 = np.round(rng6.exponential(scale=4.0, size=200), 1)\n\n\ndef summarize(x):\n    q1, q3 = np.percentile(x, [25, 75])\n    iqr = q3 - q1\n    out = (x < q1 - 1.5 * iqr) | (x > q3 + 1.5 * iqr)\n    return {\n        "mean": float(x.mean()),\n        "median": float(np.median(x)),\n        "sd": float(x.std(ddof=1)),\n        "iqr": float(iqr),\n        "n_out": int(out.sum()),\n    }\n\n\ns6 = summarize(waits6)\n'

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 가운데를 재는 두 자: 평균과 중앙값
자료 $x_1, \\dots, x_n$의 **평균**은 모두 더해 개수로 나눈 값 $\\bar x = \\frac{1}{n}\\sum x_i$이고, **중앙값**은 크기 순으로 줄 세웠을 때 한가운데에 선 값입니다.

작은 예부터 봅시다. 용돈이 2, 3, 3, 4, 38(만 원)인 다섯 명이 있으면 평균은 10, 중앙값은 3입니다. 다섯 명 중 네 명이 4 이하인데 평균은 10입니다. 평균은 값의 **크기**를 모두 반영하므로 큰 값 하나에 끌려가고, 중앙값은 **순서**만 보므로 꿈쩍하지 않습니다.

개수가 짝수면 한가운데에 선 사람이 둘입니다. 이때 중앙값은 **가운데 두 값의 평균**입니다. 0부터 세는 파이썬 인덱스로는 정렬한 배열의 `n//2 - 1`번과 `n//2`번입니다.

```python
s = np.sort(np.array([7, 1, 5, 3]))   # [1 3 5 7]
(s[1] + s[2]) / 2                     # 4.0 = np.median(...)
```""",
        "title": "통학 시간의 가운데",
        "level": "하",
        "prompt": "- `commute`는 학생 10명의 통학 시간(분)이고, 한 명만 95분이 걸립니다.\n- 평균을 `c_mean`에 저장하시오. (빈칸 1개)\n- 정렬한 배열 `s1`에서 가운데 두 값의 평균으로 중앙값 `med_hand`를 직접 계산하시오. (빈칸 2개)\n- `np.median`의 결과 `c_median`과 같은지 비교해 봅니다. (작성되어 있음)",
        **_mk(P1),
        "wrong": _wrong(P1, "med_hand = (s1[n1 // 2 - 1] + s1[n1 // 2]) / 2", "med_hand = s1[n1 // 2]"),
        "check": 'check("평균", round(float(c_mean), 4), 22.5)\ncheck("직접 구한 중앙값", round(float(med_hand), 4), 14.5)\ncheck("np.median과 같은가", bool(med_hand == c_median), True)\ncheck("평균 − 중앙값", round(float(c_mean - c_median), 4), 8.0)\n',
        "explain": "정렬하면 9, 11, 12, 13, **14, 15**, 16, 18, 22, 95라서 중앙값은 (14 + 15) / 2 = 14.5분이고, 평균은 95분 한 명에 끌려 22.5분입니다. 10명 중 9명이 22분 이하인데 '평균 22.5분'이라고 하면 보통 학생의 모습과 어긋납니다. `s1[n1 // 2]` 하나만 쓰는 실수는 홀수 개일 때의 규칙을 짝수 개에 그대로 적용한 것이라 15가 나옵니다.",
        "hints": [
            "평균은 배열의 `mean` 메서드입니다. 10개를 정렬하면 가운데 두 자리는 인덱스 4와 5, 곧 `n1 // 2 - 1`과 `n1 // 2`이고, 둘의 평균은 2로 나눕니다.",
            "빈칸은 차례로 `mean`, `n1 // 2`, `2`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 퍼짐: 분산과 표준편차, 그리고 n − 1
**편차**는 각 값이 평균에서 얼마나 떨어졌는지($x_i - \\bar x$)입니다. 편차를 그냥 더하면 항상 0이 되므로 제곱해서 더합니다. 이것이 **편차 제곱합** $SS = \\sum (x_i - \\bar x)^2$입니다.

- **모분산**(자료 자체가 관심 대상 전체일 때): $SS / n$ → `x.var()` (numpy 기본값 `ddof=0`)
- **표본분산**(자료가 더 큰 집단에서 뽑은 일부이고, 그 집단의 분산을 짐작하고 싶을 때): $SS / (n-1)$ → `x.var(ddof=1)`
- **표준편차**는 분산의 제곱근입니다. 분산의 단위는 '분²'처럼 제곱이라 원래 단위로 되돌린 것입니다.

`ddof`는 "delta degrees of freedom", 나누는 수 $n$에서 **얼마를 뺄지**입니다. 작은 예: 1, 3이면 평균 2, $SS = 1 + 1 = 2$, 모분산 1, 표본분산 2입니다.

> 주의: pandas의 `Series.var()`, `std()`는 기본값이 `ddof=1`이고 numpy는 `ddof=0`입니다. 같은 자료에서 두 라이브러리가 다른 답을 내면 먼저 이것을 의심하세요.""",
        "title": "다섯 개 값의 분산을 손으로",
        "level": "하",
        "prompt": "- `x2 = [4, 8, 6, 5, 7]`의 편차 제곱합 `ss`를 구하시오. (빈칸 1개)\n- `n2`로 나눈 모분산 `var_pop`, `n2 - 1`로 나눈 표본분산 `var_samp`, 표본 표준편차 `sd_samp`를 구하시오. (빈칸 2개)\n- `var_samp`가 numpy의 `x2.var(ddof=?)`와 같은지 `same_as_numpy`에 저장하시오. (빈칸 1개)",
        **_mk(P2),
        "wrong": _wrong(P2, "ss / (n2 - 1)", "ss / n2"),
        "check": 'check("편차 제곱합", round(float(ss), 4), 10.0)\ncheck("모분산", round(float(var_pop), 4), 2.0)\ncheck("표본분산", round(float(var_samp), 4), 2.5)\ncheck("표본 표준편차", round(float(sd_samp), 4), 1.5811)\ncheck("numpy와 같은가", same_as_numpy, True)\n',
        "explain": "평균 6에서 편차는 −2, 2, 0, −1, 1이고 제곱합은 10입니다. 5로 나누면 2, 4로 나누면 2.5입니다. 표본분산을 `ss / n2`로 쓰면 모분산과 같은 2가 되어 `ddof=1`과 맞지 않습니다. 두 식 모두 '분산'이라 불려서 헷갈리기 쉬운데, 자료가 **전체**인지 **표본**인지가 고르는 기준입니다. 왜 표본이면 하나를 빼는지는 다음 문제에서 실험으로 봅니다.",
        "hints": [
            "편차를 제곱하는 연산자, 표본분산의 분모, 제곱근 함수, 그리고 n − 1로 나누게 하는 `ddof` 값입니다.",
            "빈칸은 차례로 `** 2`, `n2 - 1`, `sqrt`, `1`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 왜 n − 1일까: 표본분산을 2만 번 구해 보기
표본으로 분산을 잴 때 우리는 진짜 평균 $\\mu$를 모르므로 표본 평균 $\\bar x$에서 편차를 잽니다. 그런데 $\\bar x$는 바로 그 표본의 한가운데로 정해진 값이라, 표본의 값들은 $\\mu$보다 $\\bar x$에 **항상 조금 더 가깝습니다.** 그래서 편차 제곱합이 체계적으로 작게 나옵니다.

얼마나 작을까요? 평균을 내면 $SS$의 기댓값은 $(n-1)\\sigma^2$입니다. 한 자리는 평균을 정하는 데 쓰여서 자유롭게 움직이는 편차가 $n-1$개뿐이라고 기억하면 됩니다. 그래서 $SS/n$의 평균은 $\\frac{n-1}{n}\\sigma^2$로 모자라고, $SS/(n-1)$의 평균은 정확히 $\\sigma^2$입니다(이것을 **불편 추정량**이라 부릅니다).

실험으로 확인합니다. 행 하나가 표본 하나인 2차원 배열에서 표본마다(행마다) 분산을 구하려면 `axis=1`입니다.

```python
a = np.array([[1, 3], [2, 6]])
a.var(axis=1)    # [1. 4.]  행마다
a.var(axis=0)    # [0.25 2.25]  열마다
```""",
        "title": "n − 1의 이유를 실험으로",
        "level": "중",
        "prompt": "- `samples3`는 모분산이 $2^2 = 4$인 정규분포에서 뽑은 크기 5인 표본 2만 개입니다(행 하나가 표본 하나).\n- 표본마다 `ddof=0` 분산을 구해 그 평균을 `v0`에, `ddof=1` 분산을 구해 그 평균을 `v1`에 저장하시오. (빈칸 2개)\n- `ratio3 = v0 / v1`이 $\\frac{n-1}{n}$과 같은지 봅니다. (작성되어 있음)",
        **_mk(P3),
        "wrong": _wrong(P3, "axis=1", "axis=0"),
        "check": 'check("ddof=0 평균이 3.2 근처 (4보다 작음)", bool(abs(float(v0) - 3.2) < 0.1), True)\ncheck("ddof=1 평균이 4 근처", bool(abs(float(v1) - 4.0) < 0.1), True)\ncheck("v0 / v1 = (n−1)/n", round(float(ratio3), 4), 0.8)\n',
        "explain": "`ddof=0`의 평균은 약 3.2로 진짜 분산 4의 4/5밖에 안 되고, `ddof=1`은 4 근처에 옵니다. 표본 크기 5에서는 20%나 모자라지만 n이 1000이면 0.1%뿐이라, n − 1 보정은 작은 표본에서 특히 중요합니다. `axis=0`으로 쓰면 '표본 2만 개를 한 열씩 세로로 모은' 엉뚱한 2만 개짜리 묶음의 분산을 재게 되어 v0도 4에 가까워지고, 차이가 사라져 보입니다.",
        "hints": [
            "행 하나가 표본 하나이니 행마다 계산하는 축 번호를 쓰고, 표본분산이 되도록 `ddof`를 정하세요.",
            "빈칸은 차례로 `1`, `1`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 사분위수, IQR, 그리고 1.5·IQR 규칙
- **1사분위수**($Q_1$): 자료의 25%가 그 아래에 있는 값, **3사분위수**($Q_3$): 75%가 그 아래에 있는 값
- **사분위범위** $IQR = Q_3 - Q_1$: 가운데 50%가 차지하는 폭. 양 끝의 극단값과 무관해서 튀는 값이 있어도 안정적입니다.
- **1.5·IQR 규칙**(상자그림의 수염 기준): $Q_1 - 1.5\\cdot IQR$보다 작거나 $Q_3 + 1.5\\cdot IQR$보다 크면 '튀는 값(이상치 후보)'으로 표시합니다. 1.5는 정리가 아니라 관례입니다(Tukey가 제안). 표시한 값을 지울지는 자료를 보고 사람이 정합니다.

`np.percentile(x, q)`의 `q`는 **백분율(0~100)** 이고, `np.quantile(x, q)`의 `q`는 **비율(0~1)** 입니다. 그리고 사분위수를 정하는 방법은 하나가 아닙니다. numpy 기본값(`method="linear"`)은 정렬된 값 사이를 직선으로 보간하므로 자료에 없는 값이 나올 수 있고, 엑셀이나 교과서의 방법과 조금 다를 수 있습니다.

```python
np.percentile([1, 2, 3, 4], [25, 75])   # [1.75 3.25]
np.quantile([1, 2, 3, 4], [0.25, 0.75]) # 같은 값
```""",
        "title": "튀는 배달 시간 찾기",
        "level": "중",
        "prompt": "- `deliv`는 배달 15건에 걸린 시간(분)입니다.\n- `np.percentile`로 1·3사분위수 `q1_4`, `q3_4`를 구하시오. (빈칸 2개)\n- `iqr4`와 1.5·IQR 규칙의 아래 경계 `low4`, 위 경계 `high4`를 구하시오. (빈칸 1개)\n- 두 경계 밖에 있는 값을 정렬해 `outliers4`에 저장하시오. (빈칸 1개)",
        **_mk(P4),
        "wrong": _wrong(P4, "[25, 75]", "[0.25, 0.75]"),
        "check": 'check("Q1, Q3", (round(float(q1_4), 4), round(float(q3_4), 4)), (27.5, 32.5))\ncheck("IQR", round(float(iqr4), 4), 5.0)\ncheck("경계", (round(float(low4), 4), round(float(high4), 4)), (20.0, 40.0))\ncheck("튀는 값", [int(v) for v in outliers4], [12, 58])\n',
        "explain": "가운데 50%가 27.5분~32.5분에 모여 IQR은 5분이고, 경계는 27.5 − 7.5 = 20분과 32.5 + 7.5 = 40분입니다. 12분(유난히 빠름)과 58분(유난히 느림)이 표시됩니다. `np.percentile`에 `[0.25, 0.75]`를 주면 0.25%와 0.75% 지점, 곧 최솟값 바로 위를 계산해 Q1 ≈ 12.5가 됩니다. `np.quantile`의 비율 표기와 섞어 쓰다 자주 생기는 실수입니다. 두 경계 중 **어느 쪽이든** 벗어나면 표시해야 하므로 조건은 `|`(또는)입니다.",
        "hints": [
            "`np.percentile`은 0~100의 백분율을 받습니다. 규칙의 배수는 1.5이고, '아래로 벗어나거나 위로 벗어나거나'는 `|`입니다.",
            "빈칸은 차례로 `25`, `75`, `1.5`, `|`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 z점수: 단위가 다른 값을 한 자로 재기
**z점수**는 값이 평균에서 표준편차 몇 개만큼 떨어져 있는지입니다.

$$z = \\frac{x - \\bar x}{s}$$

예: 평균 70, 표준편차 5인 시험의 80점은 z = 2, 평균 60, 표준편차 20인 시험의 80점은 z = 1입니다. 같은 80점이어도 앞 시험에서 훨씬 돋보입니다.

z점수로 바꾼 자료는 평균이 0, 표준편차가 1입니다(같은 `ddof`로 계산했을 때). 원래 단위(점, 분, cm)가 사라지므로 단위가 다른 값끼리 비교할 수 있습니다. 반 전체 자료를 그대로 표준화할 때는 보통 numpy 기본값 `std()`(ddof=0)를 씁니다. 분모가 **분산이 아니라 표준편차**라는 점에 주의하세요. 분산은 단위가 제곱이라 나누면 단위가 지워지지 않습니다.""",
        "title": "민지는 어느 과목을 더 잘 봤을까",
        "level": "중",
        "prompt": "- `stat_sc`, `eng_sc`는 같은 반 10명의 통계·영어 점수이고, 민지는 다섯 번째 학생(인덱스 4)입니다.\n- 통계 점수를 z점수로 바꿔 `z_stat`에 저장하시오(분모는 `std()`, ddof=0). (빈칸 2개)\n- 민지의 두 z점수 `mj_stat`, `mj_eng`를 꺼내고, 상대적으로 더 잘 본 과목을 `better`에 `\"stat\"` 또는 `\"eng\"`로 저장하시오. (빈칸 2개)",
        **_mk(P5),
        "wrong": _wrong(P5, "stat_sc.std()", "stat_sc.var()"),
        "check": 'check("z_stat의 평균과 표준편차", (round(float(z_stat.mean()), 6), round(float(z_stat.std()), 6)), (0.0, 1.0))\ncheck("민지 통계 z", round(mj_stat, 3), 1.691)\ncheck("민지 영어 z", round(mj_eng, 3), 0.787)\ncheck("더 잘 본 과목", better, "stat")\n',
        "explain": "점수만 보면 영어 90점이 통계 81점보다 높지만, 통계는 반 평균 69.5점에 표준편차 6.8점이라 81점이 z ≈ 1.69이고, 영어는 평균 86점이라 90점이 z ≈ 0.79입니다. 민지는 반 안에서 통계를 훨씬 돋보이게 봤습니다. 분모에 `var()`를 쓰면 표준화한 값의 표준편차가 1이 되지 않고, 분산이 큰 과목일수록 z가 지나치게 작아집니다.",
        "hints": [
            "z점수는 (값 − 평균) / 표준편차입니다. 다섯 번째 학생의 인덱스는 4이고, z가 더 큰 과목이 상대적으로 잘 본 과목입니다.",
            "빈칸은 차례로 `mean`, `std`, `4`, `>`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 종합: 한 줄 요약표 함수
실제로 자료를 받으면 매번 같은 숫자 다섯 개를 봅니다. **평균·중앙값**(가운데 두 자), **표준편차·IQR**(퍼짐 두 자), **튀는 값의 개수**. 평균과 중앙값이 크게 다르면 한쪽으로 늘어진 자료이고, 그때는 표준편차보다 IQR이 '보통의 퍼짐'을 더 잘 말해 줍니다.

대기 시간처럼 0보다 작을 수 없고 가끔 아주 긴 값이 나오는 자료는 오른쪽으로 꼬리가 길어서 평균 > 중앙값이 됩니다. 이런 모양을 **오른쪽으로 치우쳤다**(양의 왜도)고 합니다. 5강에서 이 치우침을 숫자로 잽니다.

함수는 dict를 돌려주면 결과에 이름이 붙어 읽기 쉽습니다.
```python
def f(x):
    return {"n": len(x), "max": float(x.max())}
```""",
        "title": "대기 시간 요약 함수",
        "level": "상",
        "prompt": "- seed 606으로 평균 4분인 지수분포에서 대기 시간 200개를 뽑아 소수 첫째 자리로 반올림한 `waits6`를 만드시오: `np.round(rng6.exponential(scale=4.0, size=200), 1)`.\n- 배열 `x`를 받아 다음 키를 가진 dict를 돌려주는 함수 `summarize(x)`를 작성하시오.\n  - `\"mean\"`, `\"median\"`, `\"sd\"`(표본 표준편차, ddof=1), `\"iqr\"`(`np.percentile` 기본 방법), `\"n_out\"`(1.5·IQR 규칙으로 표시되는 값의 개수, int). 숫자는 `float`로.\n- `s6 = summarize(waits6)`를 구하시오.",
        "stub": "import numpy as np\n\n# 직접 작성\n",
        "solution": P6_SOL,
        "wrong": P6_SOL.replace("ddof=1", "ddof=0"),
        "check": 'check("평균", round(s6["mean"], 3), 4.205)\ncheck("중앙값", round(s6["median"], 3), 3.2)\ncheck("표본 표준편차", round(s6["sd"], 3), 4.283)\ncheck("IQR", round(s6["iqr"], 3), 4.95)\ncheck("튀는 값 개수", s6["n_out"], 7)\ncheck("작은 예 [1, 2, 3, 4, 100]", (summarize(np.array([1.0, 2.0, 3.0, 4.0, 100.0]))["n_out"], round(summarize(np.array([1.0, 2.0, 3.0, 4.0, 100.0]))["sd"], 4)), (1, 43.6177))\n',
        "explain": "평균(약 4.21분)이 중앙값(3.2분)보다 확실히 커서 오른쪽 꼬리가 긴 자료라는 것이 숫자로 보입니다. 지수분포는 표준편차가 평균과 같은 분포라 표본 표준편차도 4 근처입니다. 위쪽 경계 밖의 긴 대기가 여러 개 표시되는데, 꼬리가 긴 분포에서는 이런 값이 '오류'가 아니라 분포의 일부라는 점도 기억하세요. `ddof=0`으로 쓰면 n = 200이라 차이가 0.25% 정도로 작지만, 요약표가 표본 표준편차를 약속했다면 그 약속을 지켜야 다른 도구(pandas 등)와 숫자가 맞습니다.",
        "hints": [
            "`np.percentile(x, [25, 75])`로 Q1, Q3를 얻고, 조건 `(x < 아래 경계) | (x > 위 경계)`의 `sum()`이 개수입니다. 표준편차는 `x.std(ddof=1)`.",
            "`q1, q3 = np.percentile(x, [25, 75])`, `iqr = q3 - q1`, `out = (x < q1 - 1.5 * iqr) | (x > q3 + 1.5 * iqr)`, 그리고 `{\"mean\": float(x.mean()), \"median\": float(np.median(x)), \"sd\": float(x.std(ddof=1)), \"iqr\": float(iqr), \"n_out\": int(out.sum())}`를 돌려주세요.",
        ],
    },
]
