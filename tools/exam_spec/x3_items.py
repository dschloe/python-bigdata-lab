"""시험 모드용 작업형3 문항 (창작). 소문항 값은 `solution` 코드의 ans1, ans2, ... 변수를 실행해 얻는다(기대값을 손으로 쓰지 않는다).

subqs: (라벨, 종류, 소수자리, 제출형식 문구). 종류: float / int / bool
"""
import numpy as np
import pandas as pd

ITEMS = []


def _item(**kw):
    ITEMS.append(kw)


FMT3 = "반올림하여 소수 셋째 자리까지"
FMT4 = "반올림하여 소수 넷째 자리까지"
FMT2 = "반올림하여 소수 둘째 자리까지"

# ------------------------------------------------------------ 1. 두 라인 분산비 F, 합동분산 t검정
def _gen1(outdir):
    rng = np.random.default_rng(3301)
    a = rng.normal(500, 6.5, 28)
    b = rng.normal(503.5, 9.0, 32)
    pd.DataFrame({"라인": ["A"] * 28 + ["B"] * 32, "충전량": np.round(np.r_[a, b], 1)}).to_csv(
        outdir / "fill_lines.csv", index=False, encoding="utf-8")


_item(
    id="X3-fill", type=3, title="두 생산 라인의 충전량 비교", gen=_gen1, files=["fill_lines.csv"],
    statement=(
        "제공된 데이터(`fill_lines.csv`)는 가상의 음료 공장 두 생산 라인(A, B)에서 측정한 충전량(mL)에 관한 자료이다. "
        "두 라인의 평균 충전량이 같은지 검정하려 한다. 유의수준은 0.05이다.\n\n"
        "1) 두 라인의 분산이 같은지 알아보기 위해 **A 라인의 표본분산 ÷ B 라인의 표본분산**(F 통계량)을 구하시오. (표본분산은 n-1로 나눈다.)\n"
        "2) 두 라인의 분산이 같다고 가정하고 **합동분산(pooled variance)**을 구하시오.\n"
        "3) 합동분산을 사용한 **독립표본 t-검정**의 p-value를 구하시오(양측검정)."
    ),
    subqs=[("1) 분산비 F 통계량", "float", 3, FMT3), ("2) 합동분산", "float", 3, FMT3), ("3) 독립표본 t-검정 p-value", "float", 3, FMT3)],
    starter='import pandas as pd\nfrom scipy import stats\n\ndf = pd.read_csv("data/fill_lines.csv")\n\n# 사용자 코딩\n',
    solution='''import pandas as pd
from scipy import stats

df = pd.read_csv("data/fill_lines.csv")
a = df.loc[df["라인"] == "A", "충전량"]
b = df.loc[df["라인"] == "B", "충전량"]
ans1 = round(a.var(ddof=1) / b.var(ddof=1), 3)
ans2 = round(((len(a) - 1) * a.var(ddof=1) + (len(b) - 1) * b.var(ddof=1)) / (len(a) + len(b) - 2), 3)
ans3 = round(stats.ttest_ind(a, b, equal_var=True).pvalue, 3)
''',
    explain="`var()`의 기본 자유도는 n-1입니다. 합동분산은 ((n1-1)s1² + (n2-1)s2²)/(n1+n2-2). `ttest_ind(..., equal_var=True)`가 합동분산 t검정입니다.",
)

# ------------------------------------------------------------ 2. 카이제곱 독립성
def _gen2(outdir):
    rng = np.random.default_rng(3302)
    n = 420
    age = rng.choice(["20대", "30대", "40대"], n, p=[0.36, 0.34, 0.30])
    pm = {"20대": [0.50, 0.30, 0.20], "30대": [0.34, 0.36, 0.30], "40대": [0.22, 0.34, 0.44]}
    ch = [rng.choice(["모바일", "PC", "매장"], p=pm[a]) for a in age]
    pd.DataFrame({"연령대": age, "구매채널": ch}).to_csv(outdir / "channel_survey.csv", index=False, encoding="utf-8")


_item(
    id="X3-chi", type=3, title="연령대와 구매 채널의 독립성", gen=_gen2, files=["channel_survey.csv"],
    statement=(
        "제공된 데이터(`channel_survey.csv`)는 가상의 소비자 420명의 연령대와 주로 이용하는 구매 채널에 관한 자료이다. "
        "연령대와 구매 채널이 서로 독립인지 카이제곱 검정으로 알아보려 한다. 유의수준은 0.05이다.\n\n"
        "1) 연령대 × 구매 채널 교차표에서 **기대빈도의 최솟값**을 구하시오.\n"
        "2) 카이제곱 검정통계량을 구하시오.\n"
        "3) 검정의 p-value를 구하시오.\n"
        "4) 귀무가설(두 변수는 독립이다)을 기각하면 `True`, 기각하지 못하면 `False`를 제출하시오."
    ),
    subqs=[("1) 기대빈도 최솟값", "float", 2, FMT2), ("2) 카이제곱 통계량", "float", 3, FMT3), ("3) p-value", "float", 4, FMT4), ("4) 귀무가설 기각 여부", "bool", 0, "True 또는 False")],
    starter='import pandas as pd\nfrom scipy import stats\n\ndf = pd.read_csv("data/channel_survey.csv")\n\n# 사용자 코딩\n',
    solution='''import pandas as pd
from scipy import stats

df = pd.read_csv("data/channel_survey.csv")
tab = pd.crosstab(df["연령대"], df["구매채널"])
chi2, p, dof, exp = stats.chi2_contingency(tab)
ans1 = round(exp.min(), 2)
ans2 = round(chi2, 3)
ans3 = round(p, 4)
ans4 = bool(p < 0.05)
''',
    explain="`pd.crosstab`으로 교차표를 만들고 `chi2_contingency`는 (통계량, p, 자유도, 기대빈도)를 돌려줍니다. 2×2가 아닌 표라 연속성 보정은 적용되지 않습니다.",
)

