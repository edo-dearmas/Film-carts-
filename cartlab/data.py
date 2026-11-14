"""Load the reference tables in data/*.csv."""
from __future__ import annotations

import csv
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"


def _num(v: str):
    if v is None or v == "":
        return None
    try:
        return float(v)
    except ValueError:
        return v


def table(name: str) -> list[dict]:
    """Rows of data/<name>.csv with numeric fields converted to float."""
    with open(DATA / f"{name}.csv", newline="", encoding="utf-8") as f:
        return [{k: _num(v) for k, v in row.items()} for row in csv.DictReader(f)]
