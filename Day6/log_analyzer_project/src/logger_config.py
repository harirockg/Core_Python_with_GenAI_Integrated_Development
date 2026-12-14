"""
logger_config.py
Configures structured application audit logging in local IST (Asia/Kolkata) timezone.
Overwrites previous execution logs on every new run so only current session logs remain.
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
    """Initialize LogAnalyzerApp logger in overwrite mode ('w') with IST timestamps."""
    log_path = Path(log_file_path)
    log_path.parent.mkdir(parents=True, exist_ok=True)

    formatter = ISTFormatter(
        "%(asctime)s | %(levelname)-8s | %(name)s | %(funcName)s:%(lineno)d - %(message)s"
    )

    # Clear old handlers and open with mode="w" so previous run logs are wiped clean
    for logger_name in ("LogAnalyzerApp", ""):
        target_logger = logging.getLogger(logger_name)
        target_logger.setLevel(logging.INFO)
        if target_logger.handlers:
            for handler in target_logger.handlers:
                handler.close()
            target_logger.handlers.clear()

        file_handler = logging.FileHandler(log_path, mode="w", encoding="utf-8")
        file_handler.setFormatter(formatter)
        target_logger.addHandler(file_handler)

    app_logger = logging.getLogger("LogAnalyzerApp")
    app_logger.propagate = False
    return app_logger