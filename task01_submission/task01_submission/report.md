# Project Report — Task 01
## Prepare Licensed Documents and Evaluation Cases

### Project overview
This is a simulated document assistant preparation task using the supplied fictional practice data. The required output is a document inventory supported by validation evidence and reproducible documentation.

### Source inventory
The supplied practice input contains 24 records and five fields: `document_id`, `section`, `text`, `question`, and `expected_answer`. The data dictionary identifies `document_id` as a synthetic identifier to preserve as text; the other fields are fictional practice values. The source contains three repeating sections: Access, Billing, and Privacy. The generated inventory retains all 24 rows and all source content, with `text` represented as `document_text` and two traceability fields added.

### Processing performed
- Preserved the original supplied CSV in `input/practice-data.csv`.
- Checked required headers, populated required fields, and uniqueness of document IDs.
- Generated `output/document-inventory.csv` as the working deliverable.
- Created separate evaluation cases: normal input, empty input, and duplicate identifier. The latter two are synthetic negative fixtures and are not added to the source dataset.
- Executed the validation script and recorded expected and observed outcomes.

### Validation results
The completed results are in `output/validation-results.csv`; the detailed run log is in `evidence/validation-run.txt`. A PASS means the validator behaved as expected for that test (including correctly rejecting invalid test input).

### Reproducibility
Run `python scripts/build_inventory.py` followed by `python scripts/run_validation.py` from the project root. Python 3.8+ is sufficient; no external packages are needed.

### Assumptions and limitations
This is fictional practice data, not a real client engagement. The duplicate-ID rule is an explicit project validation constraint. No missing source values are imputed. The work produces a CSV inventory and input-validation demonstration only; it is not a production document assistant and does not independently establish licensing rights. All negative evaluation fixtures are synthetic and generated in memory.

### Conclusion
The document inventory, separate evaluation cases, validation output, execution evidence, and reproduction instructions are included in this package.
