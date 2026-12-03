import pytest

from bug3_logic import find_max


@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        pytest.param([3, 9, 5], 9, id="maximum-in-middle"),
        pytest.param([9, 5, 3], 9, id="maximum-at-start"),
        pytest.param([3, 5, 9], 9, id="maximum-at-end"),
        pytest.param([-8, -3, -6], -3, id="negative-scores"),
        pytest.param([2, 7, 7], 7, id="repeated-maximum"),
    ],
)
def test_find_max(scores, expected):
    assert find_max(scores) == expected


@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        pytest.param([0], 0, id="one-score"),
        pytest.param([1, 2], 2, id="two-scores-increasing"),
        pytest.param([2, 1], 2, id="two-scores-decreasing"),
    ],
)
def test_find_max_small_inputs(scores, expected):
    assert find_max(scores) == expected


def test_find_max_empty_list():
    with pytest.raises(IndexError):
        find_max([])
