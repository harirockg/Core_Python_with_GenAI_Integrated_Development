"""
streamlit_app.py
Interactive DevOps / NOC Web Dashboard for the Log File Analyzer & Error Monitoring Tool.
"""

from datetime import datetime, timedelta
from pathlib import Path
import tempfile
from typing import Dict, Iterable, Iterator
import streamlit as st

from src.analyzer import LogAnalyzer
from src.logger_config import setup_app_logger
from src.parser import parse_log_iterator

# Always resolve paths relative to streamlit_app.py (works both locally & on Streamlit Cloud)
BASE_DIR = Path(__file__).resolve().parent
SAMPLE_LOG_PATH = BASE_DIR / "data" / "app_sample.log"
OUTPUT_DIR = BASE_DIR / "output"


def filter_last_n_days(
    records: Iterable[Dict[str, str]], days: int
) -> Iterator[Dict[str, str]]:
    """Filter parsed log records to the last N days relative to the latest entry."""
    record_list = list(records)
    if not record_list:
        return iter(())

    latest_dt = max(
        datetime.strptime(rec["timestamp"][:19], "%Y-%m-%d %H:%M:%S")
        for rec in record_list
    )
    cutoff_date = (latest_dt - timedelta(days=days - 1)).date()

    return (
        rec
        for rec in record_list
        if datetime.strptime(rec["timestamp"][:19], "%Y-%m-%d %H:%M:%S").date()
        >= cutoff_date
    )


