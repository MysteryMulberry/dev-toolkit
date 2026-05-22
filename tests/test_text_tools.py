import tempfile
import pytest
from pathlib import Path
from dev_toolkit.text_tools import count_text, change_case, unique_lines, sort_lines


class TestCountText:
    def test_count_words(self, tmp_path):
        f = tmp_path / "test.txt"
        f.write_text("hello world foo bar")
        import io, sys
        from dev_toolkit.text_tools import read_text
        text = read_text(str(f))
        assert len(text.split()) == 4


class TestChangeCase:
    def test_upper(self, tmp_path):
        f = tmp_path / "test.txt"
        f.write_text("hello")
        out = tmp_path / "out.txt"
        class Args:
            file = str(f); case_type = "upper"; output = str(out)
        change_case(Args())
        assert out.read_text() == "HELLO"

    def test_lower(self, tmp_path):
        f = tmp_path / "test.txt"
        f.write_text("HELLO")
        out = tmp_path / "out.txt"
        class Args:
            file = str(f); case_type = "lower"; output = str(out)
        change_case(Args())
        assert out.read_text() == "hello"


class TestUniqueLines:
    def test_removes_duplicates(self, tmp_path):
        f = tmp_path / "test.txt"
        f.write_text("apple\nbanana\napple\ncherry\nbanana")
        out = tmp_path / "out.txt"
        class Args:
            file = str(f); output = str(out)
        unique_lines(Args())
        lines = out.read_text().strip().splitlines()
        assert len(lines) == 3


class TestSortLines:
    def test_sorts_alphabetically(self, tmp_path):
        f = tmp_path / "test.txt"
        f.write_text("cherry\napple\nbanana")
        out = tmp_path / "out.txt"
        class Args:
            file = str(f); output = str(out)
        sort_lines(Args())
        lines = out.read_text().strip().splitlines()
        assert lines == ["apple", "banana", "cherry"]
