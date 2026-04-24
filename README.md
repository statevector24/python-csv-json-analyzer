# Python CSV JSON Analyzer

A CLI-based Python tool to process CSV and JSON data using Object-Oriented Programming.

---

## 🚀 Features
- Supports both CSV and JSON input
- Groups employees by department
- Handles missing and invalid data gracefully
- Logging support with verbose mode
- Modular design using OOP and inheritance

---

## 📂 Project Structure

.
├── main.py
├── processors/
│   ├── base_processor.py
│   ├── csv_processor.py
│   ├── json_processor.py

---

## ⚙️ Usage

Run the script using:

python3 main.py --input input.json --output output.txt --log-file app.log --verbose

---

## 📊 Example Output

Finance: ['Amit']  
HR: ['Riya']  
IT: ['Ishika', 'Extra']  

Errors:  
- Row 4: missing department  
- Row 5: invalid salary  

---

## 🧠 Concepts Used

- Object-Oriented Programming (OOP)
- Inheritance
- Modular Programming
- Command Line Arguments (argparse)
- Logging and Error Handling

---

## 📌 Notes

- Supports clean data ingestion from multiple formats  
- Easily extendable for new file types
