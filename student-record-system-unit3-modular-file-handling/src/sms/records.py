"""Core student-record functions (add, search, update, delete, grade, average)."""
from .validators import (SUBJECTS, DuplicateRecordError, RecordNotFoundError,
                         validate_attendance, validate_marks, validate_roll)


def calculate_average(marks):
    """Average of a list/dict-values of marks; 0.0 for an empty list."""
    marks = list(marks)
    return sum(marks) / len(marks) if marks else 0.0


def calculate_grade(average):
    """Return a letter grade for an average between 0 and 100."""
    for limit, grade in ((90, "A+"), (80, "A"), (70, "B"), (60, "C"), (50, "D")):
        if average >= limit:
            return grade
    return "F"


def calculate_attendance(attended, total):
    """Attendance percentage rounded to 2 decimals."""
    attended, total = validate_attendance(attended, total)
    return round(attended * 100 / total, 2)


def add_student(records, roll, name, department, semester, marks, attended, total):
    """Add a student. `marks` is a list in the same order as SUBJECTS."""
    roll = validate_roll(roll)
    if roll in records:
        raise DuplicateRecordError(f"Roll number {roll} already exists.")
    if not name.strip() or not department.strip():
        raise ValueError("Name and department cannot be empty.")
    if not 1 <= int(semester) <= 8:
        raise ValueError("Semester must be between 1 and 8.")
    if len(marks) != len(SUBJECTS):
        raise ValueError(f"Exactly {len(SUBJECTS)} marks are required.")
    checked = [validate_marks(m) for m in marks]
    attended, total = validate_attendance(attended, total)
    records[roll] = {
        "roll": roll, "name": name.strip().title(),
        "department": department.strip().upper(), "semester": int(semester),
        "marks": dict(zip(SUBJECTS, checked)),
        "attendance": {"attended": attended, "total": total},
    }
    return records[roll]


def search_student(records, roll):
    roll = str(roll).strip()
    if roll not in records:
        raise RecordNotFoundError(f"No student with roll number {roll!r}.")
    return records[roll]


def update_student(records, roll, **changes):
    """Update name, department, semester, marks (dict subject->value) or attendance (tuple)."""
    rec = search_student(records, roll)
    for field, value in changes.items():
        if field in ("name", "department"):
            if not str(value).strip():
                raise ValueError(f"{field} cannot be empty.")
            rec[field] = value.strip().title() if field == "name" else value.strip().upper()
        elif field == "semester":
            if not 1 <= int(value) <= 8:
                raise ValueError("Semester must be between 1 and 8.")
            rec[field] = int(value)
        elif field == "marks":
            for subject, mark in value.items():
                if subject not in rec["marks"]:
                    raise ValueError(f"Unknown subject {subject!r}.")
                rec["marks"][subject] = validate_marks(mark)
        elif field == "attendance":
            a, t = validate_attendance(*value)
            rec["attendance"] = {"attended": a, "total": t}
        else:
            raise ValueError(f"Cannot update field {field!r}.")
    return rec


def delete_student(records, roll):
    search_student(records, roll)          # raises if missing
    return records.pop(str(roll).strip())


def student_summary(rec):
    """Return (average, grade, attendance %) for one record."""
    avg = calculate_average(rec["marks"].values())
    att = calculate_attendance(rec["attendance"]["attended"], rec["attendance"]["total"])
    return round(avg, 2), calculate_grade(avg), att
