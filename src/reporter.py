import os
import logging
from datetime import datetime
from src.storage import get_recent_logs

def generate_daily_briefing(llm_engine, report_dir="reports"):
    logging.info("Generating Daily Briefing...")

    # Get logs from last 24 hours
    logs = get_recent_logs(hours=24)

    if not logs:
        logging.info("No logs found for the last 24 hours.")
        # We can choose to skip writing a report or write an "empty" report.
        # Let's write a simple note.
        report_content = "# Daily Briefing\n\nNo activity recorded in the last 24 hours."
    else:
        report_content = llm_engine.generate_report(logs)

    if not os.path.exists(report_dir):
        os.makedirs(report_dir)

    date_str = datetime.now().strftime("%Y-%m-%d")
    report_file = os.path.join(report_dir, f"briefing_{date_str}.md")

    try:
        with open(report_file, "w", encoding="utf-8") as f:
            f.write(report_content)
        logging.info(f"Daily briefing saved to {report_file}")
    except Exception as e:
        logging.error(f"Failed to write report file: {e}")
