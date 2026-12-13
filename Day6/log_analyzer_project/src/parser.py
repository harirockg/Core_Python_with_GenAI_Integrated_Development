"""
parser.py (Participant 1)
Handles memory-efficient log file iteration, regex parsing, normalization, and event classification.
"""

import logging
import re
from pathlib import Path
from typing import Dict, Iterator, Optional

logger = logging.getLogger("LogAnalyzerApp")

# Expected format: 2026-12-13 08:03:10,005 [ERROR] db.connector - ConnectionTimeoutError: ...
LOG_PATTERN = re.compile(
    r"^(?P<timestamp>\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}:\d{2}(?:,\d{3})?)\s+"
    r"\[(?P<level>INFO|WARNING|ERROR|CRITICAL|DEBUG)\]\s+"
    r"(?P<module>[\w.\-]+)\s+-\s+"
    r"(?P<message>.+)$"
)

# Regex patterns to normalize variable tokens (IDs, numbers) for recurring error grouping
NORMALIZATION_RULES = [
    (re.compile(r"\btx_\d+\b"), "tx_<ID>"),
    (re.compile(r"\b(user_id|session_id|batch_id)=\d+\b"), r"\1=<ID>"),
    (re.compile(r"\b\d+ms\b"), "<N>ms"),
    (re.compile(r"\b\d+%\b"), "<N>%"),
]


class LogParseError(Exception):
    """Custom exception raised when a log line cannot be parsed."""


def stream_log_lines(file_path: str) -> Iterator[tuple[int, str]]:
    """
    Generator that yields (line_number, raw_line) lazily from a log file.
    Avoids loading the entire file into memory.
    """
    path = Path(file_path)
    if not path.exists():
        logger.error("Input log file not found: %s", file_path)
        raise FileNotFoundError(f"Log file does not exist: {file_path}")

    if not path.is_file():
        logger.error("Provided path is not a file: %s", file_path)
        raise ValueError(f"Expected a file path, got directory/other: {file_path}")

    logger.info("Opening log file stream: %s", file_path)
    with path.open("r", encoding="utf-8", errors="replace") as file_obj:
        for line_num, line in enumerate(file_obj, start=1):
            stripped = line.strip()
            if stripped:
                yield line_num, stripped


def normalize_message(message: str) -> str:
    """
    Replaces dynamic identifiers (transaction IDs, session IDs, latencies) with placeholders
    so identical root-cause errors group together accurately.
    """
    normalized = message
    for pattern, replacement in NORMALIZATION_RULES:
        normalized = pattern.sub(replacement, normalized)
    return normalized


def classify_event(level: str, module: str, message: str) -> str:
    """
    Classifies a parsed log event into an operational category based on level, module, and keywords.
    """
    msg_lower = message.lower()
    mod_lower = module.lower()

    if "db" in mod_lower or "sql" in msg_lower or "connection" in msg_lower:
        return "Database & Persistence"
    if "auth" in mod_lower or "token" in msg_lower or "login" in msg_lower:
        return "Security & Authentication"
    if "payment" in mod_lower or "transaction" in msg_lower:
        return "Payment Processing"
    if "network" in mod_lower or "packet" in msg_lower or "timeout" in msg_lower:
        return "Network & Connectivity"
    if "cache" in mod_lower or "disk" in mod_lower or "memory" in msg_lower:
        return "Infrastructure & Resources"
    if level in ("ERROR", "CRITICAL"):
        return "General Application Error"
    return "General Operations"


def parse_log_line(line: str, line_num: int) -> Dict[str, str]:
    """
    Parses a single log line using regex and returns a structured dictionary.
    Raises LogParseError if the line does not match the expected schema.
    """
    match = LOG_PATTERN.match(line)
    if not match:
        raise LogParseError(f"Line {line_num} does not match expected log format: {line[:80]}")

    data = match.groupdict()
    normalized_msg = normalize_message(data["message"])
    category = classify_event(data["level"], data["module"], data["message"])

    return {
        "line_number": str(line_num),
        "timestamp": data["timestamp"],
        "level": data["level"],
        "module": data["module"],
        "message": data["message"],
        "normalized_message": normalized_msg,
        "category": category,
    }


def parse_log_iterator(file_path: str, stats: Optional[Dict[str, int]] = None) -> Iterator[Dict[str, str]]:
    """
    End-to-end iterator pipeline: streams lines, parses valid entries, logs & skips malformed lines.
    Updates optional `stats` dictionary in-place with line processing counts.
    """
    if stats is not None:
        stats.setdefault("total_lines", 0)
        stats.setdefault("parsed_lines", 0)
        stats.setdefault("malformed_lines", 0)

    for line_num, raw_line in stream_log_lines(file_path):
        if stats is not None:
            stats["total_lines"] += 1
        try:
            parsed_entry = parse_log_line(raw_line, line_num)
            if stats is not None:
                stats["parsed_lines"] += 1
            yield parsed_entry
        except LogParseError as exc:
            if stats is not None:
                stats["malformed_lines"] += 1
            logger.warning("Skipped malformed log entry at line %d: %s", line_num, exc)