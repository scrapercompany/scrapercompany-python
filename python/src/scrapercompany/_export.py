"""Zero-dependency CSV and JSONL export helpers for API result rows."""

from __future__ import annotations

import csv
import io
import json
from typing import Any, Iterable, List, Mapping, Optional, Sequence


def _stringify_cell(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (dict, list)):
        return json.dumps(value, ensure_ascii=False, separators=(",", ":"))
    return str(value)


def to_csv(
    rows: Iterable[Mapping[str, Any]],
    *,
    columns: Optional[Sequence[str]] = None,
) -> str:
    """Serialize an iterable of dict-like rows to RFC 4180 CSV text (zero extra deps).

    Nested dicts/lists are JSON-encoded; ``None`` becomes an empty cell. When ``columns``
    is omitted, columns are inferred as the insertion-ordered union of keys across all rows.
    """
    materialized: List[Mapping[str, Any]] = list(rows)
    if not materialized and not columns:
        return ""
    if columns is not None:
        fieldnames = list(columns)
    else:
        seen: dict[str, None] = {}
        for row in materialized:
            for key in row:
                seen[str(key)] = None
        fieldnames = list(seen.keys())
    if not fieldnames:
        return ""
    buf = io.StringIO()
    writer = csv.writer(buf, lineterminator="\n")
    writer.writerow(fieldnames)
    for row in materialized:
        writer.writerow([_stringify_cell(row.get(col)) for col in fieldnames])
    return buf.getvalue()


def to_jsonl(rows: Iterable[Any]) -> str:
    """Serialize an iterable of records to newline-delimited JSON (JSONL)."""
    lines = [json.dumps(row, ensure_ascii=False, separators=(",", ":")) for row in rows]
    return ("\n".join(lines) + "\n") if lines else ""


__all__ = ["to_csv", "to_jsonl"]
