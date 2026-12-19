"""인공지능 트랙의 가상 데이터 (직접 만든 합성 자료, 시드 고정). 수업 스펙의 generate()가 부른다."""
from __future__ import annotations

import numpy as np
import pandas as pd


def coupon(outdir) -> None:
    """앱 쿠폰 반응: 회원 600명, 쿠폰사용(0/1)."""
    rng = np.random.default_rng(7101)
    n = 600
    visits = rng.poisson(5, n)
    recency = rng.integers(0, 61, n)
    spend = (rng.gamma(4, 9, n) + 5).round(0).astype(int)  # 천 원
    push = rng.binomial(1, 0.45, n)
    logit = -1.0 + 0.32 * visits - 0.075 * recency + 0.012 * spend + 0.9 * push
    used = rng.binomial(1, 1 / (1 + np.exp(-logit)))
    pd.DataFrame(
        {
            "회원ID": [f"U{i:03d}" for i in range(1, n + 1)],
            "방문횟수": visits,
            "최근방문": recency,
            "평균결제": spend,
            "앱알림": push,
            "쿠폰사용": used,
        }
    ).to_csv(outdir / "coupon.csv", index=False, encoding="utf-8")


def fraud(outdir) -> None:
    """카드 거래 3,000건 중 이상거래 160건(약 5.3%)."""
    rng = np.random.default_rng(7202)
    n = 3000
    hour = rng.integers(0, 24, n)
    overseas = rng.binomial(1, 0.08, n)
    amount = (rng.lognormal(10.2, 0.9, n) / 100).round(0) * 100  # 원
    recent = rng.poisson(1.2, n)
    night = ((hour <= 4) | (hour >= 23)).astype(int)
    logit = -6.2 + 2.6 * overseas + 2.2 * night + 0.8 * recent + 1.4 * (np.log(amount) - 10.2)
    label = rng.binomial(1, 1 / (1 + np.exp(-logit)))
    pd.DataFrame(
        {
            "금액": amount.astype(int),
            "시각": hour,
            "해외": overseas,
            "최근1시간": recent,
            "이상": label,
        }
    ).to_csv(outdir / "fraud.csv", index=False, encoding="utf-8")


def rent(outdir) -> None:
    """원룸·투룸 월세 500건 (만 원). 면적·역거리·층·연식·구·유형."""
    rng = np.random.default_rng(7303)
    n = 500
    gu = rng.choice(["동구", "서구", "남구", "북구"], n, p=[0.3, 0.25, 0.25, 0.2])
    kind = rng.choice(["원룸", "투룸", "오피스텔"], n, p=[0.5, 0.3, 0.2])
    area = np.where(kind == "투룸", rng.normal(42, 6, n), np.where(kind == "오피스텔", rng.normal(30, 4, n), rng.normal(23, 4, n)))
    area = np.clip(area, 13, 70).round(1)
    dist = rng.gamma(2.2, 220, n).round(0).astype(int)  # 역까지 m
    floor = rng.integers(1, 16, n)
    age = rng.integers(0, 31, n)
    gu_add = pd.Series(gu).map({"동구": 0, "서구": 6, "남구": 12, "북구": -4}).to_numpy()
    kind_add = pd.Series(kind).map({"원룸": 0, "투룸": 5, "오피스텔": 9}).to_numpy()
    price = (
        12
        + 1.35 * area
        + 9 * np.exp(-dist / 500)
        + 0.35 * floor
        - 0.45 * age
        + 0.006 * (age - 15) ** 2 * 10
        + gu_add
        + kind_add
        + rng.normal(0, 4.5, n)
    )
    pd.DataFrame(
        {
            "면적": area,
            "역거리": dist,
            "층": floor,
            "연식": age,
            "구": gu,
            "유형": kind,
            "월세": price.round(0).astype(int),
        }
    ).to_csv(outdir / "rent.csv", index=False, encoding="utf-8")


def shoppers(outdir) -> None:
    """온라인 서점 회원 300명의 한 해 기록: 구매횟수·평균금액·야간비율·할인사용률 (네 무리)."""
    rng = np.random.default_rng(7404)
    centers = np.array(
        [
            [4, 18, 0.15, 0.6],  # 할인 사냥꾼
            [20, 22, 0.25, 0.2],  # 단골
            [6, 75, 0.1, 0.1],  # 큰손
            [12, 15, 0.75, 0.3],  # 올빼미
        ]
    )
    scale = np.array([2.0, 6.0, 0.08, 0.1])
    sizes = [90, 80, 50, 80]
    rows = []
    for c, k in zip(centers, sizes):
        rows.append(c + rng.normal(0, 1, (k, 4)) * scale)
    X = np.vstack(rows)
    order = rng.permutation(len(X))
    X = X[order]
    X[:, 0] = np.clip(X[:, 0], 1, None).round(0)
    X[:, 1] = np.clip(X[:, 1], 5, None).round(1)
    X[:, 2:] = np.clip(X[:, 2:], 0, 1).round(2)
    pd.DataFrame(
        {
            "회원ID": [f"M{i:03d}" for i in range(1, len(X) + 1)],
            "구매횟수": X[:, 0].astype(int),
            "평균금액": X[:, 1],
            "야간비율": X[:, 2],
            "할인사용률": X[:, 3],
        }
    ).to_csv(outdir / "shoppers.csv", index=False, encoding="utf-8")


def mk(t: str) -> dict:
    """«정답» 표시를 정답 코드와 ____ 빈칸 코드로 나눈다."""
    import re

    return {"solution": re.sub(r"«(.*?)»", r"\1", t, flags=re.S), "stub": re.sub(r"«(.*?)»", "____", t, flags=re.S)}


ML_NOTE = """\
**진행 방식:** 개념을 읽고 `____` 빈칸을 채워 실행하면 바로 채점됩니다. 앞 문제의 정답 코드가 먼저 실행된 상태에서 시작하므로 앞에서 만든 변수를 그대로 씁니다.
> 데이터는 직접 만든 **가상 자료**이거나 scikit-learn에 들어 있는 공개 예제 데이터입니다. 난수는 `random_state`로 고정해 누가 돌려도 같은 결과가 나옵니다."""


IMG_NOTE = """\
**진행 방식:** 개념을 읽고 `____` 빈칸을 채워 실행하면 바로 채점됩니다. 앞 문제의 정답 코드가 먼저 실행된 상태에서 시작하므로 앞에서 만든 변수를 그대로 씁니다.
> 그림은 파일을 받지 않고 **numpy로 직접 그려** 씁니다(도형·그러데이션·잡음). 그래서 데이터를 만드는 코드도 함께 보이고, 난수는 고정해 누가 돌려도 같은 결과가 나옵니다. OpenCV 대신 브라우저에서 돌아가는 numpy·scipy·scikit-image를 씁니다."""
