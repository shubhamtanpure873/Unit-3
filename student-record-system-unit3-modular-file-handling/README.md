# Student Record and Academic Management System — Unit 3 (Version 3)

**Modular Programming and Persistent Data Management**

The system is split into reusable modules, stores records **permanently** in a JSON file, generates report cards and CSV exports, and **keeps running** when users enter invalid data or files are missing/corrupt.

- **Author:** Shubham Tanpure (Roll No. 47)
- **Language:** Python 3.8+ (standard library only)

## Features
Register · Search · Update · Delete · Display · Report card (text file) · Class summary · CSV export · Automatic save after every change · Activity log · Load previous records on start-up

## Run
```bash
python src/main.py
python -m unittest discover -s tests -v      # 20 tests
```
Sample records are included in `data/students.json` so you can try search/report straight away.

## Project structure
```
.
├── README.md
├── src/
│   ├── main.py                 # menu + integration, exception handling
│   └── sms/
│       ├── validators.py       # validation + custom exceptions
│       ├── records.py          # add/search/update/delete, grade, average, attendance
│       ├── reports.py          # report card, class summary
│       └── storage.py          # save_data, load_data, CSV export, log
├── data/                       # students.json (database), activity.log
├── reports/                    # generated report cards and CSV
├── tests/test_sms.py           # unit, module, file, exception, boundary, integration tests
├── docs/                       # design, algorithms, flowcharts, pseudocode, reports
└── screenshots/                # PNG + text output
```

## Built-in functions used
`sum()`, `max()`, `min()`, `len()`, `sorted()`, `zip()`, `enumerate()` — see `records.py`, `reports.py`, `storage.py`.

## Exception handling
Invalid marks, missing student records, incorrect roll numbers, missing files and invalid menu choices are all handled — the application never crashes (see `docs/07_exception_handling_report.md`).

## Screenshots
![Register and save](screenshots/01_register_and_save.png)
![Load, search, report](screenshots/02_load_search_report.png)
![Update, delete](screenshots/03_update_delete_log.png)
![Exception handling](screenshots/04_exception_handling.png)
![Corrupt file recovery](screenshots/05_corrupt_file_recovery.png)