# ------------------------------------------------------------ 3. 일원분산분석
def _gen3(outdir):
    rng = np.random.default_rng(3303)
    g = {"A비료": rng.normal(52, 6, 14), "B비료": rng.normal(57, 6, 15), "C비료": rng.normal(55, 6, 13)}
    rows = [(k, round(float(v), 1)) for k, vs in g.items() for v in vs]
    pd.DataFrame(rows, columns=["비료", "수확량"]).to_csv(outdir / "fertilizer.csv", index=False, encoding="utf-8")


_item(
    id="X3-anova", type=3, title="비료 종류별 수확량 분산분석", gen=_gen3, files=["fertilizer.csv"],
    statement=(
        "제공된 데이터(`fertilizer.csv`)는 가상의 농장에서 세 가지 비료(A비료, B비료, C비료)를 쓴 밭의 수확량에 관한 자료이다. "
        "비료에 따라 평균 수확량이 다른지 일원분산분석으로 검정한다. 유의수준은 0.05이다.\n\n"
        "1) **집단 간 제곱합(SSB)**을 구하시오.\n"
        "2) F 통계량을 구하시오.\n"
        "3) p-value를 구하시오."
    ),
    subqs=[("1) 집단 간 제곱합", "float", 2, FMT2), ("2) F 통계량", "float", 3, FMT3), ("3) p-value", "float", 4, FMT4)],
    starter='import pandas as pd\nfrom scipy import stats\n\ndf = pd.read_csv("data/fertilizer.csv")\n\n# 사용자 코딩\n',
    solution='''import pandas as pd
from scipy import stats

df = pd.read_csv("data/fertilizer.csv")
groups = [g["수확량"].values for _, g in df.groupby("비료")]
grand = df["수확량"].mean()
ans1 = round(sum(len(g) * (g.mean() - grand) ** 2 for g in groups), 2)
res = stats.f_oneway(*groups)
ans2 = round(res.statistic, 3)
ans3 = round(res.pvalue, 4)
''',
    explain="SSB = Σ n_g (집단평균 − 전체평균)². `f_oneway`에 집단별 값을 펼쳐서 넘기면 F와 p를 얻습니다.",
)

# ------------------------------------------------------------ 4. 단순회귀
def _gen4(outdir):
    rng = np.random.default_rng(3304)
    n = 55
    temp = np.round(rng.uniform(18, 36, n), 1)
    sales = np.round(40 + 7.5 * (temp - 18) + rng.normal(0, 22, n), 1)
    pd.DataFrame({"기온": temp, "판매량": sales}).to_csv(outdir / "icecream.csv", index=False, encoding="utf-8")


_item(
    id="X3-reg", type=3, title="기온과 아이스크림 판매량의 회귀", gen=_gen4, files=["icecream.csv"],
    statement=(
        "제공된 데이터(`icecream.csv`)는 가상의 아이스크림 가게의 일별 최고기온(℃)과 판매량(개)에 관한 자료이다. "
        "기온을 독립변수, 판매량을 종속변수로 하는 단순선형회귀모형을 적합한다.\n\n"
        "1) 회귀계수(기울기)를 구하시오.\n"
        "2) 결정계수(R²)를 구하시오.\n"
        "3) 기울기에 대한 t 통계량(기울기 ÷ 기울기의 표준오차)을 구하시오.\n"
        "4) 기온이 30℃인 날의 예측 판매량을 구하시오."
    ),
    subqs=[("1) 기울기", "float", 3, FMT3), ("2) 결정계수 R²", "float", 3, FMT3), ("3) 기울기의 t 통계량", "float", 3, FMT3), ("4) 30℃ 예측 판매량", "float", 2, FMT2)],
    starter='import pandas as pd\nfrom scipy import stats\n\ndf = pd.read_csv("data/icecream.csv")\n\n# 사용자 코딩\n',
    solution='''import pandas as pd
from scipy import stats

df = pd.read_csv("data/icecream.csv")
res = stats.linregress(df["기온"], df["판매량"])
ans1 = round(res.slope, 3)
ans2 = round(res.rvalue ** 2, 3)
ans3 = round(res.slope / res.stderr, 3)
ans4 = round(res.intercept + res.slope * 30, 2)
''',
    explain="단순회귀는 `scipy.stats.linregress` 하나로 기울기·절편·상관계수·p-value를 얻습니다. R²는 상관계수의 제곱이고, t 통계량은 `slope / stderr`입니다. 시험환경에는 statsmodels가 없을 수 있어 scipy/sklearn 방식을 익혀 두세요.",
)

