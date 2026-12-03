from pathlib import Path
import runpy
import sys

import pytest

from load_scores import load_scores


ROOT = Path(__file__).resolve().parent


def 성적파일(tmp_path, 내용):
    path = tmp_path / "성적.csv"
    path.write_text("name,score\n" + 내용, encoding="utf-8")
    return path


def test_정상_파일을_읽는다():
    kept, skipped = load_scores(ROOT / "scores.csv")
    assert kept == [
        ("김하나", 88), ("최,네번", 77), ("김하나", 91),
        ("윤보람", 64), ("서한별", 95),
    ]
    assert [행번호 for 행번호, 원본, 이유 in skipped] == [3, 4, 7, 8, 9]


def test_빈_줄은_건너뛴다(tmp_path):
    path = 성적파일(tmp_path, "민수,80\n\n지우,90\n")
    assert load_scores(path) == ([("민수", 80), ("지우", 90)], [])


def test_이름에_쉼표가_있어도_읽는다(tmp_path):
    path = 성적파일(tmp_path, '"최,네번",77\n')
    assert load_scores(path) == ([("최,네번", 77)], [])


def test_없는_파일이면_오류가_난다(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_scores(tmp_path / "없는파일.csv")


def test_헤더만_있으면_빈_결과():
    assert load_scores(ROOT / "empty.csv") == ([], [])


@pytest.mark.parametrize("점수,유효", [
    (-1, False), (0, True), (1, True),
    (99, True), (100, True), (101, False),
])
def test_점수_경계값(tmp_path, 점수, 유효):
    원본 = f"민수,{점수}"
    path = 성적파일(tmp_path, 원본 + "\n")
    if 유효:
        assert load_scores(path) == ([("민수", 점수)], [])
    else:
        assert load_scores(path) == ([], [(2, 원본, "점수가 0~100 밖")])


def test_이름이_빈_행만_제외한다(tmp_path):
    path = 성적파일(tmp_path, ",90\n민수,75\n")
    assert load_scores(path) == ([("민수", 75)], [(2, ",90", "이름이 비어 있음")])


def test_직접_실행하면_결과를_출력한다(tmp_path, monkeypatch, capsys):
    path = 성적파일(tmp_path, "민수,80\n지우,101\n")
    script = str(ROOT / "load_scores.py")
    monkeypatch.setattr(sys, "argv", [script, str(path)])
    runpy.run_path(script, run_name="__main__")
    assert capsys.readouterr().out.splitlines() == [
        "읽은 줄 : 1개", "  민수 80", "건너뛴 줄 : 1개",
        "  3행  지우,101   ← 점수가 0~100 밖",
    ]
