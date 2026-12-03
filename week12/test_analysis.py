from pathlib import Path

import pandas as pd

from analysis import 반별평균, 정제


DATA = Path(__file__).resolve().parent
SCORES = 정제(pd.read_csv(DATA / "scores_2026.csv", dtype={"학번": "string"}))
MINI = 정제(pd.read_csv(DATA / "mini.csv", dtype={"학번": "string"}))


def test_정제하면_100행이_남는다():
    assert len(SCORES) == 100


def test_정제한_반은_두_종류다():
    assert set(SCORES["반"]) == {"1반", "2반"}


def test_반별_합계의_합은_전체_합계와_같다():
    class_sums = SCORES.groupby("반")["점수"].sum()
    assert class_sums.sum() == SCORES["점수"].sum()


def test_미니데이터의_1반_평균은_80점이다():
    assert 반별평균(MINI)["1반"] == 80.0
