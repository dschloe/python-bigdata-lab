# 데이터 분석 트랙(시각화·통계·회귀) 수업 작성 지침

daylang(daylang.com) 데이터 분석 탭의 실습 수업 원본입니다. 본보기: `tools/viz_spec/vz01_figure_axes.py`. 먼저 그 파일 전체를 읽고 형식을 그대로 따르세요.

## 파일과 형식
- 시각화 `tools/viz_spec/vzNN_<이름>.py`, 통계 `tools/stats_spec/stNN_<이름>.py`, 회귀 `tools/regression_spec/rgNN_<이름>.py`.
- 모듈 변수: `SLUG`(파일 이름과 같게), `TITLE`(`"N. 제목"`), `PACKAGES`(브라우저가 받을 패키지 목록), `INTRO`(`**목표:**`·`**예상 시간:**` 줄은 사이트에도 나감), `PROBLEMS`.
  - 선택: `generate(outdir)`(오리지널 합성 CSV를 outdir에 씀, 수업 CSV 합계 200KB 이하, seed 고정), `PAPER = {"slug": ..., "title": ..., "date": "YYYY-MM-DD"}`(짝이 되는 daylang 이론 글. 사이트는 date가 지난 뒤에만 링크).
- `PACKAGES`: 쓰는 것만. 시각화 `["numpy", "pandas", "matplotlib"]`, seaborn 수업만 `+ "seaborn"`. 통계·회귀는 `["numpy"]`(+pandas가 필요할 때만), scipy는 그 수업에서 실제로 import할 때만 넣는다. scikit-learn은 쓰지 않는다(약 15MB; 이 트랙은 numpy로 직접 계산하는 것이 목적).
- 문제 dict 키: `concept`(마크다운, `---\n## 🔹 ...`로 시작), `title`, `level`(하/중/상), `prompt`, `stub`/`solution`(보통 `**_mk(코드)`; `«정답»`이 학생 코드에서는 `____`), `wrong`, `check`, `explain`, `hints`(정확히 2개, 둘째는 빈칸 정답을 그대로 알려 줌).
- 수업당 5~6문제: 하 2, 중 2~3, 상 1(상은 stub이 `# 직접 작성`).
- `check`: 한 줄에 `check("라벨", 값식, 기대값)` 하나씩(빌드가 둘째 인자를 lambda로 감싼다). 기대값은 **파이썬 리터럴**(숫자·문자열·리스트·튜플·bool). numpy 값은 `float(...)`, `round(..., k)`, `bool(...)`, `[float(v) for v in ...]`로 바꿔 비교한다. 기대 숫자는 추측하지 말고 실제로 계산해서 넣는다.
- 문제마다 앞 문제의 정답이 조용히 먼저 실행된다. 그래도 문제마다 변수 이름을 다르게(`fig1, ax1`, `fig2, ax2` …) 하고, 데이터는 문제마다 다시 읽게 쓴다(`HEAD` 문자열).

## 오답(`wrong`) — 필수
- 문제마다 **학생이 실제로 할 법한 실수 하나**를 정답 코드에서 한 곳만 바꿔 만든다(`_wrong(코드, 바꿀 부분, 바꾼 것)`). 예: `ddof=0`↔`ddof=1`, x·y 축 바꿈, `linspace` 점 개수 하나 차이, 표본/모집단 혼동, 단측/양측, 절편 빠뜨림, 표준화 안 함, `figsize` 순서.
- 그 오답은 **오류 없이 실행되고 채점에서 ❌가 나와야** 한다. 오답이 통과하면 채점(check)을 보강한다(값을 직접 꺼내 비교).

