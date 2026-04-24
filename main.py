from processors.csv_processor import CSVProcessor
from processors.json_processor import JsonProcessor

import argparse
import logging
import sys

def main():
          
    parser= argparse.ArgumentParser(description= "CSV processor- group data by department with error handling")
    parser.add_argument("--input", required = True, help= "Input file")
    parser.add_argument("--output", required = True, help= "Output file")
    parser.add_argument("--log-file", required= True, help = "Log file")
    parser.add_argument("--verbose", action = "store_true")
    args = parser.parse_args()

    
    logging.basicConfig(filename = args.log_file, level = logging.INFO,
                  format= "%(asctime)s - %(levelname)s - %(message)s")

    try:
        if args.input.endswith(".csv"):
            processor = CSVProcessor(args.input, args.output, args.verbose)
            processor.run()
        elif args.input.endswith(".json"):
            processor = JsonProcessor(args.input, args.output, args.verbose)
            processor.run()
        
    except Exception as e: 
            logging.critical(f"Function failure: {e}")
            sys.exit(1)


if __name__ == "__main__":
    main()

