"""작업형2 result.csv 채점기. 로컬 검증(verify_exam.py)과 브라우저(Pyodide 워커)가 같은 소스를 쓴다.

grade_t2(csv_text, new_csvs, y_true, spec, tiers, nrows) -> dict
  csv_text : 지시 파일명(result.csv) 내용, 없으면 None
  new_csvs : 코드가 만든 다른 csv 파일 {이름: 내용} (파일명 위반 판정용)
  y_true   : 평가 데이터 정답(숫자 리스트)
  spec     : {"column": "pred", "metric": "f1"|"rmse", "higher_better": bool}
  tiers    : [[기준값, 점수], ...]  좋은 구간부터. 최저 구간 미만이면 0점
"""
import io

import numpy as np
import pandas as pd

PENALTY = 3


def _metric(kind, y, p):
    y = np.asarray(y, dtype=float)
    p = np.asarray(p, dtype=float)
    if kind == "rmse":
        return float(np.sqrt(np.mean((y - p) ** 2)))
    if kind == "f1":
        tp = float(((p == 1) & (y == 1)).sum())
        fp = float(((p == 1) & (y == 0)).sum())
        fn = float(((p == 0) & (y == 1)).sum())
        return 0.0 if tp == 0 else 2 * tp / (2 * tp + fp + fn)
    raise ValueError(kind)


def _tier_score(value, tiers, higher_better):
    for thr, score in tiers:
        if (value >= thr) if higher_better else (value <= thr):
            return score
    return 0


def grade_t2(csv_text, new_csvs, y_true, spec, tiers, nrows):
    notes, deduct = [], 0
    max_score = tiers[0][1]
    text = csv_text
    if text is None:
        if new_csvs:
            name = sorted(new_csvs)[0]
            text = new_csvs[name]
            deduct += PENALTY
            notes.append(f"지시 파일명 미사용({name}): -{PENALTY}점")
        else:
            return {"score": 0, "metric": None, "tier": 0, "deduct": 0, "notes": ["result.csv가 생성되지 않았습니다. 0점"], "max": max_score}
    try:
        df = pd.read_csv(io.StringIO(text))
    except Exception as e:  # noqa: BLE001
        return {"score": 0, "metric": None, "tier": 0, "deduct": deduct, "notes": notes + [f"CSV를 읽을 수 없습니다({type(e).__name__}). 0점"], "max": max_score}
    col = spec["column"]
    if col in df.columns:
        extra = [c for c in df.columns if c != col]
        if extra:
            deduct += PENALTY
            notes.append(f"제출 칼럼 1개 초과({', '.join(map(str, extra))}): -{PENALTY}점")
        pred = df[col]
    else:
        if len(df.columns) >= 1:
            deduct += PENALTY
            notes.append(f"지시 칼럼명 미사용({', '.join(map(str, df.columns))}): -{PENALTY}점")
        if len(df.columns) > 1:
            deduct += PENALTY
            notes.append(f"제출 칼럼 1개 초과: -{PENALTY}점")
        # 가장 오른쪽 칼럼을 예측값으로 본다(index 칼럼이 왼쪽에 붙는 실수가 흔함)
        pred = df.iloc[:, -1] if len(df.columns) else None
    if pred is None or len(pred) != nrows:
        n = 0 if pred is None else len(pred)
        return {"score": 0, "metric": None, "tier": 0, "deduct": deduct, "notes": notes + [f"행 수 불일치(제출 {n}행 / 평가 {nrows}행): 지표를 계산할 수 없어 0점"], "max": max_score}
    try:
        value = _metric(spec["metric"], y_true, pred.astype(float).values)
    except Exception as e:  # noqa: BLE001
        return {"score": 0, "metric": None, "tier": 0, "deduct": deduct, "notes": notes + [f"예측값을 숫자로 읽을 수 없습니다({type(e).__name__}). 0점"], "max": max_score}
    tier = _tier_score(value, tiers, spec["higher_better"])
    if tier == 0:
        notes.append("평가지표가 최저 구간에 못 미쳐 0점")
        return {"score": 0, "metric": value, "tier": 0, "deduct": deduct, "notes": notes, "max": max_score}
    return {"score": max(0, tier - deduct), "metric": value, "tier": tier, "deduct": deduct, "notes": notes, "max": max_score}
