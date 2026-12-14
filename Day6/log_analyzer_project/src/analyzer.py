# """
# analyzer.py (Participant 2)
# Performs Counter-based log aggregation, top recurring error identification,
# and exports operational summaries to console, text report, and CSV report.
# """

# import csv
# import logging
# from collections import Counter
# from datetime import datetime
# from pathlib import Path
# from typing import Any, Dict, Iterable, List, Tuple

# logger = logging.getLogger("LogAnalyzerApp")


# class LogAnalyzer:
#     """Aggregates parsed log entries and generates operational reports."""

#     def __init__(self, top_n: int = 5) -> None:
#         self.top_n = top_n
#         self.level_counts: Counter[str] = Counter()
#         self.module_counts: Counter[str] = Counter()
#         self.category_counts: Counter[str] = Counter()
#         self.error_frequency: Counter[Tuple[str, str]] = Counter()  # (module, normalized_message)
#         self.warning_frequency: Counter[Tuple[str, str]] = Counter()
#         self.first_timestamp: str = "N/A"
#         self.last_timestamp: str = "N/A"
#         self.stream_stats: Dict[str, int] = {
#             "total_lines": 0,
#             "parsed_lines": 0,
#             "malformed_lines": 0,
#         }

#     def process_stream(self, parsed_entries: Iterable[Dict[str, str]]) -> None:
#         """Consumes an iterator of parsed log dictionaries and updates Counters."""
#         logger.info("Starting Counter-based log stream aggregation...")
#         for entry in parsed_entries:
#             ts = entry["timestamp"]
#             if self.first_timestamp == "N/A":
#                 self.first_timestamp = ts
#             self.last_timestamp = ts

#             level = entry["level"]
#             module = entry["module"]
#             category = entry["category"]
#             norm_msg = entry["normalized_message"]

#             self.level_counts[level] += 1
#             self.module_counts[module] += 1
#             self.category_counts[category] += 1

#             if level in ("ERROR", "CRITICAL"):
#                 self.error_frequency[(module, norm_msg)] += 1
#             elif level == "WARNING":
#                 self.warning_frequency[(module, norm_msg)] += 1

#         logger.info(
#             "Aggregation complete. Parsed=%d, Malformed=%d, Errors=%d, Warnings=%d",
#             self.stream_stats["parsed_lines"],
#             self.stream_stats["malformed_lines"],
#             self.level_counts["ERROR"] + self.level_counts["CRITICAL"],
#             self.level_counts["WARNING"],
#         )

#     def get_top_errors(self) -> List[Dict[str, Any]]:
#         """Returns the top N most frequent recurring errors."""
#         top_list = []
#         for rank, ((module, message), count) in enumerate(
#             self.error_frequency.most_common(self.top_n), start=1
#         ):
#             top_list.append(
#                 {
#                     "rank": rank,
#                     "module": module,
#                     "error_pattern": message,
#                     "occurrences": count,
#                 }
#             )
#         return top_list

#     def build_text_summary(self, source_file: str) -> str:
#         """Formats a clean, human-readable operational summary report."""
#         generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#         total_errors = self.level_counts["ERROR"] + self.level_counts["CRITICAL"]
#         total_warnings = self.level_counts["WARNING"]
#         total_info = self.level_counts["INFO"]

#         lines = [
#             "=" * 72,
#             "OPERATIONAL LOG ANALYSIS & ERROR MONITORING REPORT",
#             "=" * 72,
#             f"Source Log File   : {source_file}",
#             f"Report Generated  : {generated_at}",
#             f"Log Time Window   : {self.first_timestamp}  -->  {self.last_timestamp}",
#             "-" * 72,
#             "1. FILE PROCESSING & SEVERITY OVERVIEW",
#             "-" * 72,
#             f"  Total Non-Empty Lines : {self.stream_stats['total_lines']}",
#             f"  Successfully Parsed   : {self.stream_stats['parsed_lines']}",
#             f"  Malformed / Skipped   : {self.stream_stats['malformed_lines']}",
#             "",
#             f"  INFO Entries          : {total_info}",
#             f"  WARNING Entries       : {total_warnings}",
#             f"  ERROR/CRITICAL        : {total_errors}",
#             "-" * 72,
#             "2. EVENT CLASSIFICATION BREAKDOWN",
#             "-" * 72,
#         ]

#         if self.category_counts:
#             for category, count in self.category_counts.most_common():
#                 lines.append(f"  {category:<30} : {count}")
#         else:
#             lines.append("  No categorized events recorded.")

#         lines.extend(
#             [
#                 "-" * 72,
#                 f"3. TOP {self.top_n} RECURRING ERRORS",
#                 "-" * 72,
#             ]
#         )

#         top_errors = self.get_top_errors()
#         if top_errors:
#             for item in top_errors:
#                 lines.append(
#                     f"  #{item['rank']} [{item['occurrences']}x] ({item['module']}) -> {item['error_pattern']}"
#                 )
#         else:
#             lines.append("  No ERROR entries detected.")