def main() -> None:
    st.set_page_config(
        page_title="Log File Analyzer & Error Monitoring Tool",
        page_icon="🛡️",
        layout="wide",
    )

    # Header Banner
    st.title("🛡️ Log File Analyzer & Error Monitoring Dashboard")
    st.markdown(
        "**Core Python with GenAI Integrated Development — Cisco** | "
        "Built collaboratively by **Harivansh Chauhan** & **Ashutosh Kumar Singh**"
    )
    st.divider()

    # 1. File Upload Section
    st.subheader("1. Upload Application Log File")
    up_col1, up_col2 = st.columns([2, 1])

    with up_col1:
        uploaded_file = st.file_uploader(
            "Upload a .log or .txt file",
            type=["log", "txt"],
            help="Supports standard application logs with timestamp, severity level, module, and message.",
        )

    with up_col2:
        st.markdown("##### Quick Sample Option")
        use_sample = st.checkbox(
            "Use built-in 30-day sample log (`data/app_sample.log`)",
            value=True,
        )
        if uploaded_file is not None:
            file_kb = round(len(uploaded_file.getvalue()) / 1024, 2)
            st.info(f"Selected: **{uploaded_file.name}** ({file_kb} KB)")
        elif use_sample and SAMPLE_LOG_PATH.exists():
            st.caption("Ready: Built-in `data/app_sample.log` is active.")

    # 2. Report Configuration Options
    st.subheader("2. Configure Report Window & Ranking")
    opt_col1, opt_col2, opt_col3 = st.columns(3)

    with opt_col1:
        duration_choice = st.selectbox(
            "Report Duration (Days)",
            options=[
                "All Days (Full Log)",
                "Last 7 Days",
                "Last 10 Days",
                "Last 15 Days",
                "Custom Days",
            ],
            index=0,
        )

    days_limit = None
    with opt_col2:
        if duration_choice == "Last 7 Days":
            days_limit = 7
            st.number_input("Selected Window (Days)", value=7, disabled=True)
        elif duration_choice == "Last 10 Days":
            days_limit = 10
            st.number_input("Selected Window (Days)", value=10, disabled=True)
        elif duration_choice == "Last 15 Days":
            days_limit = 15
            st.number_input("Selected Window (Days)", value=15, disabled=True)
        elif duration_choice == "Custom Days":
            days_limit = int(
                st.number_input(
                    "Enter Number of Days",
                    min_value=1,
                    max_value=365,
                    value=5,
                    step=1,
                )
            )
        else:
            st.text_input("Selected Window", value="All Available Days", disabled=True)

    with opt_col3:
        top_n = int(
            st.number_input(
                "Top N Recurring Errors",
                min_value=1,
                max_value=20,
                value=5,
                step=1,
            )
        )

    # Run Analysis Button
    run_clicked = st.button("🚀 Run Log Analysis", type="primary", use_container_width=True)

    if run_clicked:
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        audit_log_path = OUTPUT_DIR / "tool_execution.log"
        logger = setup_app_logger(str(audit_log_path))
        temp_path = None

        try:
            if uploaded_file is not None:
                source_name = uploaded_file.name
                with tempfile.NamedTemporaryFile(delete=False, suffix=".log") as tmp:
                    tmp.write(uploaded_file.getvalue())
                    temp_path = Path(tmp.name)
                target_path = str(temp_path)
            elif use_sample and SAMPLE_LOG_PATH.exists():
                source_name = "data/app_sample.log"
                target_path = str(SAMPLE_LOG_PATH)
            else:
                st.warning("Please upload a `.log` file or check the built-in sample log option.")
                return

            # Execute modular parser & analyzer pipeline
            analyzer = LogAnalyzer(top_n=top_n)
            log_stream = parse_log_iterator(target_path, stats=analyzer.stream_stats)

            if days_limit is not None:
                log_stream = filter_last_n_days(log_stream, days_limit)

            analyzer.process_stream(log_stream)

            # Generate reports
            summary_text = analyzer.build_text_summary(source_name)
            txt_out_path = analyzer.export_text_report(
                source_name, str(OUTPUT_DIR / "analysis_report.txt")
            )
            csv_out_path = analyzer.export_csv_report(
                str(OUTPUT_DIR / "analysis_report.csv")
            )

            filter_label = f"Last {days_limit} Days" if days_limit else "All Days"
            st.success(f"Analysis completed for **{source_name}** — Window: **{filter_label}**")

            # Compute KPI metrics
            total_lines = analyzer.stream_stats.get("total_lines", 0)
            parsed_lines = analyzer.stream_stats.get("parsed_lines", 0)
            malformed_lines = analyzer.stream_stats.get("malformed_lines", 0)
            info_count = analyzer.level_counts.get("INFO", 0)
            warn_count = analyzer.level_counts.get("WARNING", 0)
            error_count = (
                analyzer.level_counts.get("ERROR", 0)
                + analyzer.level_counts.get("CRITICAL", 0)
            )
            active_entries = info_count + warn_count + error_count
            error_rate = round((error_count / active_entries) * 100, 1) if active_entries else 0.0
            health_score = round(max(0.0, 100.0 - error_rate), 1)

            # 3. KPI Metrics Row
            st.subheader("3. Operational Health & Severity Overview")
            m1, m2, m3, m4, m5, m6, m7 = st.columns(7)
            m1.metric("Total Lines", total_lines)
            m2.metric("Parsed Valid", parsed_lines)
            m3.metric("Malformed Skipped", malformed_lines)
            m4.metric("INFO", info_count)
            m5.metric("WARNING", warn_count)
            m6.metric("ERROR / CRIT", error_count)
            m7.metric("Health Score", f"{health_score}%", delta=f"-{error_rate}% err", delta_color="inverse")

            st.divider()

            # 4. Tabbed Detailed Insights
            tab1, tab2, tab3, tab4 = st.tabs(
                [
                    f"🔥 Top {top_n} Recurring Errors",
                    "📈 Visual Charts & Breakdowns",
                    "📄 Full Text Summary Report",
                    "🧾 Tool Execution Audit Log",
                ]
            )

            with tab1:
                top_errors = analyzer.get_top_errors()
                if top_errors:
                    search_query = st.text_input(
                        "Filter errors by module or keyword (e.g., db.connector, JWT, Timeout):",
                        value="",
                    ).strip().lower()

                    error_rows = []
                    for idx, item in enumerate(top_errors, start=1):
                        if isinstance(item, dict):
                            module = str(item.get("module", "unknown"))
                            message = str(
                                item.get("message")
                                or item.get("error")
                                or item.get("pattern")
                                or ""
                            )
                            count = item.get("count", item.get("occurrences", 1))
                        elif isinstance(item, (tuple, list)):
                            if len(item) == 2 and isinstance(item[0], (tuple, list)):
                                (module, message), count = item
                            elif len(item) == 3:
                                module, message, count = item
                            elif len(item) == 2:
                                module, count = str(item[0]), item[1]
                                message = module
                            else:
                                module, message, count = str(item[0]), str(item), 1
                        else:
                            module, message, count = "unknown", str(item), 1

                        if (
                            not search_query
                            or search_query in str(module).lower()
                            or search_query in str(message).lower()
                        ):
                            error_rows.append(
                                {
                                    "Rank": f"#{idx}",
                                    "Occurrences": count,
                                    "Module": module,
                                    "Normalized Root-Cause Pattern": message,
                                }
                            )

                    st.dataframe(error_rows, use_container_width=True, hide_index=True)
                else:
                    st.info("No ERROR or CRITICAL entries found in the selected time window.")

            with tab2:
                chart_col1, chart_col2 = st.columns(2)

                with chart_col1:
                    st.markdown("##### Severity Level Distribution")
                    if analyzer.level_counts:
                        st.bar_chart(dict(analyzer.level_counts))

                    st.markdown("##### Event Classification Breakdown")
                    if analyzer.category_counts:
                        cat_rows = [
                            {"Operational Domain": cat, "Event Count": cnt}
                            for cat, cnt in analyzer.category_counts.most_common()
                        ]
                        st.dataframe(cat_rows, use_container_width=True, hide_index=True)

                with chart_col2:
                    st.markdown("##### Active Modules by Log Volume")
                    if analyzer.module_counts:
                        st.bar_chart(dict(analyzer.module_counts))

                        mod_rows = [
                            {"Module": mod, "Log Volume": cnt}
                            for mod, cnt in analyzer.module_counts.most_common()
                        ]
                        st.dataframe(mod_rows, use_container_width=True, hide_index=True)

            with tab3:
                st.code(summary_text, language="text")

            with tab4:
                if audit_log_path.exists():
                    audit_lines = audit_log_path.read_text(encoding="utf-8").splitlines()
                    st.caption("Showing latest 40 audit trail entries from `output/tool_execution.log`:")
                    st.code("\n".join(audit_lines[-40:]), language="log")
                else:
                    st.info("Audit log file not found yet.")

            st.divider()

            # 5. Download Center
            st.subheader("4. Download Reports & Audit Trail")
            dl1, dl2, dl3 = st.columns(3)

            txt_bytes = Path(txt_out_path).read_bytes()
            csv_bytes = Path(csv_out_path).read_bytes()
            audit_bytes = audit_log_path.read_bytes() if audit_log_path.exists() else b""

            with dl1:
                st.download_button(
                    label="⬇️ Download TXT Report (.txt)",
                    data=txt_bytes,
                    file_name="analysis_report.txt",
                    mime="text/plain",
                    use_container_width=True,
                )

            with dl2:
                st.download_button(
                    label="⬇️ Download CSV Report (.csv)",
                    data=csv_bytes,
                    file_name="analysis_report.csv",
                    mime="text/csv",
                    use_container_width=True,
                )

            with dl3:
                st.download_button(
                    label="⬇️ Download Audit Log (.log)",
                    data=audit_bytes,
                    file_name="tool_execution.log",
                    mime="text/plain",
                    use_container_width=True,
                )

        except Exception as exc:
            logger.exception("Streamlit execution failed: %s", exc)
            st.error(f"Error while analyzing log file: {exc}")
        finally:
            if temp_path and temp_path.exists():
                temp_path.unlink(missing_ok=True)


