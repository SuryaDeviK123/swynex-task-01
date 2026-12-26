# Task 01 — Prepare Licensed Documents and Evaluation Cases

**Project:** Simulated document assistant project  
**Input type:** Fictional practice data supplied for this assignment  
**Status:** Working submission package; validation is reproducible locally.

## 1. Objective
Prepare a document inventory from the supplied fictional practice input and provide separate evaluation cases, validation evidence, and a reproducible original-to-output workflow.

## 2. Folder structure

```text
 task01_submission/
 ├── input/
 │   ├── practice-data.csv                 # supplied source; unchanged
 │   ├── data-dictionary.csv               # supplied field definitions
 │   ├── mock-input.json                   # supplied reference input
 │   └── validation-template-original.csv  # supplied blank template
 ├── output/
 │   ├── document-inventory.csv            # generated inventory
 │   └── validation-results.csv            # completed validation template
 ├── evaluation/
 │   └── evaluation-cases.csv              # separate evaluation cases
 ├── scripts/
 │   ├── build_inventory.py
 │   └── run_validation.py
 ├── evidence/
 │   └── validation-run.txt
 ├── docs/                                  # supplied task PDFs
 ├── README.md
 └── report.md
```

## 3. Inputs and data dictionary
The supplied `practice-data.csv` contains 24 records and five fields:

| Field | Meaning / handling |
|---|---|
| `document_id` | Synthetic identifier; preserve as text. Must be unique in this workflow. |
| `section` | Fictional document section. |
| `text` | Fictional source text. |
| `question` | Associated evaluation question. |
| `expected_answer` | Supplied expected answer. |

The original file is preserved under `input/`. `mock-input.json` is retained as a supplied reference input; it mirrors the 24-record practice set. The data dictionary is retained unchanged.

## 4. Workflow (original to output)
1. Read the supplied CSV and dictionary; preserve the original source file.
2. Check the exact five-column header, non-empty required values, and unique `document_id` values.
3. Generate `output/document-inventory.csv`, retaining each supplied record and its associated question and expected answer. The output uses `document_text` as the inventory label for the source `text` field and adds source/status traceability columns.
4. Run the three evaluation cases. The normal case uses the supplied practice CSV. Empty-input and duplicate-ID cases are clearly labeled synthetic fixtures created in memory; they do not modify the supplied input.
5. Save observed results in `output/validation-results.csv` and the execution log in `evidence/validation-run.txt`.

## 5. Reproduce the work
Requirement: Python 3.8+; no third-party packages required. From this folder run:

```bash
python scripts/build_inventory.py
python scripts/run_validation.py
```

The scripts use only the Python standard library. Running them regenerates the inventory, validation results, and evidence log.

## 6. Validation summary
See `output/validation-results.csv` for expected and observed behavior, pass/fail status, and evidence pointers. The validation runner checks:
- T01: supplied normal input is accepted (24 records; required fields populated; IDs unique).
- T02: empty input is rejected with an explicit empty-input message.
- T03: duplicate `document_id` is rejected with the offending ID reported.

A validation case passes when the observed behavior matches the expected behavior. See `evidence/validation-run.txt` for the recorded run.

## 7. Assumptions and limitations
- The assignment describes a fictional practice case, not a real client engagement. The supplied records are treated as fictional practice material; no external client documents or real personal data are introduced.
- The source CSV and dictionary are authoritative for field names and supplied values. No missing values are silently filled.
- The unique-ID rule is a documented validation constraint for this inventory workflow; it is tested with a separate synthetic negative case.
- The project creates a structured inventory and validates input quality. It does not implement a production document assistant, OCR, semantic retrieval, access-control integration, or legal/licensing verification.
- “Licensed” in the task title is not independently verified by this exercise. Only the supplied fictional practice inputs are used.
- Validation evidence records local script output. It does not claim external system or production testing.

## 8. Submission checklist
- [x] Document inventory included.
- [x] Working files and source/output files are identifiable.
- [x] README/report documents tools, steps, assumptions, and limitations.
- [x] Supplied fictional practice data is used; evaluation cases are separate.
- [x] At least three validation cases include expected result, observed result, and evidence.
- [x] Original input, working output, and workflow are preserved/documented.
- [x] Synthetic test fixtures are labeled; no credentials or real customer/student records are included.

**Before submission:** Open the CSV files and README on your own computer, then attach screenshots of the generated files and terminal validation output if your internship portal requests screenshot evidence.
