"""Export extracted records to CSV or JSON."""

from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any


class ExportError(ValueError):
    """Raised for unsupported output formats."""


def export_records(records: list[dict[str, Any]], output_path: str | Path) -> Path:
    """Write records to a .csv or .json file and return its path."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    suffix = path.suffix.lower()

    if suffix == ".json":
        path.write_text(
            json.dumps(records, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
    elif suffix == ".csv":
        # Collect keys across all records (insertion order) so rows with extra
        # or missing fields do not crash the export.
        fieldnames: list[str] = []
        for record in records:
            for key in record:
                if key not in fieldnames:
                    fieldnames.append(key)
        with path.open("w", newline="", encoding="utf-8-sig") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames, restval="")
            if fieldnames:
                writer.writeheader()
                writer.writerows(records)
    else:
        raise ExportError("Unsupported output format. Use .csv or .json.")

    return path
