# 1. Functional Design Document

## Problem understanding
The Unit 2 program kept everything in memory and in one file. Version 3 must (a) divide the work into independent modules, (b) store data permanently and (c) survive user and file errors.

## Independent modules
| Module | Responsibility |
|--------|----------------|
| `validators.py` | Check roll numbers, marks (0–100), attendance; define custom exceptions |
| `records.py` | Add, search, update, delete, average, grade, attendance % |
| `reports.py` | Report card text/file, class statistics |
| `storage.py` | `save_data`, `load_data`, CSV export, activity log |
| `main.py` | Menu, user input, error messages, calls the modules |

## Data model
`records` = `{roll: {roll, name, department, semester, marks{subject: value}, attendance{attended, total}}}` stored as `data/students.json`.

## Grading
A+ ≥ 90, A ≥ 80, B ≥ 70, C ≥ 60, D ≥ 50, else F. Report-card **PASS** requires every subject ≥ 35 and average ≥ 50.

## Persistence rules
- Every add/update/delete is saved immediately; exit saves again.
- Saving writes to a temporary file, then replaces the real file (no half-written data).
- Missing file → empty database. Corrupted file → kept as `.corrupt`, empty database started.

## Folder organization
Source code (`src/`), student data (`data/`), reports (`reports/`), documentation (`docs/`), screenshots (`screenshots/`).
