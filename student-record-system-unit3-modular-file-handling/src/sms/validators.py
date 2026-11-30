"""Input validation helpers. Each raises ValueError with a clear message."""

SUBJECTS = ["Mathematics", "Science", "English", "Computer Science"]


class RecordNotFoundError(KeyError):
    """Raised when a roll number does not exist."""


class DuplicateRecordError(Exception):
    """Raised when a roll number already exists."""


def validate_roll(roll):
    roll = str(roll).strip()
    if not roll or not roll.isalnum():
        raise ValueError("Roll number must be non-empty and contain only letters/digits.")
    return roll


def validate_marks(value):
    """Return marks as float in 0..100 or raise ValueError."""
    try:
        marks = float(value)
    except (TypeError, ValueError):
        raise ValueError(f"Marks must be a number, got {value!r}.")
    if not 0 <= marks <= 100:
        raise ValueError(f"Marks must be between 0 and 100, got {marks:g}.")
    return marks


def validate_attendance(attended, total):
    """Return (attended, total) as ints with 0 <= attended <= total, total > 0."""
    try:
        attended, total = int(attended), int(total)
    except (TypeError, ValueError):
        raise ValueError("Attendance values must be whole numbers.")
    if total <= 0 or not 0 <= attended <= total:
        raise ValueError("Attendance must satisfy 0 <= attended <= total and total > 0.")
    return attended, total
