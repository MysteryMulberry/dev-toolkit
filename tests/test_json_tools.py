import json
import tempfile
import pytest
from pathlib import Path
from dev_toolkit.json_tools import read_json, write_json, get_keys, find_differences


class TestReadJson:
    def test_read_from_file(self, tmp_path):
        f = tmp_path / "test.json"
        f.write_text('{"key": "value"}')
        assert read_json(str(f)) == {"key": "value"}

    def test_read_nested(self, tmp_path):
        f = tmp_path / "test.json"
        f.write_text('{"a": {"b": [1, 2, 3]}}')
        result = read_json(str(f))
        assert result["a"]["b"] == [1, 2, 3]


class TestWriteJson:
    def test_write_to_file(self, tmp_path):
        f = tmp_path / "out.json"
        write_json({"x": 1}, str(f))
        assert json.loads(f.read_text()) == {"x": 1}

    def test_write_sorted(self, tmp_path):
        f = tmp_path / "out.json"
        write_json({"b": 2, "a": 1}, str(f), sort_keys=True)
        text = f.read_text()
        assert text.index('"a"') < text.index('"b"')


class TestGetKeys:
    def test_flat_keys(self):
        assert get_keys({"a": 1, "b": 2}) == ["a", "b"]

    def test_nested_keys(self):
        keys = get_keys({"a": {"b": {"c": 1}}})
        assert "a" in keys and "a.b" in keys and "a.b.c" in keys

    def test_array_keys(self):
        keys = get_keys({"items": [1, 2]})
        assert "items[0]" in keys


class TestFindDifferences:
    def test_no_diff(self):
        assert find_differences({"a": 1}, {"a": 1}) == []

    def test_value_change(self):
        diffs = find_differences({"a": 1}, {"a": 2})
        assert len(diffs) == 1

    def test_key_added(self):
        diffs = find_differences({"a": 1}, {"a": 1, "b": 2})
        assert any("Added" in d for d in diffs)

    def test_type_mismatch(self):
        diffs = find_differences({"a": 1}, {"a": "1"})
        assert any("Type mismatch" in d for d in diffs)
