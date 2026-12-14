"""
logger_config.py
Configures structured application audit logging in local IST (Asia/Kolkata) timezone.
"""

from datetime import datetime
import logging
from pathlib import Path
from zoneinfo import ZoneInfo

LOCAL_TZ = ZoneInfo("Asia/Kolkata")


class ISTFormatter(logging.Formatter):
    """Custom log formatter that converts record timestamps to IST."""

    def formatTime(self, record: logging.LogRecord, datefmt: str | None = None) -> str:
        dt = datetime.fromtimestamp(record.created, tz=LOCAL_TZ)
        if datefmt:
            return dt.strftime(datefmt)
        return dt.strftime("%Y-%m-%d %H:%M:%S IST")


def setup_app_logger(log_file_path: str = "output/tool_execution.log") -> logging.Logger:
    """Initialize and return LogAnalyzerApp logger with IST timestamps."""
    log_path = Path(log_file_path)
    log_path.parent.mkdir(parents=True, exist_ok=True)

    formatter = ISTFormatter(
        "%(asctime)s | %(levelname)-8s | %(name)s | %(funcName)s:%(lineno)d - %(message)s"
    )

    # Configure both LogAnalyzerApp and root logger so all modules inherit IST time
    for logger_name in ("LogAnalyzerApp", ""):
        target_logger = logging.getLogger(logger_name)
        target_logger.setLevel(logging.INFO)
        if target_logger.handlers:
            target_logger.handlers.clear()

        file_handler = logging.FileHandler(log_path, encoding="utf-8")
        file_handler.setFormatter(formatter)
        target_logger.addHandler(file_handler)

    app_logger = logging.getLogger("LogAnalyzerApp")
    app_logger.propagate = False
    return app_logger