if __name__ == "__main__":
    main()





# """
# streamlit_app.py
# Interactive DevOps / NOC Web Dashboard for the Log File Analyzer & Error Monitoring Tool.
# """

# from datetime import datetime, timedelta
# from pathlib import Path
# import tempfile
# from typing import Dict, Iterable, Iterator
# import streamlit as st

# from src.analyzer import LogAnalyzer
# from src.logger_config import setup_app_logger
# from src.parser import parse_log_iterator

# BASE_DIR = Path(__file__).resolve().parent


# def get_default_sample_path() -> Path | None:
#     """Locate the built-in demo log file reliably across local and cloud runs."""
#     for candidate in ("data/demo_sample.log", "data/app_sample.log"):
#         full_path = BASE_DIR / candidate
#         if full_path.exists():
#             return full_path
#     return None


# def filter_last_n_days(
#     records: Iterable[Dict[str, str]], days: int
# ) -> Iterator[Dict[str, str]]:
#     """Filter parsed log records to the last N days relative to the latest entry."""
#     record_list = list(records)
#     if not record_list:
#         return iter(())

#     latest_dt = max(
#         datetime.strptime(rec["timestamp"][:19], "%Y-%m-%d %H:%M:%S")
#         for rec in record_list
#     )
#     cutoff_date = (latest_dt - timedelta(days=days - 1)).date()

