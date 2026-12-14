# Core Python with GenAI Integrated Development

This repository contains my practice exercises and capstone project built during the **Core Python with GenAI Integrated Development** training program at **Cisco**.

## Capstone Project: Log File Analyzer & Error Monitoring Tool
Located inside `Day6/log_analyzer_project/`, this utility automates application log monitoring and error analysis.

### What It Does & How It Works
- **Streams & Parses Logs:** Reads `.log` files line-by-line using Python generators (`yield`) and extracts timestamps, severity levels (`INFO`, `WARNING`, `ERROR`), modules, and messages via compiled regular expressions (`re`).
- **Normalizes & Classifies Events:** Replaces dynamic IDs (`tx_<ID>`, `session_id=<ID>`, `<N>ms`) so identical root-cause errors group together, and categorizes events by operational domain (Database, Security, Payment, Network, Infrastructure).
- **Analyzes & Exports Reports:** Uses `collections.Counter` to count severity levels and rank top recurring errors, printing a console summary and exporting structured `analysis_report.txt`, `analysis_report.csv`, and an internal `tool_execution.log` while safely skipping malformed lines.

## 👥 Team Allocation

| Participant | Contribution |
|---|---|
| **Ashutosh Kumar Singh** | `parser.py`,`analyzer.py` – Log streaming, regex parsing, data normalization, event classification, error detection & severity analysis. |
| **Harivansh Chauhan** | `logger_config.py`, `tests/` – Logging configuration, log management, report generation, unit testing, output validation & error handling. |

## 🚀 Live Interactive Web Dashboard!!

<p align="left">
  <a href="https://corepythonwithgenaiintegrateddevelopment-m8xt9sv6emubvpjhqk9ej.streamlit.app/" target="_blank">
    <img src="https://img.shields.io/badge/🚀_OPEN_LIVE_STREAMLIT_DASHBOARD-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Open Live Streamlit Dashboard" height="48" />
  </a>
</p>

> **Try it directly in your browser (No installation required):** Upload any `.log` or `.txt` file, filter by custom day windows (`7`, `10`, `15`, or `All Days`), inspect recurring errors, and download `.txt` / `.csv` reports in one click.

### Run the Project 
```bash
cd Day6/log_analyzer_project
python3 main.py
python3 -m unittest discover -s tests -v
