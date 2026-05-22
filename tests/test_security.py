import pytest
from dev_toolkit.security import (
    generate_password, check_password_strength, generate_token,
    is_suspicious_path, sanitize_filename, mask_sensitive
)


class TestPasswordGeneration:
    def test_length(self): assert len(generate_password(20)) == 20
    def test_custom_length(self): assert len(generate_password(8)) == 8

class TestPasswordStrength:
    def test_weak(self):
        result = check_password_strength("abc")
        assert result["level"] == "weak"
    def test_strong(self):
        result = check_password_strength("MyStr0ng!P@ss#2024")
        assert result["level"] in ("strong", "very_strong")

class TestToken:
    def test_length(self): assert len(generate_token(32)) > 32

class TestSuspiciousPath:
    def test_path_traversal(self): assert is_suspicious_path("../../etc/passwd")
    def test_normal_path(self): assert not is_suspicious_path("data/file.txt")

class TestSanitizeFilename:
    def test_removes_special(self): assert sanitize_filename('file<>:name') == 'file_name'
    def test_normal(self): assert sanitize_filename("normal.txt") == "normal.txt"

class TestMaskSensitive:
    def test_mask_email(self):
        result = mask_sensitive("Contact user@example.com for info")
        assert "****" in result
    def test_mask_password(self):
        result = mask_sensitive('password=secret123')
        assert "****" in result
