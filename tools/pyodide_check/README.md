# Pyodide 검사 (인공지능 트랙)

사이트(daylang `/bigdata/lab/<수업>`)는 브라우저의 **Pyodide 0.27.2**(numpy 2.0.2, pandas 2.2.3, scipy 1.14.1, scikit-learn 1.6.1, scikit-image 0.25.0, matplotlib 3.8.4)에서 문제를 채점합니다. 로컬 파이썬(최신 라이브러리)에서 통과해도 브라우저에서는 숫자가 다를 수 있어서, 같은 엔진으로 한 번 더 돌립니다.

검사 내용: 수업마다 새 엔진을 띄우고, 문제마다 `helper → 앞 문제 정답(조용히) → 코드 → check` 순서로 실행합니다(사이트 워커 `py-lab-worker.js`와 같음). 패키지는 코드가 import한 것만 불러옵니다.
- 정답: 모두 ✅
- 빈칸 코드(stub)와 오답(`wrong`): ❌ 또는 오류
- 4초 넘게 걸린 문제는 ⏱로 표시

## 실행

```bash
cd tools/pyodide_check
npm install                       # 처음 한 번 (패키지 wheel은 첫 실행 때 CDN에서 받아 node_modules에 캐시)
cd ../..
python tools/ai_tracks.py --dump ai.json        # Windows: <venv>\Scripts\python.exe
node tools/pyodide_check/harness.mjs ai.json        # 전부 (약 10분)
node tools/pyodide_check/harness.mjs ai.json r0     # 슬러그 앞부분으로 거르기 (회귀만)
```

마지막 줄 `problems found: 0`이면 통과입니다. `ai.json`은 커밋하지 않습니다.

## 버전에 민감했던 곳 (Pyodide를 올리면 다시 확인)

- 분류 c05: HistGradientBoosting이 버전마다 달라 GradientBoosting 사용
- 회귀 r04: 8차 이상 다항식은 수치가 불안정해 7차까지만
- 군집 u06: digits K-평균은 `random_state=2`일 때만 두 버전 결과가 같음 (0은 다름)
