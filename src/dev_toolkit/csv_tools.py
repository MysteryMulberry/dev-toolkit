import csv
import io
import sys
from pathlib import Path
from typing import Dict, List, Optional, Union


def read_csv(filepath: str, delimiter: str = ",", encoding: str = "utf-8") -> List[Dict[str, str]]:
    with open(filepath, "r", encoding=encoding, newline="") as f:
        reader = csv.DictReader(f, delimiter=delimiter)
        return list(reader)


def write_csv(data: List[Dict[str, str]], filepath: str, delimiter: str = ",", encoding: str = "utf-8"):
    if not data:
        return
    fieldnames = list(data[0].keys())
    with open(filepath, "w", encoding=encoding, newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter=delimiter)
        writer.writeheader()
        writer.writerows(data)


def csv_to_json(filepath: str, delimiter: str = ",", encoding: str = "utf-8") -> str:
    import json
    data = read_csv(filepath, delimiter, encoding)
    return json.dumps(data, indent=2, ensure_ascii=False)


def filter_csv(filepath: str, column: str, value: str, delimiter: str = ",") -> List[Dict]:
    data = read_csv(filepath, delimiter)
    return [row for row in data if row.get(column) == value]


def sort_csv(filepath: str, column: str, reverse: bool = False, delimiter: str = ",") -> List[Dict]:
    data = read_csv(filepath, delimiter)
    return sorted(data, key=lambda row: row.get(column, ""), reverse=reverse)


def csv_summary(filepath: str, delimiter: str = ",") -> Dict:
    data = read_csv(filepath, delimiter)
    if not data:
        return {}
    columns = list(data[0].keys())
    summary = {}
    for col in columns:
        values = [row[col] for row in data if row.get(col)]
        summary[col] = {"count": len(values), "unique": len(set(values)), "empty": len(data) - len(values)}
    return summary
