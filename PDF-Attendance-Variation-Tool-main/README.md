# Attendance Report Variation Generator

## Overview
This project receives an attendance report PDF and generates a realistic, valid variation.

Main flow:
1. Detect the report type.
2. Extract report data from PDF (with OCR fallback when needed).
3. Apply deterministic variation rules.
4. Generate a new PDF output.

Supported report types:
- Type A
- Type B

## Requirements
- Python 3.11+
- Tesseract OCR

## Install Dependencies
Run:
`pip install flask pdfplumber reportlab pytesseract pypdfium2 pillow`

## Run Web App
Run:
`python web_app.py`

Open in browser:
http://127.0.0.1:5000

## Run CLI
Run:
`python main.py path/to/source_report.pdf`

Optional custom output directory:
`python main.py path/to/source_report.pdf --output-dir custom_outputs`

## Troubleshooting
If Flask is missing, install packages with the same Python interpreter used to run the app.

Example:
`C:\Users\User\AppData\Local\Programs\Python\Python314\python.exe -m pip install flask pdfplumber reportlab pytesseract pypdfium2 pillow`

## Installing optional native dependencies (Windows)

1. Install Tesseract OCR: https://github.com/tesseract-ocr/tesseract
	- Default Windows installer places the binary under: C:\Program Files\Tesseract-OCR\tesseract.exe
	- If installed elsewhere, set the path when constructing OCR services.

2. Install Python packages required for PDF rendering and OCR:

```powershell
python -m pip install -r requirements.txt
```

3. Run tests (no pytest required — a small runner is provided):

```powershell
& "C:/Program Files/Python312/python.exe" scripts/run_tests.py
```

If you prefer to use pytest, install it (`pip install pytest`) and run `pytest` from the repository root.

## Running the packaged CLI

You can run the project processing entrypoint directly from the `src` package:

```powershell
& "C:/Program Files/Python312/python.exe" -m src.attendance_report input.pdf output.pdf
```

Note: rendering requires `reportlab` and Hebrew handling requires `python-bidi` (see `requirements.txt`).

## Archiving the old `app/` package

If you want to remove the legacy `app/` folder now that `src/attendance_report` is the canonical implementation, there's a safe archival script at `scripts/archive_app.py`.

Dry-run (shows what would be moved):

```powershell
& "C:/Program Files/Python312/python.exe" scripts/archive_app.py --dry-run
```

To actually move the folder:

```powershell
& "C:/Program Files/Python312/python.exe" scripts/archive_app.py
```

The script will move `app/` to `archive/app_backup_<timestamp>`.
