# 8. Testing Report

`python -m unittest discover -s tests -v` → **20 tests, all pass.**

| Type | Tests | Examples | Result |
|------|-------|----------|--------|
| Unit | Validators, average, grade, attendance | `validate_marks("abc")` raises; `calculate_attendance(1, 3) = 33.33` | Pass |
| Module | add/search/update/delete, summary, class summary | Duplicate add raises and leaves db unchanged; unknown subject rejected | Pass |
| File | save/load round trip, missing file, corrupt JSON, wrong structure, no leftover `.tmp`, log append, report + CSV | Missing file → `{}`; `[1, 2]` in file → ValueError | Pass |
| Exception | Every error in the exception report | See `TestModules`, `TestFiles` | Pass |
| Boundary | Marks 0 / 100 / −0.1 / 100.1; grades at 90, 89.99, 80, 70, 60, 50, 49.99; attendance 10/10, 11/10, 0/0 | All as expected | Pass |
| Integration | Whole menu flow through `main()`: bad choice, bad marks, duplicate, update, missing delete, save on exit, reload | Final JSON contains the one valid student with updated marks | Pass |

## Manual verification
Aarav Patil: marks 88, 92, 95, 90 → total 365 → average 91.25 → A+; attendance 46/50 = 92.00 %. Matches `reports/report_101.txt`.
Diya Joshi (original): 45, 52, 38, 60 → average 48.75 → F → FAIL.

## Debugging notes
- Report-card PASS rule initially looked only at the lowest subject; a student with average 48.75 would pass while graded F. The rule now also requires average ≥ 50 and a test covers it.
- A corrupt file would have been overwritten on exit; it is now backed up as `.corrupt` first.
