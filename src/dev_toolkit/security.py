import re
import secrets
import string
from typing import List, Optional, Set


COMMON_PASSWORDS = {
    "password", "123456", "12345678", "qwerty", "abc123", "monkey", "master",
    "dragon", "letmein", "login", "princess", "football", "shadow", "sunshine",
    "trustno1", "iloveyou", "batman", "access", "hello", "charlie", "donald",
}

SPECIAL_CHARS = "!@#$%^&*()_+-=[]{}|;:',.<>?/`~"


def generate_password(length: int = 16, upper: bool = True, lower: bool = True, digits: bool = True, special: bool = True) -> str:
    chars = ""
    required = []
    if upper: chars += string.ascii_uppercase; required.append(secrets.choice(string.ascii_uppercase))
    if lower: chars += string.ascii_lowercase; required.append(secrets.choice(string.ascii_lowercase))
    if digits: chars += string.digits; required.append(secrets.choice(string.digits))
    if special: chars += SPECIAL_CHARS; required.append(secrets.choice(SPECIAL_CHARS))
    remaining = [secrets.choice(chars) for _ in range(length - len(required))]
    password = required + remaining
    secrets.SystemRandom().shuffle(password)
    return "".join(password)


def check_password_strength(password: str) -> dict:
    score = 0
    checks = {
        "length_8": len(password) >= 8,
        "length_12": len(password) >= 12,
        "has_upper": bool(re.search(r"[A-Z]", password)),
        "has_lower": bool(re.search(r"[a-z]", password)),
        "has_digit": bool(re.search(r"\d", password)),
        "has_special": bool(re.search(r"[!@#$%^&*()_+\-=\[\]{}|;:',.<>?/`~]", password)),
        "no_common": password.lower() not in COMMON_PASSWORDS,
        "no_sequential": not bool(re.search(r"(abc|bcd|cde|def|123|234|345|456|567|678|789)", password.lower())),
        "no_repeated": not bool(re.search(r"(.)\1{2,}", password)),
    }
    score = sum(checks.values())
    level = "weak" if score <= 3 else "fair" if score <= 5 else "strong" if score <= 7 else "very_strong"
    return {"score": score, "max_score": len(checks), "level": level, "checks": checks}


def generate_token(length: int = 32) -> str:
    return secrets.token_urlsafe(length)


def is_suspicious_path(path: str) -> bool:
    patterns = [r"\.\.", r"\~/", r"/etc/passwd", r"/proc/self", r"\\", r"\x00", r"%00", r"<script", r"javascript:"]
    return any(re.search(p, path, re.IGNORECASE) for p in patterns)


def sanitize_filename(filename: str) -> str:
    filename = re.sub(r'[<>:"/\\|?*\x00-\x1f]', '_', filename)
    filename = re.sub(r'_+', '_', filename).strip('_.')
    return filename or "unnamed"


def mask_sensitive(data: str, patterns: Optional[List[str]] = None) -> str:
    default_patterns = [
        (r'(\d{4})\d{8,11}(\d{4})', r'\1*********\2'),
        (r'([\w.+-]+)@([\w-]+\.[\w.]+)', r'\1@****.\2'),
        (r'(api[_-]?key|token|secret|password|pwd)["\s:=]+(\S+)', r'\1=****'),
    ]
    all_patterns = patterns or default_patterns
    result = data
    for item in all_patterns:
        if isinstance(item, tuple):
            result = re.sub(item[0], item[1], result, flags=re.IGNORECASE)
    return result
