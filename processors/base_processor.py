import os
from collections import defaultdict
import logging


class BaseProcessor:

  def __init__(self, input_file, output_file, verbose):
    self.input_file = input_file
    self.output_file = output_file
    self.data = []
    self.verbose = verbose
    self.grouped = {}
    self.errors = []


  def process(self):
    if self.verbose:
       logging.info("Starting data processing")
    try: 
         header = [h.lower() for h in self.data[0]]
    except:
         raise ValueError ("No data to process")

    try:
        name_idx = header.index("name")
        dept_idx = header.index("department")
        sal_idx = header.index("salary")
    except ValueError:
        logging.critical("Required columns missing")
        raise ValueError("Required columns missing")

    self.grouped = defaultdict(list)

    for i, row in enumerate(self.data[1:], start=1):

        # 🔹 Row length check
        if len(row) <= max(name_idx, dept_idx, sal_idx):
            self.errors.append(f"Row {i}: incomplete data")
            logging.warning(f"Row {i}: incomplete data")
            continue
        name = row[name_idx]
        dept = row[dept_idx]
        salary = row[sal_idx]

        # 🔹 Missing department
        if not dept:
            self.errors.append(f"Row {i}: missing department")
            logging.warning(f"Row {i}: missing department")
            continue
        
        # 🔹 Salary validation
        try:
            salary = int(salary)
        except ValueError:
            logging.warning(f"Row {i}: invalid salary")
            self.errors.append(f"Row {i}: invalid salary")
            continue

        self.grouped[dept].append(name)

  def write(self):
     if self.verbose:
        logging.info("Writing output file")
     try:
        with open(self.output_file, "w") as f:
            for dept in sorted(self.grouped):
                f.write(f"{dept}: {self.grouped[dept]}\n")

            f.write("\nErrors:\n")
            for err in self.errors:
                f.write(f"- {err}\n")

     except Exception as e:
        logging.error(f"Writing failed: {e}")
        raise RuntimeError(f"Writing failed: {e}")
     if self.verbose:
        logging.info("Output written successfully")
  
  def run(self):
    self.read()
    self.process()
    self.write()