#         lines.extend(
#             [
#                 "-" * 72,
#                 "4. ACTIVE MODULES BY LOG VOLUME",
#                 "-" * 72,
#             ]
#         )
#         for module, count in self.module_counts.most_common():
#             lines.append(f"  {module:<30} : {count}")

#         lines.append("=" * 72)
#         return "\n".join(lines)

#     def export_text_report(self, source_file: str, output_path: str) -> Path:
#         """Writes the operational text summary to disk."""
#         path = Path(output_path)
#         path.parent.mkdir(parents=True, exist_ok=True)
#         report_content = self.build_text_summary(source_file)
#         path.write_text(report_content, encoding="utf-8")
#         logger.info("Text report saved to: %s", path)
#         return path

#     def export_csv_report(self, output_path: str) -> Path:
#         """Exports structured analysis metrics and top recurring errors to CSV."""
#         path = Path(output_path)
#         path.parent.mkdir(parents=True, exist_ok=True)

#         with path.open("w", newline="", encoding="utf-8") as csv_file:
#             writer = csv.writer(csv_file)
#             writer.writerow(["Section", "Key / Module", "Detail / Error Pattern", "Count"])

#             # Severity metrics
#             for level, count in self.level_counts.most_common():
#                 writer.writerow(["Severity Count", level, "Log severity total", count])

#             # Category metrics
#             for category, count in self.category_counts.most_common():
#                 writer.writerow(["Event Category", category, "Classified event volume", count])

#             # Top recurring errors
#             for item in self.get_top_errors():
#                 writer.writerow(
#                     [
#                         f"Top Error #{item['rank']}",
#                         item["module"],
#                         item["error_pattern"],
#                         item["occurrences"],
#                     ]
#                 )

#         logger.info("CSV report saved to: %s", path)
#         return path




"""
analyzer.py
Core analytics, root-cause error normalization, and report generation module
for the Log File Analyzer & Error Monitoring Tool.
"""

from collections import Counter
import csv
from datetime import datetime
from pathlib import Path
import re
from typing import Any, Dict, Iterable, List, Tuple
from zoneinfo import ZoneInfo

IST_TZ = ZoneInfo("Asia/Kolkata")


