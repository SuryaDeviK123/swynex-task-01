"""Run three reproducible validation cases using only Python's standard library."""
import csv
import io
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'input' / 'practice-data.csv'
TEMPLATE = ROOT / 'input' / 'validation-template-original.csv'
RESULT = ROOT / 'output' / 'validation-results.csv'
LOG = ROOT / 'evidence' / 'validation-run.txt'
REQUIRED = ['document_id', 'section', 'text', 'question', 'expected_answer']


def validate_csv_text(csv_text):
    if not csv_text.strip():
        return False, 'REJECTED: input is empty.'
    reader = csv.DictReader(io.StringIO(csv_text))
    if reader.fieldnames != REQUIRED:
        return False, 'REJECTED: required header/fields do not match.'
    rows = list(reader)
    if not rows:
        return False, 'REJECTED: no data records.'
    seen = set()
    for line, row in enumerate(rows, start=2):
        if any(not (row.get(k) or '').strip() for k in REQUIRED):
            return False, f'REJECTED: missing required value at CSV row {line}.'
        doc_id = row['document_id'].strip()
        if doc_id in seen:
            return False, f'REJECTED: duplicate document_id {doc_id} at CSV row {line}.'
        seen.add(doc_id)
    return True, f'ACCEPTED: {len(rows)} records; {len(seen)} unique document IDs; required fields populated.'

source_text = SOURCE.read_text(encoding='utf-8-sig')
# Synthetic negative fixtures are held in memory and never replace the supplied input.
duplicate_fixture = source_text + '\n' + source_text.splitlines()[1]  # duplicate first data record
cases = [
    ('T01', 'Normal supplied practice input', 'Accept 24 records with all required fields and unique IDs.', *validate_csv_text(source_text), 'evidence/validation-run.txt; T01'),
    ('T02', 'Empty input (synthetic fixture)', 'Reject empty input with a clear message.', *validate_csv_text(''), 'evidence/validation-run.txt; T02'),
    ('T03', 'Duplicate document_id (synthetic fixture)', 'Reject duplicate document_id with a clear message.', *validate_csv_text(duplicate_fixture), 'evidence/validation-run.txt; T03'),
]
# Pass/fail is judged against the expected behavior, not whether the input itself is accepted.
rows = []
log_lines = ['TASK 01 VALIDATION RUN', 'Method: Python standard-library CSV checks.', 'Synthetic negative fixtures are in-memory only.', '']
for test_id, case, expected, accepted, observed, evidence in cases:
    if test_id == 'T01':
        passed = accepted and observed.startswith('ACCEPTED: 24 records')
    else:
        passed = (not accepted) and observed.startswith('REJECTED:')
    status = 'PASS' if passed else 'FAIL'
    rows.append({'test_id': test_id, 'test_case': case, 'expected': expected, 'observed': observed, 'pass_fail': status, 'evidence': evidence})
    log_lines.append(f'{test_id} | {case}\nExpected: {expected}\nObserved: {observed}\nResult: {status}\nEvidence: {evidence}\n')

RESULT.parent.mkdir(parents=True, exist_ok=True)
with RESULT.open('w', encoding='utf-8', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=['test_id','test_case','expected','observed','pass_fail','evidence'])
    writer.writeheader(); writer.writerows(rows)
LOG.parent.mkdir(parents=True, exist_ok=True)
LOG.write_text('\n'.join(log_lines) + f'\nSummary: {sum(r["pass_fail"] == "PASS" for r in rows)}/{len(rows)} validation cases passed.\n', encoding='utf-8')
print('\n'.join(log_lines))
print(f'Summary: {sum(r["pass_fail"] == "PASS" for r in rows)}/{len(rows)} validation cases passed.')
