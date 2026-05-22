import base64
import quopri
import urllib.parse
from typing import Optional


def base64_encode(data: str, encoding: str = "utf-8") -> str:
    return base64.b64encode(data.encode(encoding)).decode("ascii")


def base64_decode(data: str, encoding: str = "utf-8") -> str:
    return base64.b64decode(data.encode("ascii")).decode(encoding)


def url_encode(data: str) -> str:
    return urllib.parse.quote(data, safe="")


def url_decode(data: str) -> str:
    return urllib.parse.unquote(data)


def html_encode(data: str) -> str:
    return data.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;").replace("'", "&#39;")


def html_decode(data: str) -> str:
    return data.replace("&lt;", "<").replace("&gt;", ">").replace("&quot;", '"').replace("&#39;", "'").replace("&amp;", "&")


def quoted_printable_encode(data: str, encoding: str = "utf-8") -> str:
    return quopri.encodestring(data.encode(encoding)).decode("ascii")


def quoted_printable_decode(data: str, encoding: str = "utf-8") -> str:
    return quopri.decodestring(data.encode("ascii")).decode(encoding)


def rot13(data: str) -> str:
    result = []
    for c in data:
        if "a" <= c <= "z":
            result.append(chr((ord(c) - ord("a") + 13) % 26 + ord("a")))
        elif "A" <= c <= "Z":
            result.append(chr((ord(c) - ord("A") + 13) % 26 + ord("A")))
        else:
            result.append(c)
    return "".join(result)


ENCODINGS = {
    "base64": (base64_encode, base64_decode),
    "url": (url_encode, url_decode),
    "html": (html_encode, html_decode),
    "qp": (quoted_printable_encode, quoted_printable_decode),
    "rot13": (rot13, rot13),
}