## 시각화 채점
- 픽셀이 아니라 그림 객체로: `ax.get_title()`, `get_xlabel()`, `len(ax.lines)`, `ax.lines[i].get_xdata()/get_ydata()/get_color()/get_linestyle()/get_marker()`, `len(ax.patches)`, `p.get_height()`, `ax.get_legend().get_texts()`, `ax.collections[0].get_offsets()`, `fig.axes`, `fig.get_size_inches()`, `ax.get_xlim()`, `ax.texts`, `ax.get_xticks()`.
- 그림 속 글자는 영어(한글 글꼴이 없어 네모로 보임). 색은 `matplotlib.colors.to_hex(...)`로 비교.
- 그림은 저장하지 않는다(사이트는 실행할 때마다 PNG로 화면에만 띄움). `savefig`를 가르칠 때는 `io.BytesIO()`에 쓴다.

## 통계·회귀
- 이론 글(daylang 저장소 `/Users/evan/myApps/daily-english-10/.claude/worktrees/track-data-labs-56585b/web/content/papers/<slug>.md`, 엘라스틱넷은 `git -C 그 경로 show origin/paper-elastic-net:web/content/papers/elastic-net-zou-hastie.md`)을 먼저 읽고, 글에 나온 **숫자·장난감 예를 코드로 다시 계산하는 문제를 1~2개** 넣는다(글의 문장은 옮기지 않고 숫자·구조만). 글과 숫자가 다르면 보고에 적는다.
- 난수는 `np.random.default_rng(seed)`. 시뮬레이션 채점은 같은 seed로 재현되는 값이나 허용 오차(`abs(x - 기대) < tol`)로.
- 수식은 말로 먼저 풀고 코드로 확인. numpy로 직접 계산한 뒤 scipy·`np.polyfit`·`np.linalg.lstsq`와 맞는지 대조하는 구성을 권장.

## 말투·저작권
- 화자는 **대학교 1학년 대상 강사**: 정의를 정확히 쓰되 그림·작은 예로 먼저 보여 주고, 수식은 말로 풀고 나서. `explain`에는 정답 이유 + 그 오답이 왜 그럴듯한지 한두 문장.
- 교재(정석, ISLP, 시판 책 등)의 문장·예제·그림은 옮기지 않는다. 데이터는 전부 직접 만든 가상 자료.

## 확인 (전부 통과해야 끝)
```bash
PY=/Users/evan/myApps/daily-english-10/scripts/.venv/bin/python
cd /Users/evan/programming_edu/pbl-data-labs
$PY tools/build_notebooks.py > /dev/null
MPLBACKEND=Agg $PY tools/verify_solutions.py vz0      # 내 수업만 (❌ 0)
LAB_CONTENT_OUT=/tmp/<내이름>.json $PY tools/build_site.py
cd tools/pyodide_check && LAB_CONTENT_OUT=/tmp/<내이름>.json node check.mjs <수업 id 일부> ...
```
`check.mjs`는 브라우저와 같은 Pyodide 0.27.2(numpy 2.0.2, pandas 2.2.3, matplotlib 3.8.4, scipy 1.14.1, seaborn 0.13.2)로 정답 ✅와 오답 ❌를 본다. 로컬 venv(pandas 3, numpy 2.5)와 결과가 다르면 둘 다 통과하게 고친다. `docs/content.json`은 직접 만들지 말고 `LAB_CONTENT_OUT`을 쓴다. git 커밋은 하지 않는다.

## 작성하며 알게 된 것 (2026-12-19)
- check에 import 줄을 쓰지 않는다(빌드의 thunkify가 깨짐). 문제 코드가 만든 이름만 쓴다.
- Pyodide는 32비트라 np.bincount가 int64 입력에서 실패한다. 쓰지 않는다.
- 수식($…$, $$…$$)은 daylang 수업 화면이 KaTeX로 그린다. 이 저장소의 GitHub Pages 화면은 그대로 보이므로, 말로 풀 수 있으면 말로 쓴다.
- 전체 build_notebooks.py를 돌리면 bigdata/*/t1_03_outlier_scale/data/sensor_readings.csv가 로컬 numpy 판 차이로 한 줄 바뀐다. 커밋하지 않고 git checkout으로 되돌린다.
