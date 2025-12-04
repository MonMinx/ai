import time
import os
import logging
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

from src.llm_engine import LLMEngine
from src.storage import log_processed_file
from src.archiver import Archiver

class FileProcessorHandler(FileSystemEventHandler):
    def __init__(self, llm_engine, archiver):
        self.llm = llm_engine
        self.archiver = archiver

    def on_created(self, event):
        if event.is_directory:
            return

        filepath = event.src_path
        filename = os.path.basename(filepath)

        # Ignore hidden files or temp files
        if filename.startswith('.'):
            return

        logging.info(f"New file detected: {filepath}")

        # Brief sleep to ensure file write is complete (simple heuristic)
        time.sleep(1)

        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()

            if not content.strip():
                logging.warning(f"File {filename} is empty. Skipping.")
                return

            # Analyze
            result = self.llm.analyze_text(content)
            category = result.get('category', 'Uncategorized')
            summary = result.get('summary', 'No summary.')

            logging.info(f"Analyzed {filename}: Category={category}")

            # Log
            log_processed_file(filename, category, summary)

            # Archive
            self.archiver.archive_file(filepath, category)

        except Exception as e:
            logging.error(f"Error processing file {filename}: {e}")

def start_monitoring(input_dir, llm_engine, archiver):
    if not os.path.exists(input_dir):
        os.makedirs(input_dir)

    event_handler = FileProcessorHandler(llm_engine, archiver)
    observer = Observer()
    observer.schedule(event_handler, input_dir, recursive=False)
    observer.start()
    logging.info(f"Monitoring directory: {input_dir}")

    return observer
