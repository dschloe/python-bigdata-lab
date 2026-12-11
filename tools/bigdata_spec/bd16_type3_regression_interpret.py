"""작업형3: 회귀 계수 해석 — 가상 학습시간·점수 자료 (창작 문제)"""
import numpy as np
import pandas as pd

SLUG = "t3_05_regression_interpret"
TITLE = "작업형3 · 5세트. 회귀분석 결과 해석"
INTRO = """\
**유형:** 작업형3 (통계 분석) · **도구:** scipy, numpy, scikit-learn
**진행 방식:** 단순회귀 `scipy.stats.linregress` → 예측값·잔차 → 다중회귀(`LinearRegression`) → 행렬로 직접 계산(`numpy.linalg.lstsq`) 순서입니다. statsmodels 없이도 계수·결정계수를 구할 수 있습니다. 각 문제는 **독립적으로 실행**됩니다.
1. `____` 빈칸을 채워 완성합니다. (상 난이도는 직접 작성)
2. 채점 셀을 실행하세요. ✅면 통과, ❌면 💡힌트가 나옵니다.

> 모든 데이터는 직접 만든 **가상 자료**이며 실제 시험 문제가 아닙니다. **예상 시간:** 35분"""


def generate(outdir):
    rng = np.random.default_rng(1600)
    n = 120
    study = np.round(rng.uniform(0.5, 8.0, n), 1)
    sleep = np.round(rng.normal(6.8, 1.0, n).clip(4, 9), 1)
    prior = np.round(rng.normal(60, 10, n).clip(30, 90), 0)
    score = 20 + 4.5 * study + 1.2 * sleep + 0.35 * prior + rng.normal(0, 6, n)
    df = pd.DataFrame({"학습시간": study, "수면시간": sleep, "사전점수": prior, "시험점수": np.round(score.clip(0, 100), 1)})
    df.to_csv(outdir / "study_scores.csv", index=False, encoding="utf-8")


DATA_DESC = ("제공된 데이터(study_scores.csv)는 가상의 학생 120명의 하루 학습시간(시간), 수면시간(시간), 사전점수와 "
             "시험점수에 관한 자료이다.")

