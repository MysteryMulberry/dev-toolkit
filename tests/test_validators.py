import pytest
from dev_toolkit.validators import (
    is_valid_email, is_valid_url, is_valid_ip,
    is_valid_semver, is_valid_hex_color, is_valid_phone
)


class TestEmail:
    def test_valid(self):
        assert is_valid_email("user@example.com")
        assert is_valid_email("user.name+tag@domain.co.uk")
    def test_invalid(self):
        assert not is_valid_email("invalid")
        assert not is_valid_email("@domain.com")
        assert not is_valid_email("user@")


class TestURL:
    def test_valid(self):
        assert is_valid_url("https://www.example.com")
        assert is_valid_url("http://localhost:8080/path")
    def test_invalid(self):
        assert not is_valid_url("not a url")
        assert not is_valid_url("ftp://")


class TestIP:
    def test_valid(self):
        assert is_valid_ip("192.168.1.1")
        assert is_valid_ip("0.0.0.0")
        assert is_valid_ip("255.255.255.255")
    def test_invalid(self):
        assert not is_valid_ip("256.0.0.0")
        assert not is_valid_ip("1.2.3")


class TestSemver:
    def test_valid(self):
        assert is_valid_semver("1.0.0")
        assert is_valid_semver("2.3.4-alpha.1")
        assert is_valid_semver("0.0.1")
    def test_invalid(self):
        assert not is_valid_semver("1.0")
        assert not is_valid_semver("v1.0.0")


class TestHexColor:
    def test_valid(self):
        assert is_valid_hex_color("#ff0000")
        assert is_valid_hex_color("#fff")
        assert is_valid_hex_color("00ff00")
    def test_invalid(self):
        assert not is_valid_hex_color("#gggggg")
        assert not is_valid_hex_color("#ffff")


class TestPhone:
    def test_cn(self):
        assert is_valid_phone("13812345678", "CN")
        assert is_valid_phone("+8613812345678", "CN")
    def test_invalid(self):
        assert not is_valid_phone("123", "CN")
