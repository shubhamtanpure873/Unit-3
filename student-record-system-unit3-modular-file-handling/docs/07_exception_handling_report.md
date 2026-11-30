# 7. Exception Handling Report

| Runtime error | Detected by | Response | Program continues? |
|---------------|-------------|----------|--------------------|
| Invalid marks (text, <0, >100) | `validate_marks` → ValueError | Message; re-prompt during registration, error on update | Yes |
| Missing student record | `RecordNotFoundError` | "No student with roll number '999'." | Yes |
| Incorrect roll number (empty, spaces, symbols) | `validate_roll` → ValueError | Message, nothing is saved | Yes |
| Duplicate roll number | `DuplicateRecordError` | "Roll number 101 already exists." | Yes |
| Invalid semester / attendance | ValueError | Message, nothing is added | Yes |
| Missing data file | `FileNotFoundError` caught in `load_data` | Start with an empty database | Yes |
| Corrupt data file | `json.JSONDecodeError` → ValueError | File renamed `.corrupt`, message, empty database | Yes |
| Disk / permission problem | `OSError` caught in `main` | "File error: …" | Yes |
| Invalid menu choice | `else` branch | "Invalid choice. Enter a number from 1 to 9." | Yes |

Design points: validation happens **before** a record is changed, so a failed operation never leaves half-written data; saving uses a temporary file and `os.replace`. Evidence: `screenshots/04_exception_handling.png`, `05_corrupt_file_recovery.png`, `tests/test_sms.py`.
