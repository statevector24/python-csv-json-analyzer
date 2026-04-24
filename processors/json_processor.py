from processors.base_processor import BaseProcessor
import os
import logging
import json

class JsonProcessor(BaseProcessor):
    def read(self):
        if self.verbose:
         logging.info("Starting Json file reading")
        if not os.path.isfile(self.input_file):
                logging.critical("Json Input file not found")
                raise FileNotFoundError("Json Input file not found")
        try:
            with open(self.input_file, "r") as f:
                records = json.load(f)
                if not isinstance(records, list):
                    raise ValueError ("JSON Must be a list of records")
                if not records:
                    raise ValueError("JSON file is empty")
                if not isinstance(records[0], dict):
                    raise ValueError("Each record must be a dictionary")

                header = list(records[0].keys())
                self.data = [header]

                for i, rec in enumerate(records, start = 1):
                  if not isinstance(rec, dict):
                       self.errors.append(f"Row {i}: Invalid record format")
                       logging.warning(f"Row {i}: Invaid record format")
                       continue
                  row = [rec.get(col, None) for col in header]
                  self.data.append(list(row))
        except Exception as e:
                logging.critical(f"Error reading Json file: {e}")
                raise RuntimeError(f"Error reading Json file: {e}")
        if self.verbose:
            logging.info("Json file read and parsed successfully")