class LogAnalyzer:
    """Aggregates log stream metrics, clusters recurring errors, and exports reports."""

    # Patterns to normalize dynamic runtime tokens so identical root causes group together
    _NORMALIZATION_RULES: List[Tuple[re.Pattern[str], str]] = [
        (
            re.compile(
                r"\b[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\b"
            ),
            "<UUID>",
        ),
        (re.compile(r"\b\d{1,3}(?:\.\d{1,3}){3}(?::\d+)?\b"), "<IP>"),
        (
            re.compile(
                r"\b(session_id|user_id|tx|transaction_id|request_id|req_id|order_id)=[A-Za-z0-9_-]+\b",
                re.IGNORECASE,
            ),
            r"\1=<ID>",
        ),
        (re.compile(r"\b(?:sess|tx|req|usr)_[A-Za-z0-9]+\b", re.IGNORECASE), "<ID>"),
        (re.compile(r"\b\d+(?:\.\d+)?\s*(?:ms|s|sec|seconds|KB|MB|GB|%)\b", re.IGNORECASE), "<NUM>"),
        (re.compile(r"\b\d+\b"), "<N>"),
    ]

    def __init__(self, top_n: int = 5) -> None:
        self.top_n = top_n
        self.stream_stats: Dict[str, int] = {
            "total_lines": 0,
            "parsed_lines": 0,
            "malformed_lines": 0,
        }
        self.level_counts: Counter[str] = Counter()
        self.module_counts: Counter[str] = Counter()
        self.category_counts: Counter[str] = Counter()
        self.error_patterns: Counter[Tuple[str, str]] = Counter()
        self.timestamps: List[str] = []

    @classmethod
    def normalize_message(cls, message: str) -> str:
        """Mask dynamic IDs, numbers, and IPs to extract a clean root-cause signature."""
        normalized = message.strip()
        for pattern, replacement in cls._NORMALIZATION_RULES:
            normalized = pattern.sub(replacement, normalized)
        return normalized

    @staticmethod
    def classify_domain(module: str, message: str) -> str:
        """Map a log entry to a high-level operational domain."""
        text = f"{module} {message}".lower()
        if any(k in text for k in ("db", "sql", "database", "query", "connection")):
            return "Database & Storage"
        if any(k in text for k in ("auth", "jwt", "token", "login", "password", "permission")):
            return "Authentication & Security"
        if any(k in text for k in ("payment", "tx", "checkout", "billing", "transaction")):
            return "Payments & Transactions"
        if any(k in text for k in ("network", "router", "packet", "dns", "socket", "timeout")):
            return "Network & Connectivity"
        if any(k in text for k in ("cache", "redis", "memory", "disk", "cpu", "queue", "worker")):
            return "Infrastructure & Workers"
        return "Application & API"

    def process_stream(self, records: Iterable[Dict[str, str]]) -> None:
        """Consume parsed log records lazily and update all analytical counters."""
        for rec in records:
            timestamp = rec.get("timestamp", "").strip()
            level = rec.get("level", "INFO").strip().upper()
            module = rec.get("module", "unknown").strip()
            message = rec.get("message", "").strip()

            if timestamp:
                self.timestamps.append(timestamp)

            self.level_counts[level] += 1
            self.module_counts[module] += 1

            domain = self.classify_domain(module, message)
            self.category_counts[domain] += 1

            if level in {"ERROR", "CRITICAL"}:
                signature = self.normalize_message(message)
                self.error_patterns[(module, signature)] += 1

    def get_top_errors(self) -> List[Dict[str, Any]]:
        """Return the Top-N recurring ERROR/CRITICAL root-cause patterns."""
        results: List[Dict[str, Any]] = []
        for (module, pattern), count in self.error_patterns.most_common(self.top_n):
            results.append(
                {
                    "module": module,
                    "message": pattern,
                    "count": count,
                }
            )
        return results

    def build_text_summary(self, source_name: str) -> str:
        """Generate a formatted executive text summary with IST generation timestamp."""
        generated_ist = datetime.now(IST_TZ).strftime("%Y-%m-%d %H:%M:%S IST")
        total_valid = sum(self.level_counts.values())
        error_total = self.level_counts.get("ERROR", 0) + self.level_counts.get("CRITICAL", 0)
        error_rate = round((error_total / total_valid) * 100, 2) if total_valid else 0.0

        time_range = (
            f"{min(self.timestamps)}  -->  {max(self.timestamps)}"
            if self.timestamps
            else "N/A"
        )

        lines = [
            "=" * 74,
            "LOG FILE ANALYZER & ERROR MONITORING REPORT",
            "=" * 74,
            f"Generated At (IST) : {generated_ist}",
            f"Log Source         : {source_name}",
            f"Log Time Span      : {time_range}",
            "-" * 74,
            "1. STREAM & SEVERITY METRICS",
            f"   • Total Lines Read      : {self.stream_stats.get('total_lines', total_valid)}",
            f"   • Valid Parsed Entries  : {total_valid}",
            f"   • Malformed Skipped     : {self.stream_stats.get('malformed_lines', 0)}",
            f"   • INFO                  : {self.level_counts.get('INFO', 0)}",
            f"   • WARNING               : {self.level_counts.get('WARNING', 0)}",
            f"   • ERROR                 : {self.level_counts.get('ERROR', 0)}",
            f"   • CRITICAL              : {self.level_counts.get('CRITICAL', 0)}",
            f"   • Failure Rate          : {error_rate}%",
            "-" * 74,
            f"2. TOP {self.top_n} RECURRING ERROR PATTERNS",
        ]

        top_errors = self.get_top_errors()
        if top_errors:
            for rank, err in enumerate(top_errors, start=1):
                lines.append(
                    f"   #{rank} [{err['count']}x] ({err['module']}) -> {err['message']}"
                )
        else:
            lines.append("   No ERROR or CRITICAL entries detected in the selected window.")

        lines.append("-" * 74)
        lines.append("3. OPERATIONAL DOMAIN BREAKDOWN")
        if self.category_counts:
            for domain, cnt in self.category_counts.most_common():
                lines.append(f"   • {domain:<28}: {cnt}")
        else:
            lines.append("   No operational domain activity recorded.")

        lines.append("=" * 74)
        return "\n".join(lines)

    def export_text_report(self, source_name: str, output_path: str) -> str:
        """Write the executive text report to disk and return the file path."""
        out_file = Path(output_path)
        out_file.parent.mkdir(parents=True, exist_ok=True)
        summary = self.build_text_summary(source_name)
        out_file.write_text(summary, encoding="utf-8")
        return str(out_file)

    def export_csv_report(self, output_path: str) -> str:
        """Export Top-N recurring errors as a structured CSV dataset."""
        out_file = Path(output_path)
        out_file.parent.mkdir(parents=True, exist_ok=True)
        generated_ist = datetime.now(IST_TZ).strftime("%Y-%m-%d %H:%M:%S IST")

        with out_file.open("w", newline="", encoding="utf-8") as csv_file:
            writer = csv.writer(csv_file)
            writer.writerow(
                [
                    "Rank",
                    "Occurrences",
                    "Module",
                    "Normalized_Error_Pattern",
                    "Generated_At_IST",
                ]
            )
            for rank, err in enumerate(self.get_top_errors(), start=1):
                writer.writerow(
                    [
                        rank,
                        err["count"],
                        err["module"],
                        err["message"],
                        generated_ist,
                    ]
                )

        return str(out_file)