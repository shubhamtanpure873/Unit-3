"""Permanent storage: JSON for the database, CSV export, text report cards."""
import csv
import json
import os

from .records import student_summary
from .validators import SUBJECTS


def save_data(records, path):
    """Write all records to a JSON file (creates folders if needed)."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2)
    os.replace(tmp, path)                  # atomic: never leaves a half-written file
    return len(records)


def load_data(path):
    """Load records. A missing file means 'no data yet'; a corrupt file raises ValueError."""
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError as err:
        raise ValueError(f"Data file {path!r} is corrupted: {err.msg}")
    if not isinstance(data, dict):
        raise ValueError(f"Data file {path!r} has an unexpected format.")
    return data


def append_log(path, line):
    """Append one line to a text log (e.g. an audit trail)."""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "a", encoding="utf-8") as f:
        f.write(line.rstrip("\n") + "\n")


def export_csv(records, path):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["roll", "name", "department", "semester", *SUBJECTS, "average", "grade", "attendance_%"])
        for roll, rec in sorted(records.items()):
            avg, grade, att = student_summary(rec)
            w.writerow([roll, rec["name"], rec["department"], rec["semester"],
                        *[rec["marks"][s] for s in SUBJECTS], avg, grade, att])
    return path
