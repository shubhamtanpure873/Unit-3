# 2. Algorithm Collection

**Student registration** — validate roll (alphanumeric, non-empty) → reject duplicate → validate name, department, semester (1–8) → validate each of 4 marks (0–100) → validate attendance (0 ≤ attended ≤ total, total > 0) → build record → save.

**Record searching** — strip roll → if not in records raise RecordNotFoundError → return record.

**Marks calculation** — `average = sum(marks) / len(marks)`; empty list → 0.

**Grade generation** — walk the thresholds 90, 80, 70, 60, 50 from highest to lowest; return the first grade whose threshold is met; otherwise F.

**Attendance calculation** — validate → `attended × 100 / total` rounded to 2 decimals.

**Update** — find record → for each changed field validate and replace (marks are changed per subject; unknown subject → error).

**Delete** — find record (error if missing) → remove → save.

**Student report generation** — compute total, average, grade, attendance, result → format text → write `reports/report_<roll>.txt`.

**Save data** — create folder → write JSON to `file.tmp` → atomically replace `file`.

**Load data** — open file → missing: return `{}` → invalid JSON or wrong type: raise ValueError → else return dict.
