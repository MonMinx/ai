import time
import schedule
import logging
import sys
import os

# Add the current directory to python path so modules are found
sys.path.append(os.getcwd())

from src.llm_engine import LLMEngine
from src.monitor import start_monitoring
from src.storage import init_db
from src.archiver import Archiver
from src.reporter import generate_daily_briefing

# Configuration
INPUT_DIR = "input_data"
MODEL_PATH = "models/Qwen1.5-1.8B-Chat-Q4_K_M.gguf"
REPORT_TIME = "09:00"

def job(llm_engine):
    generate_daily_briefing(llm_engine)

def main():
    # Initialize DB
    init_db()

    # Initialize Components
    llm = LLMEngine(MODEL_PATH)
    archiver = Archiver()

    # Start Monitoring
    observer = start_monitoring(INPUT_DIR, llm, archiver)

    # Schedule Daily Report
    schedule.every().day.at(REPORT_TIME).do(job, llm_engine=llm)
    logging.info(f"Scheduled daily briefing at {REPORT_TIME}")

    # Also run immediately for verification (optional, can be removed in prod)
    # job(llm)

    try:
        while True:
            schedule.run_pending()
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()

    observer.join()

if __name__ == "__main__":
    main()
