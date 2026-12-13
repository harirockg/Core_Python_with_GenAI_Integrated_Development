"""
test_log_analyzer.py (Participant 2)
Automated unit and integration tests for parser and analyzer modules.
"""

import tempfile
import types
import unittest
from pathlib import Path

from src.analyzer import LogAnalyzer
from src.parser import (
    LogParseError,
    classify_event,
    normalize_message,
    parse_log_iterator,
    parse_log_line,
    stream_log_lines,
)


class TestLogFileAnalyzer(unittest.TestCase):
    def setUp(self) -> None:
        self.sample_logs = [
            "2026-12-13 10:00:01,100 [INFO] auth.service - User login succeeded for user_id=101\n",
            "2026-12-13 10:01:02,200 [WARNING] cache.redis - Cache miss ratio exceeded 35% on node=redis-01\n",
            "2026-12-13 10:02:03,300 [ERROR] db.connector - ConnectionTimeoutError: Timeout after 5000ms\n",
            "2026-12-13 10:03:04,400 [ERROR] db.connector - ConnectionTimeoutError: Timeout after 3000ms\n",
            "CORRUPTED LINE WITHOUT FORMAT\n",
            "2026-12-13 10:04:05,500 [ERROR] payment.gateway - PaymentDeclined: tx_5541 failed\n",
        ]
        self.temp_dir = tempfile.TemporaryDirectory()
        self.log_path = Path(self.temp_dir.name) / "test.log"
        self.log_path.write_text("".join(self.sample_logs), encoding="utf-8")

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_stream_log_lines_returns_generator(self) -> None:
        gen = stream_log_lines(str(self.log_path))
        self.assertIsInstance(gen, types.GeneratorType)

    def test_parse_valid_line(self) -> None:
        line = "2026-12-13 10:02:03,300 [ERROR] db.connector - ConnectionTimeoutError: Timeout after 5000ms"
        parsed = parse_log_line(line, 1)
        self.assertEqual(parsed["level"], "ERROR")
        self.assertEqual(parsed["module"], "db.connector")
        self.assertEqual(parsed["category"], "Database & Persistence")

    def test_parse_malformed_line_raises_error(self) -> None:
        with self.assertRaises(LogParseError):
            parse_log_line("INVALID RAW LOG TEXT", 99)

    def test_normalize_message_groups_dynamic_values(self) -> None:
        msg1 = normalize_message("Timeout after 5000ms for user_id=101")
        msg2 = normalize_message("Timeout after 3000ms for user_id=999")
        self.assertEqual(msg1, msg2)
        self.assertEqual(msg1, "Timeout after <N>ms for user_id=<ID>")

    def test_classify_event(self) -> None:
        self.assertEqual(
            classify_event("ERROR", "auth.service", "Token invalid"),
            "Security & Authentication",
        )
        self.assertEqual(
            classify_event("ERROR", "network.router", "Packet drop"),
            "Network & Connectivity",
        )

    def test_end_to_end_analysis_and_reports(self) -> None:
        analyzer = LogAnalyzer(top_n=3)
        stream = parse_log_iterator(str(self.log_path), stats=analyzer.stream_stats)
        analyzer.process_stream(stream)

        self.assertEqual(analyzer.stream_stats["total_lines"], 6)
        self.assertEqual(analyzer.stream_stats["parsed_lines"], 5)
        self.assertEqual(analyzer.stream_stats["malformed_lines"], 1)

        self.assertEqual(analyzer.level_counts["INFO"], 1)
        self.assertEqual(analyzer.level_counts["WARNING"], 1)
        self.assertEqual(analyzer.level_counts["ERROR"], 3)

        top_errors = analyzer.get_top_errors()
        self.assertEqual(top_errors[0]["module"], "db.connector")
        self.assertEqual(top_errors[0]["occurrences"], 2)

        txt_out = Path(self.temp_dir.name) / "report.txt"
        csv_out = Path(self.temp_dir.name) / "report.csv"
        analyzer.export_text_report(str(self.log_path), str(txt_out))
        analyzer.export_csv_report(str(csv_out))

        self.assertTrue(txt_out.exists())
        self.assertTrue(csv_out.exists())

    def test_missing_file_raises_file_not_found(self) -> None:
        with self.assertRaises(FileNotFoundError):
            list(parse_log_iterator("non_existent_file.log"))


if __name__ == "__main__":
    unittest.main()