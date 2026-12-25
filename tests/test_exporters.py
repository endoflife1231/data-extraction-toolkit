import csv
import json

import pytest

from data_extraction_toolkit.exporters import ExportError, export_records


def test_export_json_roundtrip(tmp_path):
    records = [{"name": "Товар", "price": "€18,00"}]
    path = export_records(records, tmp_path / "out.json")

    assert json.loads(path.read_text(encoding="utf-8")) == records


def test_export_csv_writes_header_and_rows(tmp_path):
    records = [{"a": "1", "b": "2"}, {"a": "3", "b": "4"}]
    path = export_records(records, tmp_path / "out.csv")

    with path.open(encoding="utf-8-sig", newline="") as file:
        rows = list(csv.DictReader(file))
    assert rows == records


def test_export_csv_handles_heterogeneous_keys(tmp_path):
    # Regression: previously fieldnames were taken from the first record only,
    # so a later record with an extra key raised ValueError.
    records = [{"a": "1"}, {"a": "2", "b": "3"}]
    path = export_records(records, tmp_path / "out.csv")

    with path.open(encoding="utf-8-sig", newline="") as file:
        rows = list(csv.DictReader(file))
    assert rows == [{"a": "1", "b": ""}, {"a": "2", "b": "3"}]


def test_export_csv_empty_records(tmp_path):
    path = export_records([], tmp_path / "out.csv")
    assert path.exists()
    assert path.read_bytes() == b""


def test_export_rejects_unknown_suffix(tmp_path):
    with pytest.raises(ExportError):
        export_records([{"a": "1"}], tmp_path / "out.xlsx")


def test_export_creates_parent_directories(tmp_path):
    path = export_records([{"a": "1"}], tmp_path / "nested" / "dir" / "out.json")
    assert path.exists()
