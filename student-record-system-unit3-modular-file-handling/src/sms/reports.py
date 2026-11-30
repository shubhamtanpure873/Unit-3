"""Report generation: report cards, class summary."""
import os

from .records import calculate_average, student_summary
from .validators import SUBJECTS


def report_card_text(rec):
    avg, grade, att = student_summary(rec)
    marks = rec["marks"]
    lines = ["=" * 44, "            STUDENT REPORT CARD", "=" * 44,
             f"Roll No    : {rec['roll']}", f"Name       : {rec['name']}",
             f"Department : {rec['department']}   Semester: {rec['semester']}", "-" * 44]
    for i, (subject, mark) in enumerate(marks.items(), start=1):
        lines.append(f"{i}. {subject:<20}{mark:>8.1f}")
    lines += ["-" * 44, f"Total      : {sum(marks.values()):.1f} / {100 * len(marks)}",
              f"Average    : {avg:.2f}", f"Grade      : {grade}",
              f"Attendance : {att:.2f}%  ({rec['attendance']['attended']}/{rec['attendance']['total']})",
              f"Result     : {'PASS' if min(marks.values()) >= 35 and avg >= 50 else 'FAIL'}",
              "=" * 44]
    return "\n".join(lines)


def generate_report(rec, folder="reports"):
    """Write a report card text file and return its path."""
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, f"report_{rec['roll']}.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(report_card_text(rec) + "\n")
    return path


def class_summary(records):
    """Return a dict of overall statistics, or None if there are no records."""
    if not records:
        return None
    rows = [(r, *student_summary(r)) for r in records.values()]
    averages = [a for _, a, _, _ in rows]
    top = max(rows, key=lambda x: x[1])
    low = min(rows, key=lambda x: x[1])
    subject_avg = {s: round(calculate_average(r["marks"][s] for r in records.values()), 2) for s in SUBJECTS}
    return {"students": len(rows), "class_average": round(calculate_average(averages), 2),
            "topper": (top[0]["name"], top[1]), "lowest": (low[0]["name"], low[1]),
            "subject_averages": subject_avg}
