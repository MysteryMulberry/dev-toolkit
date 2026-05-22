import re
from typing import Dict, List, Optional


def extract_headings(md: str) -> List[Dict[str, Union[int, str]]]:
    pattern = re.compile(r"^(#{1,6})\s+(.+)$", re.MULTILINE)
    return [{"level": len(m.group(1)), "text": m.group(2).strip()} for m in pattern.finditer(md)]


def generate_toc(md: str, max_level: int = 3) -> str:
    headings = extract_headings(md)
    lines = []
    for h in headings:
        if h["level"] > max_level:
            continue
        indent = "  " * (h["level"] - 1)
        anchor = h["text"].lower().strip()
        anchor = re.sub(r"[^\w\s-]", "", anchor)
        anchor = re.sub(r"[-\s]+", "-", anchor)
        lines.append(f"{indent}- [{h['text']}](#{anchor})")
    return "\n".join(lines)


def extract_links(md: str) -> List[Dict[str, str]]:
    pattern = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
    return [{"text": m.group(1), "url": m.group(2)} for m in pattern.finditer(md)]


def extract_code_blocks(md: str, language: Optional[str] = None) -> List[Dict[str, str]]:
    pattern = re.compile(r"```(\w+)?\n(.*?)```", re.DOTALL)
    blocks = [{"language": m.group(1) or "", "code": m.group(2).strip()} for m in pattern.finditer(md)]
    if language:
        blocks = [b for b in blocks if b["language"] == language]
    return blocks


def bold(text: str) -> str: return f"**{text}**"
def italic(text: str) -> str: return f"*{text}*"
def code(text: str) -> str: return f"`{text}`"
def link(text: str, url: str) -> str: return f"[{text}]({url})"
def image(alt: str, url: str) -> str: return f"![{alt}]({url})"
def heading(text: str, level: int = 1) -> str: return f"{'#' * level} {text}"
def table(headers: List[str], rows: List[List[str]]) -> str:
    lines = ["| " + " | ".join(headers) + " |"]
    lines.append("| " + " | ".join(["---"] * len(headers)) + " |")
    for row in rows:
        lines.append("| " + " | ".join(row) + " |")
    return "\n".join(lines)
def task_list(items: List[Dict[str, Union[str, bool]]]) -> str:
    lines = []
    for item in items:
        check = "x" if item.get("done") else " "
        lines.append(f"- [{check}] {item['text']}")
    return "\n".join(lines)
