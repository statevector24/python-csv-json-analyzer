from processors.base_processor import BaseProcessor
import os
import logging

class CSVProcessor(BaseProcessor):
  def read(self):
    if self.verbose:
         logging.info("Starting CSV file reading")
    if not os.path.isfile(self.input_file):
                logging.critical("CSV Input file not found")
                raise FileNotFoundError("CSV Input file not found")

    try:
        with open(self.input_file, "r") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                row = [x.strip() for x in line.split(",")]
                self.data.append(row)
    except Exception as e:
                logging.critical(f"Error reading CSV file: {e}")
                raise RuntimeError(f"Error reading CSV file: {e}")
                
    if not self.data:
                logging.critical("CSV File is empty")
                raise ValueError("CSV File is empty")
    if self.verbose:
        logging.info("CSV File read successfully")

