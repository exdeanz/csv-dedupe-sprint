"""Emit the CSV-dedupe Node program as the judged entry text."""

import os
from pathlib import Path

PROGRAM = """import { readFileSync, writeFileSync } from 'node:fs';

// Deduplicate a CSV: header once, exact duplicate rows dropped,
// first occurrence kept, order preserved. A blank line in the middle
// is a data row; one trailing empty line is ignored.
// Single pass, O(n): one read, one Set lookup per row, no sorting.
const id = process.argv[2];
const lines = readFileSync(`/input/${id}.in`, 'utf8').split('\\n');
if (lines.at(-1) === '') lines.pop(); // artifact of the final newline
if (lines.at(-1) === '') lines.pop(); // the single trailing empty line
const seen = new Set(), out = [];
for (const line of lines) if (!seen.has(line)) { seen.add(line); out.push(line); }
writeFileSync(`/output/${id}.out`, out.join('\\n') + (out.length ? '\\n' : ''));
"""


def output_dir():
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))


def write_entry():
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(PROGRAM, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
