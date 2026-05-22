import socket
import json
from typing import Dict, Optional
from urllib.request import urlopen, Request
from urllib.error import URLError


def is_port_open(host: str, port: int, timeout: float = 2.0) -> bool:
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            return s.connect_ex((host, port)) == 0
    except (socket.error, OSError):
        return False


def get_local_ip() -> str:
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            return s.getsockname()[0]
    except Exception:
        return "127.0.0.1"


def get_hostname() -> str:
    return socket.gethostname()


def resolve_dns(hostname: str) -> list:
    try:
        return socket.getaddrinfo(hostname, None)
    except socket.gaierror:
        return []


def http_get(url: str, headers: Optional[Dict] = None, timeout: float = 10.0) -> str:
    req = Request(url)
    if headers:
        for k, v in headers.items():
            req.add_header(k, v)
    with urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8")


def http_json(url: str, headers: Optional[Dict] = None, timeout: float = 10.0) -> Dict:
    content = http_get(url, headers, timeout)
    return json.loads(content)


def ping(host: str, port: int = 80, timeout: float = 2.0) -> float:
    import time
    start = time.time()
    if is_port_open(host, port, timeout):
        return (time.time() - start) * 1000
    return -1
