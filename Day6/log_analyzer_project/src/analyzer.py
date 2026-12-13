"""
analyzer.py (Participant 2)
Performs Counter-based log aggregation, top recurring error identification,
and exports operational summaries to console, text report, and CSV report.
"""

import csv
import logging
from collections import Counter
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Iterable, List, Tuple

logger = logging.getLogger("LogAnalyzerApp")


class LogAnalyzer:
    """Aggregates parsed log entries and generates operational reports."""

    def __init__(self, top_n: int = 5) -> None:
        self.top_n = top_n
        self.level_counts: Counter[str] = Counter()
        self.module_counts: Counter[str] = Counter()
        self.category_counts: Counter[str] = Counter()
        self.error_frequency: Counter[Tuple[str, str]] = Counter()  # (module, normalized_message)
        self.warning_frequency: Counter[Tuple[str, str]] = Counter()
        self.first_timestamp: str = "N/A"
        self.last_timestamp: str = "N/A"
        self.stream_stats: Dict[str, int] = {
            "total_lines": 0,
            "parsed_lines": 0,
            "malformed_lines": 0,
        }

    def process_stream(self, parsed_entries: Iterable[Dict[str, str]]) -> None:
        """Consumes an iterator of parsed log dictionaries and updates Counters."""
        logger.info("Starting Counter-based log stream aggregation...")
        for entry in parsed_entries:
            ts = entry["timestamp"]
            if self.first_timestamp == "N/A":
                self.first_timestamp = ts
            self.last_timestamp = ts

            level = entry["level"]
            module = entry["module"]
            category = entry["category"]
            norm_msg = entry["normalized_message"]

            self.level_counts[level] += 1
            self.module_counts[module] += 1
            self.category_counts[category] += 1

            if level in ("ERROR", "CRITICAL"):
                self.error_frequency[(module, norm_msg)] += 1
            elif level == "WARNING":
                self.warning_frequency[(module, norm_msg)] += 1

        logger.info(
            "Aggregation complete. Parsed=%d, Malformed=%d, Errors=%d, Warnings=%d",
            self.stream_stats["parsed_lines"],
            self.stream_stats["malformed_lines"],
            self.level_counts["ERROR"] + self.level_counts["CRITICAL"],
            self.level_counts["WARNING"],
        )

    def get_top_errors(self) -> List[Dict[str, Any]]:
        """Returns the top N most frequent recurring errors."""
        top_list = []
        for rank, ((module, message), count) in enumerate(
            self.error_frequency.most_common(self.top_n), start=1
        ):
            top_list.append(
                {
                    "rank": rank,
                    "module": module,
                    "error_pattern": message,
                    "occurrences": count,
                }
            )
        return top_list

    def build_text_summary(self, source_file: str) -> str:
        """Formats a clean, human-readable operational summary report."""
        generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        total_errors = self.level_counts["ERROR"] + self.level_counts["CRITICAL"]
        total_warnings = self.level_counts["WARNING"]
        total_info = self.level_counts["INFO"]

        lines = [
            "=" * 72,
            "OPERATIONAL LOG ANALYSIS & ERROR MONITORING REPORT",
            "=" * 72,
            f"Source Log File   : {source_file}",
            f"Report Generated  : {generated_at}",
            f"Log Time Window   : {self.first_timestamp}  -->  {self.last_timestamp}",
            "-" * 72,
            "1. FILE PROCESSING & SEVERITY OVERVIEW",
            "-" * 72,
            f"  Total Non-Empty Lines : {self.stream_stats['total_lines']}",
            f"  Successfully Parsed   : {self.stream_stats['parsed_lines']}",
            f"  Malformed / Skipped   : {self.stream_stats['malformed_lines']}",
            "",
            f"  INFO Entries          : {total_info}",
            f"  WARNING Entries       : {total_warnings}",
            f"  ERROR/CRITICAL        : {total_errors}",
            "-" * 72,
            "2. EVENT CLASSIFICATION BREAKDOWN",
            "-" * 72,
        ]

        if self.category_counts:
            for category, count in self.category_counts.most_common():
                lines.append(f"  {category:<30} : {count}")
        else:
            lines.append("  No categorized events recorded.")

        lines.extend(
            [
                "-" * 72,
                f"3. TOP {self.top_n} RECURRING ERRORS",
                "-" * 72,
            ]
        )

        top_errors = self.get_top_errors()
        if top_errors:
            for item in top_errors:
                lines.append(
                    f"  #{item['rank']} [{item['occurrences']}x] ({item['module']}) -> {item['error_pattern']}"
                )
        else:
            lines.append("  No ERROR entries detected.")

        lines.extend(
            [
                "-" * 72,
                "4. ACTIVE MODULES BY LOG VOLUME",
                "-" * 72,
            ]
        )
        for module, count in self.module_counts.most_common():
            lines.append(f"  {module:<30} : {count}")

        lines.append("=" * 72)
        return "\n".join(lines)

    def export_text_report(self, source_file: str, output_path: str) -> Path:
        """Writes the operational text summary to disk."""
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        report_content = self.build_text_summary(source_file)
        path.write_text(report_content, encoding="utf-8")
        logger.info("Text report saved to: %s", path)
        return path

    def export_csv_report(self, output_path: str) -> Path:
        """Exports structured analysis metrics and top recurring errors to CSV."""
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)

        with path.open("w", newline="", encoding="utf-8") as csv_file:
            writer = csv.writer(csv_file)
            writer.writerow(["Section", "Key / Module", "Detail / Error Pattern", "Count"])

            # Severity metrics
            for level, count in self.level_counts.most_common():
                writer.writerow(["Severity Count", level, "Log severity total", count])

            # Category metrics
            for category, count in self.category_counts.most_common():
                writer.writerow(["Event Category", category, "Classified event volume", count])

            # Top recurring errors
            for item in self.get_top_errors():
                writer.writerow(
                    [
                        f"Top Error #{item['rank']}",
                        item["module"],
                        item["error_pattern"],
                        item["occurrences"],
                    ]
                )

        logger.info("CSV report saved to: %s", path)
        return path