PROBLEMS = [
    {
        "concept": """\
---
## 🔹 단순회귀 `scipy.stats.linregress`
`stats.linregress(x, y)`는 직선 `y = 기울기 × x + 절편`을 맞추고 결과 객체를 돌려줍니다.

| 속성 | 의미 |
|---|---|
| `slope` | 기울기 (x가 1 늘 때 y 변화) |
| `intercept` | 절편 |
| `rvalue` | 상관계수 r → **결정계수 R² = r²** |
| `pvalue` | 기울기=0 검정의 p-value |

```python
from scipy import stats
res = stats.linregress(x, y)
res.slope, res.intercept, res.rvalue ** 2
```""",
        "title": "학습시간 → 시험점수 단순회귀",
        "level": "하",
        "prompt": DATA_DESC + "\n- 학습시간(`x`)으로 시험점수(`y`)를 설명하는 단순회귀를 합니다. (빈칸 1개)\n- ① 회귀직선의 기울기를 구하시오.  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림\n- ② 회귀직선의 절편을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림\n- ③ 결정계수 R²을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림",
        "stub": 'import pandas as pd\nfrom scipy import stats\n\ndf = pd.read_csv("data/study_scores.csv")\nres = stats.____(df["학습시간"], df["시험점수"])\nans1_slope = round(res.slope, 3)\nans1_intercept = round(res.____, 3)\nans1_r2 = round(res.rvalue ** ____, 3)\n',
        "solution": 'import pandas as pd\nfrom scipy import stats\n\ndf = pd.read_csv("data/study_scores.csv")\nres = stats.linregress(df["학습시간"], df["시험점수"])\nans1_slope = round(res.slope, 3)\nans1_intercept = round(res.intercept, 3)\nans1_r2 = round(res.rvalue ** 2, 3)\n',
        "check": 'check("① 기울기", ans1_slope, {a})\ncheck("② 절편", ans1_intercept, {b})\ncheck("③ R²", ans1_r2, {c})\n',
        "explain": "기울기는 '학습시간이 1시간 늘 때 시험점수가 평균 몇 점 오르는가'입니다. R²는 상관계수 `rvalue`의 제곱이며, 점수 변동 중 학습시간이 설명하는 비율입니다.",
        "hints": [
            "첫 빈칸은 직선을 맞추는 scipy 함수(이름에 회귀가 들어갑니다), 둘째는 결과의 절편 속성, 셋째는 R²를 만들기 위한 지수입니다.",
            "빈칸은 순서대로 `linregress`, `intercept`, `2`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 예측값과 잔차
- 예측값 = `slope * x + intercept`
- 잔차 = 실제값 − 예측값
- 잔차제곱합(SSE) = 잔차를 제곱해 모두 더한 값 (최소제곱법은 이 값을 가장 작게 만드는 직선)

```python
pred = res.slope * x + res.intercept
resid = y - pred
sse = (resid ** 2).sum()
```""",
        "title": "예측값과 잔차제곱합",
        "level": "중",
        "prompt": DATA_DESC + "\n- 학습시간(`x`)으로 시험점수(`y`)를 설명하는 단순회귀 `res`를 만들었습니다.\n- ① 학습시간이 6시간인 학생의 예측 시험점수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림\n- ② 자료의 모든 학생에 대한 예측값 `pred`를 만든 뒤, 첫 번째 학생(첫 행)의 잔차를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림\n- ③ 잔차제곱합을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림",
        "stub": 'import pandas as pd\nfrom scipy import stats\n\ndf = pd.read_csv("data/study_scores.csv")\nx, y = df["학습시간"], df["시험점수"]\nres = stats.linregress(x, y)\nans2_pred6 = round(res.slope * 6 + res.____, 2)\npred = res.slope * x + res.intercept\nresid = y - ____\nans2_resid0 = round(float(resid.iloc[0]), 2)\nans2_sse = round(float((resid ** ____).sum()), 2)\n',
        "solution": 'import pandas as pd\nfrom scipy import stats\n\ndf = pd.read_csv("data/study_scores.csv")\nx, y = df["학습시간"], df["시험점수"]\nres = stats.linregress(x, y)\nans2_pred6 = round(res.slope * 6 + res.intercept, 2)\npred = res.slope * x + res.intercept\nresid = y - pred\nans2_resid0 = round(float(resid.iloc[0]), 2)\nans2_sse = round(float((resid ** 2).sum()), 2)\n',
        "check": 'check("① 6시간 예측 점수", ans2_pred6, {a})\ncheck("② 첫 학생 잔차", ans2_resid0, {b})\ncheck("③ 잔차제곱합", ans2_sse, {c})\n',
        "explain": "잔차는 실제값 − 예측값입니다. 첫 학생의 잔차가 양수이면 직선보다 점수가 높게 나온 학생입니다. 잔차제곱합은 회귀직선이 자료에 얼마나 안 맞는지를 나타내는 총량입니다.",
        "hints": [
            "첫 빈칸은 직선식의 마지막 항(절편)입니다. 잔차는 실제값에서 무엇을 빼는 걸까요? 제곱은 `** 몇`일까요?",
            "빈칸은 순서대로 `intercept`, `pred`, `2`입니다.(첫 빈칸은 ①, 이어서 ②, ③)",
        ],
    },
    {
        "concept": """\
---
## 🔹 다중회귀와 계수 해석
설명변수가 여러 개이면 `LinearRegression`을 씁니다. 학습은 `.fit(X, y)`, 계수는 `.coef_`(변수 순서대로), 절편은 `.intercept_`, 결정계수는 `.score(X, y)`입니다.

**계수 해석:** 다른 변수는 그대로 둘 때, 그 변수가 1 늘면 y가 계수만큼 변합니다.

```python
model = LinearRegression().fit(X, y)
model.coef_[0]      # 첫 번째 변수의 계수
model.score(X, y)   # R²
```""",
        "title": "다중회귀 계수와 R²",
        "level": "중",
        "prompt": DATA_DESC + "\n- 설명변수 `학습시간`, `수면시간`, `사전점수`(이 순서)로 `시험점수`를 설명하는 다중회귀를 합니다. (빈칸 1개)\n- ① 학습시간의 회귀계수를 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림\n- ② 수면시간의 회귀계수를 구하시오.  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림\n- ③ 결정계수 R²을 구하시오. (빈칸 1개)  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림",
        "stub": 'import pandas as pd\nfrom sklearn.linear_model import LinearRegression\n\ndf = pd.read_csv("data/study_scores.csv")\nX = df[["학습시간", "수면시간", "사전점수"]]\ny = df["시험점수"]\nmodel = LinearRegression().____(X, y)\nans3_study = round(float(model.____[0]), 3)\nans3_sleep = round(float(model.coef_[1]), 3)\nans3_r2 = round(model.____(X, y), 3)\n',
        "solution": 'import pandas as pd\nfrom sklearn.linear_model import LinearRegression\n\ndf = pd.read_csv("data/study_scores.csv")\nX = df[["학습시간", "수면시간", "사전점수"]]\ny = df["시험점수"]\nmodel = LinearRegression().fit(X, y)\nans3_study = round(float(model.coef_[0]), 3)\nans3_sleep = round(float(model.coef_[1]), 3)\nans3_r2 = round(model.score(X, y), 3)\n',
        "check": 'check("① 학습시간 계수", ans3_study, {a})\ncheck("② 수면시간 계수", ans3_sleep, {b})\ncheck("③ R²", ans3_r2, {c})\n',
        "explain": "학습시간 계수는 '수면시간과 사전점수가 같다고 할 때 학습시간이 1시간 늘면 시험점수가 평균 몇 점 오르는가'로 해석합니다. 단순회귀보다 R²가 커진 것은 설명변수가 늘었기 때문입니다.",
        "hints": [
            "학습은 `fit`, 계수 배열은 이름 끝에 밑줄이 붙은 속성, R²를 구하는 메서드는 `score`입니다. 계수는 설명변수를 적은 순서대로 들어 있습니다.",
            "빈칸은 순서대로 `fit`, `coef_`, `score`입니다.",
        ],
    },
    {
        "concept": """\
---
## 🔹 행렬로 직접 계산 `np.linalg.lstsq`와 수정 R²
절편 열(모두 1)을 붙인 설계행렬 `X`에 대해 `np.linalg.lstsq(X, y, rcond=None)[0]`이 최소제곱 계수입니다(절편이 맨 앞).

```python
X = np.column_stack([np.ones(n), x1, x2])
beta = np.linalg.lstsq(X, y, rcond=None)[0]   # [절편, b1, b2]
pred = X @ beta
```
**수정 결정계수** = 1 − (1 − R²) × (n − 1) / (n − p − 1)  (p = 설명변수 개수)""",
        "title": "lstsq로 직접 회귀하고 수정 R² 구하기",
        "level": "상",
        "prompt": DATA_DESC + "\n- 설명변수 `학습시간`, `수면시간`, `사전점수`로 `시험점수`를 설명하는 다중회귀를 `numpy`의 `lstsq`로 직접 계산합니다. (sklearn 사용 금지)\n- ① 수면시간의 회귀계수를 구하시오.  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림\n- ② 수정 결정계수를 구하시오.  \n  ☞ **【제출 형식】** 소수 셋째 자리까지 반올림\n- ③ 학습시간 5시간, 수면시간 7시간, 사전점수 60점인 학생의 예측 시험점수를 구하시오.  \n  ☞ **【제출 형식】** 소수 둘째 자리까지 반올림",
        "stub": 'import numpy as np\nimport pandas as pd\n\ndf = pd.read_csv("data/study_scores.csv")\n# 사용자 코딩\nans4_sleep = None      # ① 여기에 작성\nans4_adj_r2 = None     # ② 여기에 작성\nans4_pred = None       # ③ 여기에 작성\n',
        "solution": 'import numpy as np\nimport pandas as pd\n\ndf = pd.read_csv("data/study_scores.csv")\nn = len(df)\nX = np.column_stack([np.ones(n), df["학습시간"], df["수면시간"], df["사전점수"]])\ny = df["시험점수"].to_numpy()\nbeta = np.linalg.lstsq(X, y, rcond=None)[0]\nans4_sleep = round(float(beta[2]), 3)\npred = X @ beta\nr2 = 1 - ((y - pred) ** 2).sum() / ((y - y.mean()) ** 2).sum()\np = 3\nans4_adj_r2 = round(float(1 - (1 - r2) * (n - 1) / (n - p - 1)), 3)\nans4_pred = round(float(beta @ np.array([1, 5, 7, 60])), 2)\n',
        "check": 'check("① 수면시간 계수", ans4_sleep, {a})\ncheck("② 수정 R²", ans4_adj_r2, {b})\ncheck("③ 예측 점수", ans4_pred, {c})\n',
        "explain": "절편 열을 맨 앞에 붙였으므로 `beta[0]`은 절편, `beta[2]`가 수면시간 계수입니다. R² = 1 − SSE/SST이고, 수정 R²는 변수 개수만큼 벌점을 줍니다. 새 학생은 `[1, 5, 7, 60]`(절편용 1 포함)과 `beta`의 내적으로 예측합니다.",
        "hints": [
            "설계행렬 `X = np.column_stack([np.ones(n), 학습시간, 수면시간, 사전점수])`, 계수는 `np.linalg.lstsq(X, y, rcond=None)[0]`입니다. R² = 1 − 잔차제곱합 / 총제곱합(y와 평균의 차이 제곱합)입니다.",
            "수정 R² = `1 - (1 - r2) * (n - 1) / (n - 3 - 1)`. 예측은 `beta @ np.array([1, 5, 7, 60])`입니다.",
        ],
    },
]

# <EXP> (tools 스크립트가 정답 코드를 실행해 자동으로 채우는 기대값)
_EXP = [
    {'a': 4.147, 'b': 50.68, 'c': 0.607},
    {'a': 75.56, 'b': -5.02, 'c': 5947.54},
    {'a': 4.386, 'b': 1.283, 'c': 0.738},
    {'a': 1.283, 'b': 0.732, 'c': 71.85},
]
# </EXP>
for _p, _e in zip(PROBLEMS, _EXP):
    _p["check"] = _p["check"].format(**{k: repr(v) for k, v in _e.items()})
