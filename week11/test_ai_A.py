import pytest

from load_scores import load_scores


@pytest.fixture
def write_scores(tmp_path):
    def write(contents):
        path = tmp_path / "scores.csv"
        path.write_text(contents, encoding="utf-8")
        return path

    return write


def test_valid_rows_keep_order_and_strip_whitespace(write_scores):
    path = write_scores("이름,점수\n 수민 , 82 \n지우,95\n")
    assert load_scores(path) == ([("수민", 82), ("지우", 95)], [])


def test_missing_file_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_scores(tmp_path / "missing.csv")


def test_header_only(write_scores):
    assert load_scores(write_scores("이름,점수\n")) == ([], [])


@pytest.mark.parametrize("score", [0, 100])
def test_inclusive_score_limits(write_scores, score):
    path = write_scores(f"이름,점수\n지우,{score}\n")
    assert load_scores(path) == ([("지우", score)], [])


@pytest.mark.parametrize(
    ("row", "reason"),
    [
        ("지우", "열 개수가 2가 아님"),
        ("지우,50,기타", "열 개수가 2가 아님"),
        ("   ,85", "이름이 비어 있음"),
        ("지우,  ", "점수가 비어 있음"),
        ("지우,결석", "점수가 정수가 아님"),
        ("지우,83.5", "점수가 정수가 아님"),
        ("지우,-1", "점수가 0~100 밖"),
        ("지우,101", "점수가 0~100 밖"),
    ],
)
def test_invalid_row_is_logged(write_scores, row, reason):
    path = write_scores(f"이름,점수\n{row}\n")
    assert load_scores(path) == ([], [(2, row, reason)])


def test_duplicate_names_are_kept_and_processing_continues(write_scores):
    path = write_scores("이름,점수\n지우,70\n\n민수,미정\n지우,91\n")
    assert load_scores(path) == (
        [("지우", 70), ("지우", 91)],
        [(4, "민수,미정", "점수가 정수가 아님")],
    )
