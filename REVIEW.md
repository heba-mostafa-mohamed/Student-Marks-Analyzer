# Code Review Report

## Overview

The initial Python implementation was generated with GitHub Copilot.
I reviewed the generated code, compared it with SPEC.md, and tested it
using the synthetic student dataset.

During the review, I identified three issues and improved the
implementation to handle them correctly.

## Issue 1: Missing Mark Handling

- **What:** The initial implementation attempted to convert every
  assessment value directly into a floating-point number. An empty
  mark caused a `ValueError`.
- **Why it matters:** A single incomplete student record could stop
  the entire program and prevent the remaining students from being
  analyzed.
- **How it was checked:** Running the initial implementation with
  marks.csv reproduced the error because S006 had an empty midterm mark.
- **Resolution:** Added missing-value validation. The program now
  displays a warning and skips the affected student.

## Issue 2: Invalid Mark Range

- **What:** The initial implementation did not validate whether
  assessment marks were within the permitted range of 0 to 100.
- **Why it matters:** Invalid marks could be included in the average,
  resulting in misleading grades.
- **How it was checked:** Reviewed the initial implementation and
  confirmed that it had no range validation. The updated implementation
  was tested with marks of 105 and -5.
- **Resolution:** Added a range check that rejects marks below 0
  or above 100.

## Issue 3: Empty CSV Handling

- **What:** The initial implementation did not provide a helpful
  message when the CSV contained no student records.
- **Why it matters:** Silent execution could confuse users and make
  them think the analysis had completed successfully.
- **How it was checked:** Reviewed the initial implementation's
  behavior when no records were available.
- **Resolution:** Added an empty-record check. Testing with a
  completely empty CSV confirmed that the program displays:
  "No student records found in marks.csv."

## Final Review

After applying the improvements, I tested the program using the
synthetic dataset and additional test cases.

The final implementation correctly:

- Calculates averages using four assessment marks.
- Assigns letter grades according to SPEC.md.
- Skips records with missing marks.
- Rejects non-numeric and out-of-range marks.
- Handles an empty CSV without crashing.

The implementation uses only Python standard libraries and
satisfies the project's requirements.
