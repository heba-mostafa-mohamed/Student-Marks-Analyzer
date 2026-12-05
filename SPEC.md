# Student Marks Analyzer - Specification

## 1. Project Overview

A Python script that reads student assessment marks from a CSV
file, calculates each student's average, and assigns a letter
grade using predefined grading bands.

The application uses synthetic student data only.

## 2. Input

The script reads marks.csv.

Each record contains:

- student_id
- name
- quiz
- midterm
- assignment
- final

All four assessment marks must be numeric values between 0 and 100.

## 3. Output

For each valid student, print:

- Student ID
- Student name
- Average mark rounded to 2 decimal places
- Letter grade

## 4. Average Calculation

Calculate the arithmetic mean of the four assessment marks:

Average = (quiz + midterm + assignment + final) / 4

## 5. Grading System

- A: 90 to 100
- B: 80 to below 90
- C: 70 to below 80
- D: 60 to below 70
- F: Below 60

## 6. Edge Cases

1. Empty file: Display a helpful message without crashing.
2. Missing mark: Skip the affected student and display a warning.
3. Mark above 100: Skip the affected student and display a warning.

Negative marks are also considered invalid.

## 7. Verification Checks

1. Verify that Ahmed Hassan's average is 91.25 and grade is A.
2. Verify that Mona Ali's average is 78.75 and grade is C.
3. Verify that an empty CSV file is handled correctly.
4. Verify that Salma Mostafa is skipped because of a missing mark.
5. Verify that Laila Samir is skipped because a mark exceeds 100.

## 8. Technical Constraints

- Python 3.11 compatible.
- Use only Python standard libraries.
- Keep the Python script under 100 lines.
