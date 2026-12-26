
# Swynex Generative AI Internship - Task 01

## Project Title
Prepare Licensed Documents and Evaluation Cases

## Project Overview
This project is part of the Swynex Generative AI Internship.
It focuses on preparing a document inventory and validating
fictional document data using Python.

## Objectives
- Create a document inventory.
- Validate the supplied practice data.
- Identify missing and duplicate records.
- Record expected and observed test results.

## Technologies Used
- Python 3.14
- CSV
- Visual Studio Code
- Git and GitHub

## Project Structure
```text
task01_submission/
├── docs/
├── evaluation/
├── evidence/
├── input/
├── output/
├── scripts/
├── README.md
└── report.md
```

## Validation Results

| Test Case | Description | Result |
|---|---|---|
| T01 | Normal input | PASS |
| T02 | Empty input | PASS |
| T03 | Duplicate document ID | PASS |

## Results
- 24 document records processed.
- 24 unique document IDs.
- 3 out of 3 validation tests passed.

## How to Run

Generate inventory:

```bash
python scripts/build_inventory.py
```

Run validation:

```bash
python scripts/run_validation.py
```

## Limitations
- Uses fictional practice data only.
- Synthetic negative test cases are used.
- No real customer or personal data is included.

## Author
Generative AI Internship Project - Task 01
Kadali Surya Devi