#     return (
#         rec
#         for rec in record_list
#         if datetime.strptime(rec["timestamp"][:19], "%Y-%m-%d %H:%M:%S").date()
#         >= cutoff_date
#     )


# def main() -> None:
#     st.set_page_config(
#         page_title="Log File Analyzer & Error Monitoring Tool",
#         page_icon="🛡️",
#         layout="wide",
#     )

#     # Header Banner
#     st.title("🛡️ Log File Analyzer & Error Monitoring Dashboard")
#     st.markdown(
#         "**Core Python with GenAI Integrated Development — Cisco** | "
#         "Built collaboratively by **Harivansh Chauhan** & **Ashutosh Kumar Singh**"
#     )
#     st.divider()

#     sample_file = get_default_sample_path()

#     # 1. Input Source Section (Pre-attached Demo + Optional Custom Upload)
#     st.subheader("1. Log File Source")
#     up_col1, up_col2 = st.columns([2, 1])

#     with up_col1:
#         uploaded_file = st.file_uploader(
#             "Upload your own .log or .txt file (Optional — Demo file is already attached below)",
#             type=["log", "txt"],
#         )

#     with up_col2:
#         st.markdown("##### Currently Attached File")
#         if uploaded_file is not None:
#             file_kb = round(len(uploaded_file.getvalue()) / 1024, 2)
#             st.success(f"📄 **Uploaded:** `{uploaded_file.name}` ({file_kb} KB)")
#         elif sample_file is not None:
#             sample_kb = round(sample_file.stat().st_size / 1024, 2)
#             st.info(
#                 f"⚡ **Demo Attached:** `{sample_file.name}` ({sample_kb} KB)\n\n"
#                 "Click **Run Log Analysis** directly!"
#             )
#         else:
#             st.warning("No demo file found. Please upload a `.log` or `.txt` file.")

#     # 2. Report Configuration Options
#     st.subheader("2. Configure Report Window & Ranking")
#     opt_col1, opt_col2, opt_col3 = st.columns(3)

#     with opt_col1:
#         duration_choice = st.selectbox(
#             "Report Duration (Days)",
#             options=[
#                 "All Days (Full Log)",
#                 "Last 7 Days",
#                 "Last 10 Days",
#                 "Last 15 Days",
#                 "Custom Days",
#             ],
#             index=0,
#         )

#     days_limit = None
#     with opt_col2:
#         if duration_choice == "Last 7 Days":
#             days_limit = 7
#             st.number_input("Selected Window (Days)", value=7, disabled=True)
#         elif duration_choice == "Last 10 Days":
#             days_limit = 10
#             st.number_input("Selected Window (Days)", value=10, disabled=True)
#         elif duration_choice == "Last 15 Days":
#             days_limit = 15
#             st.number_input("Selected Window (Days)", value=15, disabled=True)
#         elif duration_choice == "Custom Days":
#             days_limit = int(
#                 st.number_input(
#                     "Enter Number of Days",
#                     min_value=1,
#                     max_value=365,
#                     value=5,
#                     step=1,
#                 )
#             )
#         else:
#             st.text_input("Selected Window", value="All Available Days", disabled=True)

#     with opt_col3:
#         top_n = int(
#             st.number_input(
#                 "Top N Recurring Errors",
#                 min_value=1,
#                 max_value=20,
#                 value=5,
#                 step=1,
#             )
#         )

