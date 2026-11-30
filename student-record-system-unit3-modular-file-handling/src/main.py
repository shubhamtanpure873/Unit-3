"""Student Record and Academic Management System - Unit 3 (menu application)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sms import records as rec_mod
from sms import reports, storage
from sms.validators import SUBJECTS, DuplicateRecordError, RecordNotFoundError

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_FILE = os.path.join(BASE, "data", "students.json")
REPORT_DIR = os.path.join(BASE, "reports")

MENU = ["1. Register student", "2. Search student", "3. Update student", "4. Delete student",
        "5. Display all students", "6. Generate report card", "7. Class summary",
        "8. Export CSV", "9. Save and exit"]


def ask_marks():
    marks = []
    for subject in SUBJECTS:
        while True:
            try:
                marks.append(rec_mod.validate_marks(input(f"Marks in {subject} (0-100): ")))
                break
            except ValueError as err:
                print(f"  ! {err}")
    return marks


def show_table(records):
    if not records:
        print("  No records available.")
        return
    print(f"{'Roll':<7}{'Name':<18}{'Dept':<7}{'Avg':>7}  Grade  Att%")
    print("-" * 50)
    for roll, rec in sorted(records.items()):
        avg, grade, att = rec_mod.student_summary(rec)
        print(f"{roll:<7}{rec['name']:<18}{rec['department']:<7}{avg:>7.2f}  {grade:<5} {att:>5.1f}")


def main(data_file=DATA_FILE):
    log_file = os.path.join(os.path.dirname(data_file), "activity.log")
    try:
        records = storage.load_data(data_file)
        print(f"Loaded {len(records)} record(s) from {os.path.basename(data_file)}.")
    except ValueError as err:
        backup = data_file + ".corrupt"
        os.replace(data_file, backup)          # keep the damaged file instead of overwriting it
        print(f"! {err}\n  Damaged file kept as {os.path.basename(backup)}. Starting with an empty database.")
        records = {}

    while True:
        print("\n===== Student Record Management System (v3) =====")
        print("\n".join(MENU))
        choice = input("Choice (1-9): ").strip()
        try:
            if choice == "1":
                roll = input("Roll number: ")
                name, dept = input("Name: "), input("Department: ")
                sem = input("Semester (1-8): ")
                marks = ask_marks()
                attended, total = input("Classes attended: "), input("Total classes: ")
                rec_mod.add_student(records, roll, name, dept, sem, marks, attended, total)
                storage.save_data(records, data_file)
                storage.append_log(log_file, f"ADD {roll}")
                print("  Student registered and saved.")
            elif choice == "2":
                rec = rec_mod.search_student(records, input("Roll number: "))
                avg, grade, att = rec_mod.student_summary(rec)
                print(f"  {rec['name']} | {rec['department']} | Sem {rec['semester']}")
                for s, m in rec["marks"].items():
                    print(f"    {s:<18}{m:>6.1f}")
                print(f"  Average {avg:.2f} | Grade {grade} | Attendance {att:.2f}%")
            elif choice == "3":
                roll = input("Roll number: ")
                subject = input(f"Subject to change {SUBJECTS}: ").strip()
                new = input("New marks: ")
                rec_mod.update_student(records, roll, marks={subject: new})
                storage.save_data(records, data_file)
                storage.append_log(log_file, f"UPDATE {roll} {subject}")
                print("  Record updated and saved.")
            elif choice == "4":
                roll = input("Roll number: ")
                removed = rec_mod.delete_student(records, roll)
                storage.save_data(records, data_file)
                storage.append_log(log_file, f"DELETE {roll}")
                print(f"  Deleted {removed['name']}.")
            elif choice == "5":
                show_table(records)
            elif choice == "6":
                rec = rec_mod.search_student(records, input("Roll number: "))
                path = reports.generate_report(rec, REPORT_DIR)
                print(reports.report_card_text(rec))
                print(f"  Saved to reports/{os.path.basename(path)}")
            elif choice == "7":
                s = reports.class_summary(records)
                if s is None:
                    print("  No records available.")
                else:
                    print(f"  Students: {s['students']} | Class average: {s['class_average']}")
                    print(f"  Topper: {s['topper'][0]} ({s['topper'][1]}) | Lowest: {s['lowest'][0]} ({s['lowest'][1]})")
                    for subj, avg in s["subject_averages"].items():
                        print(f"    {subj:<18}{avg:>6.2f}")
            elif choice == "8":
                path = storage.export_csv(records, os.path.join(REPORT_DIR, "students.csv"))
                print(f"  Exported to reports/{os.path.basename(path)}")
            elif choice == "9":
                storage.save_data(records, data_file)
                print("Data saved. Goodbye!")
                return records
            else:
                print("  ! Invalid choice. Enter a number from 1 to 9.")
        except (ValueError, DuplicateRecordError, RecordNotFoundError) as err:
            print(f"  ! {err.args[0] if err.args else err}")
        except OSError as err:
            print(f"  ! File error: {err}")


if __name__ == "__main__":
    main()
