
# 🛡 Smart Data Discovery & Classification Tool

A Python-based application that scans local folders, reads multiple file types, detects sensitive information, classifies files based on predefined security rules, calculates a risk score, and exports the results into a CSV report.

## Screenshot

![Dashboard Screenshot](images/dashboard.png)

## Features

- Scan files from any selected folder
- Read multiple file types:
  - TXT
  - CSV
  - Excel (.xlsx)
  - Word (.docx)
- Detect sensitive information:
  - Email
  - Mobile Number
  - Saudi ID / Iqama
  - IBAN
  - Salary Information
  - Customer Data
  - Confidential Keywords
  - Policy Documents
- Rule-based file classification
- Risk Score calculation
- Export results to CSV
- Streamlit web interface

## Technologies

- Python
- Pandas
- Regex
- Streamlit
- OpenPyXL
- python-docx

## Project Structure

```text
Data_Classifier_Project/
│
├── app.py
├── scanner.py
├── reader.py
├── detector.py
├── classifier.py
├── rules.py
├── Test_Files/
└── Output/
```

## Workflow

1. Select a folder.
2. Scan supported files.
3. Read file contents.
4. Detect sensitive information.
5. Classify each file.
6. Calculate a Risk Score.
7. Export the results.

## Future Improvements

- PDF support
- OCR for scanned documents
- Interactive dashboard
- AI-assisted classification
- SharePoint integration
- Configurable classification policies