#     # Run Analysis Button
#     run_clicked = st.button("🚀 Run Log Analysis", type="primary", use_container_width=True)

#     if run_clicked:
#         output_dir = BASE_DIR / "output"
#         output_dir.mkdir(parents=True, exist_ok=True)
#         audit_log_path = output_dir / "tool_execution.log"
#         logger = setup_app_logger(str(audit_log_path))
#         temp_path = None

#         try:
#             if uploaded_file is not None:
#                 source_name = uploaded_file.name
#                 with tempfile.NamedTemporaryFile(delete=False, suffix=".log") as tmp:
#                     tmp.write(uploaded_file.getvalue())
#                     temp_path = Path(tmp.name)
#                 target_path = str(temp_path)
#             elif sample_file is not None:
#                 source_name = f"{sample_file.name} (Demo)"
#                 target_path = str(sample_file)
#             else:
#                 st.warning("Please upload a `.log` or `.txt` file first.")
#                 return

#             # Execute modular parser & analyzer pipeline
#             analyzer = LogAnalyzer(top_n=top_n)
#             log_stream = parse_log_iterator(target_path, stats=analyzer.stream_stats)

#             if days_limit is not None:
#                 log_stream = filter_last_n_days(log_stream, days_limit)

#             analyzer.process_stream(log_stream)

#             # Generate reports
#             summary_text = analyzer.build_text_summary(source_name)
#             txt_out_path = analyzer.export_text_report(
#                 source_name, str(output_dir / "analysis_report.txt")
#             )
#             csv_out_path = analyzer.export_csv_report(
#                 str(output_dir / "analysis_report.csv")
#             )

#             filter_label = f"Last {days_limit} Days" if days_limit else "All Days"
#             st.success(f"Analysis completed for **{source_name}** — Window: **{filter_label}**")

#             # Compute KPI metrics
#             total_lines = analyzer.stream_stats.get("total_lines", 0)
#             parsed_lines = analyzer.stream_stats.get("parsed_lines", 0)
#             malformed_lines = analyzer.stream_stats.get("malformed_lines", 0)
#             info_count = analyzer.level_counts.get("INFO", 0)
#             warn_count = analyzer.level_counts.get("WARNING", 0)
#             error_count = (
#                 analyzer.level_counts.get("ERROR", 0)
#                 + analyzer.level_counts.get("CRITICAL", 0)
#             )
#             active_entries = info_count + warn_count + error_count
#             error_rate = round((error_count / active_entries) * 100, 1) if active_entries else 0.0
#             health_score = round(max(0.0, 100.0 - error_rate), 1)

#             # 3. KPI Metrics Row
#             st.subheader("3. Operational Health & Severity Overview")
#             m1, m2, m3, m4, m5, m6, m7 = st.columns(7)
#             m1.metric("Total Lines", total_lines)
#             m2.metric("Parsed Valid", parsed_lines)
#             m3.metric("Malformed Skipped", malformed_lines)
#             m4.metric("INFO", info_count)
#             m5.metric("WARNING", warn_count)
#             m6.metric("ERROR / CRIT", error_count)
#             m7.metric("Health Score", f"{health_score}%", delta=f"-{error_rate}% err", delta_color="inverse")

#             st.divider()

#             # 4. Tabbed Detailed Insights
#             tab1, tab2, tab3, tab4 = st.tabs(
#                 [
#                     f"🔥 Top {top_n} Recurring Errors",
#                     "📈 Visual Charts & Breakdowns",
#                     "📄 Full Text Summary Report",
#                     "🧾 Tool Execution Audit Log",
#                 ]
#             )

#             with tab1:
#                 top_errors = analyzer.get_top_errors()
#                 if top_errors:
#                     search_query = st.text_input(
#                         "Filter errors by module or keyword (e.g., db.connector, JWT, Timeout):",
#                         value="",
#                     ).strip().lower()

