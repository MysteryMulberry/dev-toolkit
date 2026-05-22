import json
from pathlib import Path
from typing import Any, Dict, Optional

DEFAULT_CONFIG = {
    "json": {"indent": 2, "sort_keys": False},
    "text": {"default_encoding": "utf-8"},
    "file": {"max_depth": 10, "follow_symlinks": False},
    "hash": {"default_algorithm": "sha256"},
    "time": {"default_timezone": "UTC", "default_format": "%Y-%m-%d %H:%M:%S"},
}

CONFIG_PATH = Path.home() / ".devtool" / "config.json"


def load_config() -> Dict[str, Any]:
    if CONFIG_PATH.exists():
        return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    return DEFAULT_CONFIG.copy()


def save_config(config: Dict[str, Any]):
    CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
    CONFIG_PATH.write_text(json.dumps(config, indent=2), encoding="utf-8")


def get_value(key_path: str, config: Optional[Dict] = None) -> Any:
    config = config or load_config()
    keys = key_path.split(".")
    value = config
    for k in keys:
        if isinstance(value, dict) and k in value:
            value = value[k]
        else:
            raise KeyError(f"Config key not found: {key_path}")
    return value


def set_value(key_path: str, value: Any, config: Optional[Dict] = None) -> Dict:
    config = config or load_config()
    keys = key_path.split(".")
    target = config
    for k in keys[:-1]:
        target = target.setdefault(k, {})
    target[keys[-1]] = value
    return config
