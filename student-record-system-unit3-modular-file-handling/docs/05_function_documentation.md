# 5. Function Documentation

| Function | Module | Purpose | Raises |
|----------|--------|---------|--------|
| `validate_roll(roll)` | validators | Strip and check roll number | ValueError |
| `validate_marks(value)` | validators | Convert to float in 0–100 | ValueError |
| `validate_attendance(attended, total)` | validators | Check 0 ≤ attended ≤ total, total > 0 | ValueError |
| `calculate_average(marks)` | records | Mean using `sum()` / `len()` | – |
| `calculate_grade(average)` | records | Letter grade | – |
| `calculate_attendance(attended, total)` | records | Attendance % | ValueError |
| `add_student(records, roll, name, department, semester, marks, attended, total)` | records | Create record | ValueError, DuplicateRecordError |
| `search_student(records, roll)` | records | Return record | RecordNotFoundError |
| `update_student(records, roll, **changes)` | records | Change name/department/semester/marks/attendance | ValueError, RecordNotFoundError |
| `delete_student(records, roll)` | records | Remove and return record | RecordNotFoundError |
| `student_summary(rec)` | records | `(average, grade, attendance %)` | – |
| `report_card_text(rec)` | reports | Formatted report card using `enumerate()` | – |
| `generate_report(rec, folder)` | reports | Save report card file, return path | OSError |
| `class_summary(records)` | reports | Class average, topper (`max`), lowest (`min`), subject averages | – |
| `save_data(records, path)` | storage | Atomic JSON save | OSError |
| `load_data(path)` | storage | Load JSON; `{}` if missing | ValueError |
| `append_log(path, line)` | storage | Append activity line | OSError |
| `export_csv(records, path)` | storage | Write CSV (uses `sorted()`, `zip`) | OSError |
