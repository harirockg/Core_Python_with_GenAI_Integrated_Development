# """
# main.py
# Entry point for the Log File Analyzer & Error Monitoring Tool.
# """

# import argparse
# import sys
# from src.analyzer import LogAnalyzer
# from src.logger_config import setup_app_logger
# from src.parser import parse_log_iterator


# def parse_cli_args() -> argparse.Namespace:
#     parser = argparse.ArgumentParser(
#         description="Log File Analyzer & Error Monitoring Tool"
#     )
#     parser.add_argument(
#         "-i",
#         "--input",
#         default="data/app_sample.log",
#         help="Path to the input .log file (default: data/app_sample.log)",
#     )
#     parser.add_argument(
#         "-t",
#         "--txt-out",
#         default="output/analysis_report.txt",
#         help="Path to output text summary report (default: output/analysis_report.txt)",
#     )
#     parser.add_argument(
#         "-c",
#         "--csv-out",
#         default="output/analysis_report.csv",
#         help="Path to output CSV analysis report (default: output/analysis_report.csv)",
#     )
#     parser.add_argument(
#         "-n",
#         "--top-n",
#         type=int,
#         default=5,
#         help="Number of top recurring errors to display (default: 5)",
#     )
#     return parser.parse_args()


# def main() -> int:
#     logger = setup_app_logger("output/tool_execution.log")
#     args = parse_cli_args()
#     logger.info("Application started with input=%s, top_n=%d", args.input, args.top_n)

#     try:
#         analyzer = LogAnalyzer(top_n=args.top_n)
#         # Stream log entries lazily via iterator (Participant 1)
#         log_stream = parse_log_iterator(args.input, stats=analyzer.stream_stats)
#         # Aggregate and analyze via Counter (Participant 2)
#         analyzer.process_stream(log_stream)

#         # Print console summary
#         summary_text = analyzer.build_text_summary(args.input)
#         print(summary_text)

#         # Export deliverables
#         txt_path = analyzer.export_text_report(args.input, args.txt_out)
#         csv_path = analyzer.export_csv_report(args.csv_out)

#         print(f"\n[OK] Text Report Saved : {txt_path}")
#         print(f"[OK] CSV Report Saved  : {csv_path}")
#         print("[OK] Tool Audit Log    : output/tool_execution.log")
#         logger.info("Application completed successfully.")
#         return 0

#     except FileNotFoundError as exc:
#         logger.critical("File not found: %s", exc)
#         print(f"[ERROR] {exc}", file=sys.stderr)
#         return 1
#     except Exception as exc:
#         logger.exception("Unexpected failure during log analysis: %s", exc)
#         print(f"[CRITICAL] Unexpected error: {exc}", file=sys.stderr)
#         return 2


# if __name__ == "__main__":

#     sys.exit(main())


"""
main.py
Entry point for the Log File Analyzer & Error Monitoring Tool.
"""

import argparse
from datetime import datetime, timedelta
import sys
from typing import Dict, Iterable, Iterator
from src.analyzer import LogAnalyzer
from src.logger_config import setup_app_logger
from src.parser import parse_log_iterator


def parse_cli_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Log File Analyzer & Error Monitoring Tool"
    )
    parser.add_argument(
        "-i",
        "--input",
        default="data/app_sample.log",
        help="Path to the input .log file (default: data/app_sample.log)",
    )
    parser.add_argument(
        "-t",
        "--txt-out",
        default="output/analysis_report.txt",
        help="Path to output text summary report (default: output/analysis_report.txt)",
    )
    parser.add_argument(
        "-c",
        "--csv-out",
        default="output/analysis_report.csv",
        help="Path to output CSV analysis report (default: output/analysis_report.csv)",
    )
    parser.add_argument(
        "-n",
        "--top-n",
        type=int,
        default=5,
        help="Number of top recurring errors to display (default: 5)",
    )
    parser.add_argument(
        "-d",
        "--days",
        type=int,
        default=None,
        help="Filter logs to the last N days (e.g., --days 7 or --days 10)",
    )
    return parser.parse_args()


def filter_last_n_days(
    records: Iterable[Dict[str, str]], days: int
) -> Iterator[Dict[str, str]]:
    """Filter parsed log records to the last N days relative to the latest log entry."""
    record_list = list(records)
    if not record_list:
        return iter(())

    latest_dt = max(
        datetime.strptime(rec["timestamp"][:19], "%Y-%m-%d %H:%M:%S")
        for rec in record_list
    )
    cutoff_dt = latest_dt - timedelta(days=days - 1)
    cutoff_date = cutoff_dt.date()

    return (
        rec
        for rec in record_list
        if datetime.strptime(rec["timestamp"][:19], "%Y-%m-%d %H:%M:%S").date()
        >= cutoff_date
    )


def main() -> int:
    logger = setup_app_logger("output/tool_execution.log")
    args = parse_cli_args()
    logger.info(
        "Application started with input=%s, top_n=%d, days=%s",
        args.input,
        args.top_n,
        args.days,
    )

    try:
        analyzer = LogAnalyzer(top_n=args.top_n)
        # Stream log entries lazily via iterator
        log_stream = parse_log_iterator(args.input, stats=analyzer.stream_stats)

        if args.days is not None:
            log_stream = filter_last_n_days(log_stream, args.days)

        # Aggregate and analyze via Counter
        analyzer.process_stream(log_stream)

        # Print console summary
        summary_text = analyzer.build_text_summary(args.input)
        print(summary_text)

        # Export deliverables
        txt_path = analyzer.export_text_report(args.input, args.txt_out)
        csv_path = analyzer.export_csv_report(args.csv_out)

        print(f"\n[OK] Text Report Saved : {txt_path}")
        print(f"[OK] CSV Report Saved  : {csv_path}")
        print("[OK] Tool Audit Log    : output/tool_execution.log")
        logger.info("Application completed successfully.")
        return 0

    except FileNotFoundError as exc:
        logger.critical("File not found: %s", exc)
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 1
    except Exception as exc:
        logger.exception("Unexpected failure during log analysis: %s", exc)
        print(f"[CRITICAL] Unexpected error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())