"""Build a document inventory from the supplied fictional practice CSV."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'input' / 'practice-data.csv'
OUTPUT = ROOT / 'output' / 'document-inventory.csv'
REQUIRED = ['document_id', 'section', 'text', 'question', 'expected_answer']

with SOURCE.open('r', encoding='utf-8-sig', newline='') as f:
    reader = csv.DictReader(f)
    if reader.fieldnames != REQUIRED:
        raise SystemExit(f'Invalid header. Expected {REQUIRED}; got {reader.fieldnames}')
    rows = list(reader)

seen = set()
for n, row in enumerate(rows, start=2):
    if any(not (row.get(k) or '').strip() for k in REQUIRED):
        raise SystemExit(f'Missing required value at CSV row {n}')
    if row['document_id'] in seen:
        raise SystemExit(f'Duplicate document_id: {row["document_id"]}')
    seen.add(row['document_id'])

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
with OUTPUT.open('w', encoding='utf-8', newline='') as f:
    fields = ['document_id', 'section', 'document_text', 'question', 'expected_answer', 'source_file', 'record_status']
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    for row in rows:
        writer.writerow({
            'document_id': row['document_id'],
            'section': row['section'],
            'document_text': row['text'],
            'question': row['question'],
            'expected_answer': row['expected_answer'],
            'source_file': 'input/practice-data.csv',
            'record_status': 'included',
        })
print(f'PASS: created {OUTPUT.relative_to(ROOT)} with {len(rows)} records; {len(seen)} unique IDs.')
