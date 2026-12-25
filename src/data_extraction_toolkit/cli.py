"""Command-line interface."""

from __future__ import annotations

import argparse
import sys

from data_extraction_toolkit.config import ConfigError, load_config
from data_extraction_toolkit.exporters import ExportError, export_records
from data_extraction_toolkit.extractor import ExtractionError, run_extraction


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="detk",
        description="Extract structured data from a publicly accessible web page.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    extract_parser = subparsers.add_parser("extract", help="Run an extraction job.")
    extract_parser.add_argument("--config", required=True, help="Path to a JSON job config.")
    extract_parser.add_argument("--output", required=True, help="Output .csv or .json path.")
    extract_parser.add_argument("--timeout", type=float, default=20.0, help="HTTP timeout in seconds.")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if args.command == "extract":
        try:
            config = load_config(args.config)
            records = run_extraction(config, timeout=args.timeout)
            output_path = export_records(records, args.output)
        except (ConfigError, ExtractionError, ExportError) as exc:
            print(f"Error: {exc}", file=sys.stderr)
            raise SystemExit(1) from exc

        print(f"Extracted {len(records)} record(s) -> {output_path}")


if __name__ == "__main__":
    main()
