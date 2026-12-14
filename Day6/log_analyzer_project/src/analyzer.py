"""
analyzer.py
Core analytics, root-cause error normalization, and report generation module
for the Log File Analyzer & Error Monitoring Tool.
"""

from collections import Counter
import csv
from datetime import datetime
import logging
from pathlib import Path
import re
from typing import Any, Dict, Iterable, List, Tuple
from zoneinfo import ZoneInfo

IST_TZ = ZoneInfo("Asia/Kolkata")
logger = logging.getLogger("LogAnalyzerApp")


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
        (
            re.compile(
                r"\b\d+(?:\.\d+)?\s*(?:ms|s|sec|seconds|KB|MB|GB|%)\b", re.IGNORECASE
            ),
            "<NUM>",
        ),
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
        if any(
            k in text
            for k in ("auth", "jwt", "token", "login", "password", "permission")
        ):
            return "Authentication & Security"
        if any(
            k in text for k in ("payment", "tx", "checkout", "billing", "transaction")
        ):
            return "Payments & Transactions"
        if any(
            k in text
            for k in ("network", "router", "packet", "dns", "socket", "timeout")
        ):
            return "Network & Connectivity"
        if any(
            k in text
            for k in ("cache", "redis", "memory", "disk", "cpu", "queue", "worker")
        ):
            return "Infrastructure & Workers"
        return "Application & API"

    def process_stream(self, records: Iterable[Dict[str, str]]) -> None:
        """Consume parsed log records lazily and update all analytical counters."""
        logger.info("Starting Counter-based log stream aggregation...")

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

        parsed_count = self.stream_stats.get(
            "parsed_lines", sum(self.level_counts.values())
        )
        malformed_count = self.stream_stats.get("malformed_lines", 0)
        error_total = self.level_counts.get("ERROR", 0) + self.level_counts.get(
            "CRITICAL", 0
        )
        warning_total = self.level_counts.get("WARNING", 0)

        logger.info(
            "Aggregation complete. Parsed=%d, Malformed=%d, Errors=%d, Warnings=%d",
            parsed_count,
            malformed_count,
            error_total,
            warning_total,
        )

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
        error_total = self.level_counts.get("ERROR", 0) + self.level_counts.get(
            "CRITICAL", 0
        )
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
            lines.append(
                "   No ERROR or CRITICAL entries detected in the selected window."
            )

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
        logger.info("Text report saved to: %s", output_path)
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

        logger.info("CSV report saved to: %s", output_path)
        return str(out_file)