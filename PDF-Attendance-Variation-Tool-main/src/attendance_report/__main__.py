from __future__ import annotations

import argparse
import sys


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Process an attendance report PDF and emit a variation PDF.")
    p.add_argument("input", help="Path to input PDF file")
    p.add_argument("output", nargs="?", default="output.pdf", help="Path to output PDF file")
    return p


def main(argv: list[str] | None = None) -> int:
    argv = argv if argv is not None else sys.argv[1:]
    parser = _build_parser()
    args = parser.parse_args(argv)

    try:
        from src.attendance_report.services.report_processing_service import ReportProcessingService
    except Exception as exc:
        print("Failed to import processing service; ensure the package is installed and optional dependencies are available.", file=sys.stderr)
        raise

    svc = ReportProcessingService()
    try:
        result = svc.process(args.input, args.output)
        print(f"Processed: {result.input_path} -> {result.output_path}")
        return 0
    except Exception as exc:
        print("Processing failed:", exc, file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
