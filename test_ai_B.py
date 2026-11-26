import pytest

from load_scores import load_scores


def write_scores(tmp_path, *rows):
    path = tmp_path / "scores.csv"
    path.write_bytes(("\n".join(("name,score", *rows)) + "\n").encode("utf-8"))
    return path


def assert_skipped(entry, line_number, original):
    recorded_number, recorded_line, reason = entry
    assert recorded_number == line_number
    assert recorded_line.rstrip("\r\n") == original
    assert isinstance(reason, str) and reason.strip()


def test_keeps_order_duplicate_names_and_quoted_comma(tmp_path):
    path = write_scores(tmp_path, "윤서,77", '"김,도윤",35', "윤서,21")
    kept, skipped = load_scores(path)
    assert kept == [("윤서", 77), ("김,도윤", 35), ("윤서", 21)]
    assert all(type(score) is int for _, score in kept)
    assert skipped == []


@pytest.mark.parametrize("rows", [(), ("", ""), ("",)])
def test_header_and_empty_lines(tmp_path, rows):
    path = write_scores(tmp_path, *rows)
    kept, skipped = load_scores(path)
    assert kept == []
    assert skipped == []


@pytest.mark.parametrize(
    "invalid",
    [
        "이름뿐",
        "세열,12,추가",
        ",81",
        "민서,",
        "민서,팔십",
        "민서,80.5",
        "민서,-1",
        "민서,101",
    ],
)
def test_skips_bad_row_and_continues_without_changing_input(tmp_path, invalid):
    path = write_scores(tmp_path, "처음,0", "", invalid, "끝,100")
    before = path.read_bytes()
    kept, skipped = load_scores(path)
    assert kept == [("처음", 0), ("끝", 100)]
    assert len(skipped) == 1
    assert_skipped(skipped[0], 4, invalid)
    assert path.read_bytes() == before


def test_multiple_skips_use_original_line_numbers_and_text(tmp_path):
    path = write_scores(tmp_path, "", '"이,름",oops', "수현,55", "", "수현, 101")
    kept, skipped = load_scores(path)
    assert kept == [("수현", 55)]
    assert len(skipped) == 2
    assert_skipped(skipped[0], 3, '"이,름",oops')
    assert_skipped(skipped[1], 6, "수현, 101")


def test_missing_file_propagates_error(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_scores(tmp_path / "missing.csv")
