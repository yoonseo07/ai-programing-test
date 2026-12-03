"""12주차 성적 CSV 정제, 필터링, 그룹화, 통계."""

from pathlib import Path

import pandas as pd


def 정제(df):
    """원본은 유지하고 정제된 성적 표를 반환한다."""
    clean = df.copy()

    # 점수가 비어 있는 행을 제외한다.
    clean = clean.dropna(subset=["점수"])
    print(f"빈 점수 제외 후 {len(clean)}행")

    # 다섯 열의 값이 모두 같은 행은 첫 번째만 남긴다.
    clean = clean.drop_duplicates()
    print(f"중복 제외 후 {len(clean)}행")

    # 반과 과목 이름의 앞뒤 공백을 제거한다.
    clean["반"] = clean["반"].str.strip()
    clean["과목"] = clean["과목"].str.strip()
    print(f"공백 정리 후 {len(clean)}행")

    # 0~100 사이의 정수 점수만 남긴다.
    scores = pd.to_numeric(clean["점수"], errors="coerce")
    valid = scores.between(0, 100) & scores.mod(1).eq(0)
    clean = clean.loc[valid].copy()
    clean["점수"] = scores.loc[valid].astype(int)
    print(f"유효한 점수만 남긴 후 {len(clean)}행")

    return clean


def 반별평균(df):
    """반을 인덱스로 하는 평균 점수 Series를 반환한다."""
    return df.groupby("반")["점수"].mean().round(2)


def 분석():
    """배포 CSV를 읽고 분석 결과를 출력한다."""
    path = Path(__file__).with_name("scores_2026.csv")
    original = pd.read_csv(path, encoding="utf-8", dtype={"학번": "string"})
    print(f"원본 {original.shape[0]}행 {original.shape[1]}열")
    print("\n앞 5행")
    print(original.head().to_string(index=False))
    print("\n열별 자료형")
    print(original.dtypes.to_string())
    print("\n열별 빈 값 개수")
    print(original.isna().sum().to_string())

    print("\n정제")
    clean = 정제(original)

    math_rows = clean[clean["과목"] == "수학"]
    class_one_high_scores = clean[(clean["반"] == "1반") & (clean["점수"] >= 90)]
    print(f"\n수학 {len(math_rows)}행")
    print(f"1반이면서 90점 이상 {len(class_one_high_scores)}행")

    print("\n반별 평균")
    print(반별평균(clean).to_string(float_format="{:.2f}".format))
    print("\n과목과 반별 평균")
    by_subject_class = clean.groupby(["과목", "반"])["점수"].mean().round(2)
    print(by_subject_class.to_string(float_format="{:.2f}".format))

    stats = clean.groupby("반")["점수"].agg(["count", "mean", "median", "max"]).round(2)
    stats.columns = ["개수", "평균", "중앙값", "최댓값"]
    print("\n반별 통계")
    print(stats.to_string(float_format="{:.2f}".format))
    print("\n전체 점수 요약")
    print(clean["점수"].describe().round(2).to_string(float_format="{:.2f}".format))


if __name__ == "__main__":
    분석()
