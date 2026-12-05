# Student Marks Analyzer

A simple Python application that reads student assessment marks
from a CSV file, calculates each student's average, and assigns
a letter grade.

This project was developed as part of the Week 4 Lab:
**Build It with an AI Agent, Then Review It**.

## Features

- Reads student marks from a CSV file.
- Calculates averages using four assessment components.
- Assigns letter grades based on predefined grading bands.
- Detects missing and non-numeric marks.
- Rejects marks outside the 0-100 range.
- Handles empty CSV files without crashing.
- Displays warnings for invalid student records.

## Project Structure

```text
Student-Marks-Analyzer/
├── .github/
│   └── copilot-instructions.md
├── SPEC.md
├── README.md
├── REVIEW.md
├── marks.csv
└── student_marks.py
```

## Requirements

- Python 3.11 or later.
- No external Python packages are required.

## Input Format

The application reads `marks.csv`.

The CSV file must contain these columns:

| Column     | Description        |
| ---------- | ------------------ |
| student_id | Student identifier |
| name       | Student name       |
| quiz       | Quiz mark          |
| midterm    | Midterm mark       |
| assignment | Assignment mark    |
| final      | Final exam mark    |

All assessment marks must be numeric values between 0 and 100.

## Average Calculation

The average is calculated as:

Average = (Quiz + Midterm + Assignment + Final) / 4

## Grading System

| Average        | Grade |
| -------------- | ----- |
| 90-100         | A     |
| 80 to below 90 | B     |
| 70 to below 80 | C     |
| 60 to below 70 | D     |
| Below 60       | F     |

## How to Run

1. Clone or download this repository.
2. Open a terminal in the project directory.
3. Make sure `marks.csv` is in the same directory as the Python script.
4. Run:

```bash
python student_marks.py
```

## Validation and Error Handling

The application skips a student record and displays a warning when:

- An assessment mark is missing.
- An assessment mark is not numeric.
- An assessment mark is below 0 or above 100.

If the CSV file contains no student records, the application
displays a helpful message instead of crashing.

## Testing

The application was tested using:

- The provided synthetic student dataset.
- A missing assessment mark.
- A mark above 100.
- A negative mark.
- An empty CSV file.

## Technologies

- Python
- CSV
- Git
- GitHub Copilot

## Data Privacy

The project uses fictional synthetic student data only.
No real student records are included.