# ------------------------------------------------------------ 5. 대응표본 t, 윌콕슨
def _gen5(outdir):
    rng = np.random.default_rng(3305)
    n = 24
    before = np.round(rng.normal(80, 10, n), 1)
    after = np.round(before - rng.normal(3.2, 4.5, n), 1)
    pd.DataFrame({"참가자": [f"P{i + 1:02d}" for i in range(n)], "프로그램전": before, "프로그램후": after}).to_csv(
        outdir / "diet_program.csv", index=False, encoding="utf-8")


_item(
    id="X3-paired", type=3, title="다이어트 프로그램 전후 체중", gen=_gen5, files=["diet_program.csv"],
    statement=(
        "제공된 데이터(`diet_program.csv`)는 가상의 체중 관리 프로그램에 참가한 24명의 전·후 체중(kg)에 관한 자료이다. "
        "프로그램 후 체중이 줄었는지 알아본다. 유의수준은 0.05이다.\n\n"
        "1) 차이(프로그램전 − 프로그램후)의 평균을 구하시오.\n"
        "2) 대응표본 t-검정의 검정통계량을 구하시오. (프로그램전 − 프로그램후 기준, 양측검정)\n"
        "3) 윌콕슨 부호순위 검정(양측)의 p-value를 구하시오."
    ),
    subqs=[("1) 차이의 평균", "float", 3, FMT3), ("2) 대응 t 통계량", "float", 3, FMT3), ("3) 윌콕슨 p-value", "float", 4, FMT4)],
    starter='import pandas as pd\nfrom scipy import stats\n\ndf = pd.read_csv("data/diet_program.csv")\n\n# 사용자 코딩\n',
    solution='''import pandas as pd
from scipy import stats

df = pd.read_csv("data/diet_program.csv")
ans1 = round((df["프로그램전"] - df["프로그램후"]).mean(), 3)
ans2 = round(stats.ttest_rel(df["프로그램전"], df["프로그램후"]).statistic, 3)
ans3 = round(stats.wilcoxon(df["프로그램전"], df["프로그램후"]).pvalue, 4)
''',
    explain="`ttest_rel(전, 후)`의 통계량 부호는 '전 − 후' 기준입니다. 정규성을 가정하기 어려우면 `wilcoxon`을 씁니다.",
)

# ------------------------------------------------------------ 6. 비율 z검정, 이항검정
def _gen6(outdir):
    rng = np.random.default_rng(3306)
    n = 250
    ok = (rng.random(n) < 0.58).astype(int)
    pd.DataFrame({"응답자": np.arange(1, n + 1), "재구매의사": ok}).to_csv(outdir / "repurchase.csv", index=False, encoding="utf-8")


_item(
    id="X3-prop", type=3, title="재구매 의사 비율 검정", gen=_gen6, files=["repurchase.csv"],
    statement=(
        "제공된 데이터(`repurchase.csv`)는 가상의 설문에서 250명의 재구매 의사(1=있음, 0=없음)에 관한 자료이다. "
        "재구매 의사 비율이 50%보다 큰지 검정한다(귀무가설: p = 0.5, 대립가설: p > 0.5). 유의수준은 0.05이다.\n\n"
        "1) 표본 비율을 구하시오.\n"
        "2) 정규근사를 쓰는 z 검정통계량 z = (p̂ − 0.5) / √(0.5·0.5/n) 을 구하시오.\n"
        "3) 이항검정(단측, `alternative='greater'`)의 p-value를 구하시오."
    ),
    subqs=[("1) 표본 비율", "float", 3, FMT3), ("2) z 통계량", "float", 3, FMT3), ("3) 이항검정 p-value", "float", 4, FMT4)],
    starter='import pandas as pd\nimport numpy as np\nfrom scipy import stats\n\ndf = pd.read_csv("data/repurchase.csv")\n\n# 사용자 코딩\n',
    solution='''import pandas as pd
import numpy as np
from scipy import stats

df = pd.read_csv("data/repurchase.csv")
n = len(df)
k = int(df["재구매의사"].sum())
phat = k / n
ans1 = round(phat, 3)
ans2 = round((phat - 0.5) / np.sqrt(0.5 * 0.5 / n), 3)
ans3 = round(stats.binomtest(k, n, p=0.5, alternative="greater").pvalue, 4)
''',
    explain="비율 z검정은 공식을 직접 계산하고, 정확한 이항분포 검정은 `scipy.stats.binomtest`를 씁니다(`alternative`로 단측 지정).",
)
