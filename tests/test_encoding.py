import pytest
from dev_toolkit.encoding import (
    base64_encode, base64_decode, url_encode, url_decode,
    html_encode, html_decode, rot13
)


class TestBase64:
    def test_encode(self): assert base64_encode("hello") == "aGVsbG8="
    def test_decode(self): assert base64_decode("aGVsbG8=") == "hello"
    def test_roundtrip(self):
        assert base64_decode(base64_encode("test data")) == "test data"

class TestUrl:
    def test_encode(self): assert url_encode("hello world") == "hello%20world"
    def test_decode(self): assert url_decode("hello%20world") == "hello world"
    def test_roundtrip(self):
        assert url_decode(url_encode("a=1&b=2")) == "a=1&b=2"

class TestHtml:
    def test_encode(self): assert html_encode("<div>") == "&lt;div&gt;"
    def test_decode(self): assert html_decode("&lt;div&gt;") == "<div>"

class TestRot13:
    def test_basic(self): assert rot13("hello") == "uryyb"
    def test_roundtrip(self): assert rot13(rot13("test")) == "test"
    def test_preserves_nonalpha(self): assert rot13("hello!") == "uryyb!"
