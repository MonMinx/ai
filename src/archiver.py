import os
import shutil
import logging

class Archiver:
    def __init__(self, base_archive_dir="archived"):
        self.base_dir = base_archive_dir
        if not os.path.exists(self.base_dir):
            os.makedirs(self.base_dir)

    def archive_file(self, filepath, category):
        """
        Moves the file to the category-specific folder in the archive.
        """
        if not os.path.exists(filepath):
            logging.error(f"File to archive not found: {filepath}")
            return False

        category_dir = os.path.join(self.base_dir, category)
        if not os.path.exists(category_dir):
            os.makedirs(category_dir)

        filename = os.path.basename(filepath)
        destination = os.path.join(category_dir, filename)

        # Handle duplicate filenames by appending timestamp if needed
        if os.path.exists(destination):
            base, ext = os.path.splitext(filename)
            import time
            timestamp = int(time.time())
            new_filename = f"{base}_{timestamp}{ext}"
            destination = os.path.join(category_dir, new_filename)

        try:
            shutil.move(filepath, destination)
            logging.info(f"Archived {filename} to {destination}")
            return True
        except Exception as e:
            logging.error(f"Failed to archive file: {e}")
            return False
