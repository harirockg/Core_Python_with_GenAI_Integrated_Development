# Log File Analyzer & Error Monitoring Tool

A modular Python CLI utility that streams application log files using iterators, extracts structured fields via regex, classifies operational events, aggregates severity and error frequencies with `collections.Counter`, and exports text and CSV operational reports.

## Team Allocation
- **Participant 1 (`src/parser.py`)**: Generator-based file streaming, regex log extraction, message normalization, and event classification.
- **Participant 2 (`src/analyzer.py`, `src/logger_config.py`, `tests/`)**: `Counter`-based frequency analysis, top recurring error ranking, TXT/CSV report generation, operational logging, and unit testing.

## 👥 Team Allocation

| Participant | Contribution |
|---|---|
| **Ashutosh Kumar Singh** | `parser.py`,`analyzer.py` – Log streaming, regex parsing, data normalization, event classification, error detection & severity analysis. |
| **Harivansh Chauhan** | `logger_config.py`, `tests/` – Logging configuration, log management, report generation, unit testing, output validation & error handling. |

## 🚀 Live Interactive Web Dashboard

<p align="left">
  <a href="https://corepythonwithgenaiintegrateddevelopment-m8xt9sv6emubvpjhqk9ej.streamlit.app/" target="_blank">
    <img src="https://img.shields.io/badge/🚀_OPEN_LIVE_STREAMLIT_DASHBOARD-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Open Live Streamlit Dashboard" height="48" />
  </a>
</p>

> **Try it directly in your browser (No installation required):** Upload any `.log` or `.txt` file, filter by custom day windows (`7`, `10`, `15`, or `All Days`), inspect recurring errors, and download `.txt` / `.csv` reports in one click.

Team Members:-
1)Harivansh Chauhan
2)Ashutosh Kumar Singh


## Project Structure
```text
log_analyzer_project/
├── data/
│   └── app_sample.log          # Sample input log file (INFO, WARNING, ERROR + malformed lines)
├── src/
│   ├── __init__.py             # Marks src as a Python package
│   ├── parser.py               # [Participant 1] Iterator file reader, regex parser, event classifier
│   ├── analyzer.py             # [Participant 2] Counter-based analysis, CSV/Text report generators
│   └── logger_config.py        # [Participant 2] Application logging setup (audit trail)
├── tests/
│   ├── __init__.py
│   └── test_log_analyzer.py    # [Participant 2] Unit & edge-case tests
├── output/                     # Auto-generated reports & tool logs appear here
├── main.py                     # CLI entry point integrating Participant 1 & 2 modules
└── README.md                   # Architecture & demo documentation


## Usage
```bash
# Run with default sample log
python3 main.py

# Run with custom log file and top-N threshold
python3 main.py --input data/app_sample.log --top-n 5

# Run automated test suite
python3 -m unittest discover -s tests -v



# 1. Full 30-day report (default)
python3 main.py

# 2. "Show the last 7 days"
python3 main.py --days 7

# 3. "Show the last 10 days"
python3 main.py --days 10

# 4. Run automated unit tests to verify functionality
python3 -m unittest discover -s tests -v
