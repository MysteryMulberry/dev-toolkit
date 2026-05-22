import re
from typing import Optional
from urllib.parse import urlparse


def is_valid_email(email: str) -> bool:
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def is_valid_url(url: str) -> bool:
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc])
    except Exception:
        return False


def is_valid_ip(ip: str) -> bool:
    parts = ip.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        try:
            num = int(part)
            if num < 0 or num > 255:
                return False
        except ValueError:
            return False
    return True


def is_valid_semver(version: str) -> bool:
    pattern = r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(?:-((?:0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*)(?:\.(?:0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*))*))?(?:\+([0-9a-zA-Z-]+(?:\.[0-9a-zA-Z-]+)*))?$"
    return bool(re.match(pattern, version))


def is_valid_json_string(s: str) -> bool:
    import json
    try:
        json.loads(s)
        return True
    except (json.JSONDecodeError, TypeError):
        return False


def is_valid_hex_color(color: str) -> bool:
    pattern = r"^#?([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$"
    return bool(re.match(pattern, color))


def is_valid_phone(phone: str, country: str = "CN") -> bool:
    phone = re.sub(r"[\s\-\(\)]", "", phone)
    patterns = {"CN": r"^(\+86)?1[3-9]\d{9}$", "US": r"^(\+1)?[2-9]\d{9}$", "UK": r"^(\+44)?[1-9]\d{9}$"}
    pattern = patterns.get(country, r"^\+?\d{7,15}$")
    return bool(re.match(pattern, phone))