#                     error_rows = []
#                     for idx, item in enumerate(top_errors, start=1):
#                         if isinstance(item, dict):
#                             module = str(item.get("module", "unknown"))
#                             message = str(
#                                 item.get("message")
#                                 or item.get("error")
#                                 or item.get("pattern")
#                                 or ""
#                             )
#                             count = item.get("count", item.get("occurrences", 1))
#                         elif isinstance(item, (tuple, list)):
#                             if len(item) == 2 and isinstance(item[0], (tuple, list)):
#                                 (module, message), count = item
#                             elif len(item) == 3:
#                                 module, message, count = item
#                             elif len(item) == 2:
#                                 module, count = str(item[0]), item[1]
#                                 message = module
#                             else:
#                                 module, message, count = str(item[0]), str(item), 1
#                         else:
#                             module, message, count = "unknown", str(item), 1

#                         if (
#                             not search_query
#                             or search_query in str(module).lower()
#                             or search_query in str(message).lower()
#                         ):
#                             error_rows.append(
#                                 {
#                                     "Rank": f"#{idx}",
#                                     "Occurrences": count,
#                                     "Module": module,
#                                     "Normalized Root-Cause Pattern": message,
#                                 }
#                             )

#                     st.dataframe(error_rows, use_container_width=True, hide_index=True)
#                 else:
#                     st.info("No ERROR or CRITICAL entries found in the selected time window.")

#             with tab2:
#                 chart_col1, chart_col2 = st.columns(2)

#                 with chart_col1:
#                     st.markdown("##### Severity Level Distribution")
#                     if analyzer.level_counts:
#                         st.bar_chart(dict(analyzer.level_counts))

#                     st.markdown("##### Event Classification Breakdown")
#                     if analyzer.category_counts:
#                         cat_rows = [
#                             {"Operational Domain": cat, "Event Count": cnt}
#                             for cat, cnt in analyzer.category_counts.most_common()
#                         ]
#                         st.dataframe(cat_rows, use_container_width=True, hide_index=True)

#                 with chart_col2:
#                     st.markdown("##### Active Modules by Log Volume")
#                     if analyzer.module_counts:
#                         st.bar_chart(dict(analyzer.module_counts))

#                         mod_rows = [
#                             {"Module": mod, "Log Volume": cnt}
#                             for mod, cnt in analyzer.module_counts.most_common()
#                         ]
#                         st.dataframe(mod_rows, use_container_width=True, hide_index=True)

#             with tab3:
#                 st.code(summary_text, language="text")

#             with tab4:
#                 if audit_log_path.exists():
#                     audit_lines = audit_log_path.read_text(encoding="utf-8").splitlines()
#                     st.caption("Showing latest 40 audit trail entries from `output/tool_execution.log`:")
#                     st.code("\n".join(audit_lines[-40:]), language="log")
#                 else:
#                     st.info("Audit log file not found yet.")

#             st.divider()

#             # 5. Download Center
#             st.subheader("4. Download Reports & Audit Trail")
#             dl1, dl2, dl3 = st.columns(3)

#             txt_bytes = Path(txt_out_path).read_bytes()
#             csv_bytes = Path(csv_out_path).read_bytes()
#             audit_bytes = audit_log_path.read_bytes() if audit_log_path.exists() else b""

#             with dl1:
#                 st.download_button(
#                     label="⬇️ Download TXT Report (.txt)",
#                     data=txt_bytes,
#                     file_name="analysis_report.txt",
#                     mime="text/plain",
#                     use_container_width=True,
#                 )

#             with dl2:
#                 st.download_button(
#                     label="⬇️ Download CSV Report (.csv)",
#                     data=csv_bytes,
#                     file_name="analysis_report.csv",
#                     mime="text/csv",
#                     use_container_width=True,
#                 )

#             with dl3:
#                 st.download_button(
#                     label="⬇️ Download Audit Log (.log)",
#                     data=audit_bytes,
#                     file_name="tool_execution.log",
#                     mime="text/plain",
#                     use_container_width=True,
#                 )

#         except Exception as exc:
#             logger.exception("Streamlit execution failed: %s", exc)
#             st.error(f"Error while analyzing log file: {exc}")
#         finally:
#             if temp_path and temp_path.exists():
#                 temp_path.unlink(missing_ok=True)


# if __name__ == "__main__":
#     main()