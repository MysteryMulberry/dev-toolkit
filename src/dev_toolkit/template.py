import re
from typing import Any, Dict, Optional


class TemplateEngine:
    def __init__(self, delimiters: tuple = ("{{", "}}")):
        self.left, self.right = delimiters
        self.pattern = re.compile(
            re.escape(self.left) + r"\s*(.+?)\s*" + re.escape(self.right)
        )
        self.filters: Dict[str, callable] = {
            "upper": str.upper,
            "lower": str.lower,
            "title": str.title,
            "strip": str.strip,
            "capitalize": str.capitalize,
            "len": len,
            "int": lambda x: int(x),
            "float": lambda x: float(x),
            "default": lambda x, d="": x if x else d,
        }

    def register_filter(self, name: str, func: callable):
        self.filters[name] = func

    def render(self, template: str, context: Dict[str, Any]) -> str:
        def replacer(match):
            expr = match.group(1).strip()
            parts = [p.strip() for p in expr.split("|")]
            var_name = parts[0]
            value = self._resolve(var_name, context)
            for f in parts[1:]:
                value = self._apply_filter(f, value)
            return str(value) if value is not None else ""
        return self.pattern.sub(replacer, template)

    def render_file(self, filepath: str, context: Dict[str, Any]) -> str:
        from pathlib import Path
        template = Path(filepath).read_text(encoding="utf-8")
        return self.render(template, context)

    def _resolve(self, key: str, context: Dict[str, Any]) -> Any:
        parts = key.split(".")
        value = context
        for part in parts:
            if isinstance(value, dict):
                value = value.get(part)
            elif isinstance(value, (list, tuple)):
                try:
                    value = value[int(part)]
                except (ValueError, IndexError):
                    return None
            else:
                return None
        return value

    def _apply_filter(self, filter_expr: str, value: Any) -> Any:
        if "(" in filter_expr:
            name, args_str = filter_expr.split("(", 1)
            args_str = args_str.rstrip(")")
            args = [a.strip().strip("\"'") for a in args_str.split(",")]
            func = self.filters.get(name)
            if func:
                return func(value, *args) if args else func(value)
        else:
            func = self.filters.get(filter_expr)
            if func:
                return func(value)
        return value
