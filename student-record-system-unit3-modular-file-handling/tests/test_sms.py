import csv, json, os, sys, tempfile, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from sms import records as r, reports, storage
from sms.validators import (DuplicateRecordError, RecordNotFoundError, SUBJECTS,
                            validate_attendance, validate_marks, validate_roll)


def sample():
    db = {}
    r.add_student(db, "101", "aarav patil", "cse", 3, [88, 92, 95, 90], 46, 50)
    r.add_student(db, "102", "diya joshi", "cse", 3, [45, 52, 38, 60], 35, 50)
    return db


class TestValidators(unittest.TestCase):                      # unit tests
    def test_marks_boundaries(self):
        self.assertEqual(validate_marks(0), 0.0)
        self.assertEqual(validate_marks("100"), 100.0)
        for bad in (-0.1, 100.1, "abc", None, ""):
            with self.assertRaises(ValueError):
                validate_marks(bad)

    def test_roll(self):
        self.assertEqual(validate_roll(" 101 "), "101")
        for bad in ("", "  ", "10 1", "a-b"):
            with self.assertRaises(ValueError):
                validate_roll(bad)

    def test_attendance(self):
        self.assertEqual(validate_attendance("10", "10"), (10, 10))
        for a, t in ((11, 10), (-1, 10), (0, 0), ("x", 5)):
            with self.assertRaises(ValueError):
                validate_attendance(a, t)


class TestCalculations(unittest.TestCase):
    def test_average_builtin_sum_len(self):
        self.assertEqual(r.calculate_average([80, 90]), 85)
        self.assertEqual(r.calculate_average([]), 0.0)

    def test_grade_boundaries(self):
        for avg, g in ((100, "A+"), (90, "A+"), (89.99, "A"), (80, "A"), (70, "B"), (60, "C"),
                       (50, "D"), (49.99, "F"), (0, "F")):
            self.assertEqual(r.calculate_grade(avg), g)

    def test_attendance_pct(self):
        self.assertEqual(r.calculate_attendance(46, 50), 92.0)
        self.assertEqual(r.calculate_attendance(1, 3), 33.33)


class TestModules(unittest.TestCase):                         # module tests
    def test_add_search(self):
        db = sample()
        self.assertEqual(r.search_student(db, "101")["name"], "Aarav Patil")
        self.assertEqual(list(db["101"]["marks"]), SUBJECTS)

    def test_duplicate_and_missing(self):
        db = sample()
        with self.assertRaises(DuplicateRecordError):
            r.add_student(db, "101", "x", "cse", 1, [1, 2, 3, 4], 1, 1)
        with self.assertRaises(RecordNotFoundError):
            r.search_student(db, "999")
        with self.assertRaises(RecordNotFoundError):
            r.delete_student(db, "999")

    def test_invalid_add(self):
        db = {}
        with self.assertRaises(ValueError):
            r.add_student(db, "1", "x", "cse", 9, [1, 2, 3, 4], 1, 1)       # semester
        with self.assertRaises(ValueError):
            r.add_student(db, "1", "x", "cse", 1, [1, 2, 3], 1, 1)          # mark count
        with self.assertRaises(ValueError):
            r.add_student(db, "1", "x", "cse", 1, [1, 2, 3, 101], 1, 1)     # range
        with self.assertRaises(ValueError):
            r.add_student(db, "1", " ", "cse", 1, [1, 2, 3, 4], 1, 1)       # name
        self.assertEqual(db, {})                                            # nothing half-added

    def test_update_delete(self):
        db = sample()
        r.update_student(db, "102", marks={"Science": 75}, department="it")
        self.assertEqual(db["102"]["marks"]["Science"], 75.0)
        self.assertEqual(db["102"]["department"], "IT")
        with self.assertRaises(ValueError):
            r.update_student(db, "102", marks={"Science": 101})
        with self.assertRaises(ValueError):
            r.update_student(db, "102", marks={"Art": 50})
        with self.assertRaises(ValueError):
            r.update_student(db, "102", grade="x")
        r.delete_student(db, "102")
        self.assertNotIn("102", db)

    def test_summary_and_report_text(self):
        db = sample()
        avg, grade, att = r.student_summary(db["101"])
        self.assertEqual((avg, grade, att), (91.25, "A+", 92.0))
        text = reports.report_card_text(db["102"])
        self.assertIn("FAIL", text)                     # average 48.75 < 50
        self.assertIn("PASS", reports.report_card_text(db["101"]))

    def test_class_summary(self):
        self.assertIsNone(reports.class_summary({}))
        s = reports.class_summary(sample())
        self.assertEqual(s["students"], 2)
        self.assertEqual(s["topper"][0], "Aarav Patil")


class TestFiles(unittest.TestCase):                           # file tests
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.tmp.name, "data", "students.json")

    def tearDown(self):
        self.tmp.cleanup()

    def test_round_trip_creates_folder(self):
        db = sample()
        self.assertEqual(storage.save_data(db, self.path), 2)
        self.assertEqual(storage.load_data(self.path), db)

    def test_missing_file_is_empty(self):
        self.assertEqual(storage.load_data(self.path), {})

    def test_corrupt_file(self):
        os.makedirs(os.path.dirname(self.path))
        with open(self.path, "w") as f:
            f.write("{not json")
        with self.assertRaises(ValueError):
            storage.load_data(self.path)

    def test_wrong_structure(self):
        os.makedirs(os.path.dirname(self.path))
        with open(self.path, "w") as f:
            json.dump([1, 2], f)
        with self.assertRaises(ValueError):
            storage.load_data(self.path)

    def test_no_temp_file_left(self):
        storage.save_data(sample(), self.path)
        self.assertEqual(os.listdir(os.path.dirname(self.path)), ["students.json"])

    def test_append_log(self):
        log = os.path.join(self.tmp.name, "a.log")
        storage.append_log(log, "ADD 1"); storage.append_log(log, "ADD 2")
        with open(log) as f:
            self.assertEqual(f.read().split("\n")[:2], ["ADD 1", "ADD 2"])

    def test_report_and_csv(self):
        db = sample()
        p = reports.generate_report(db["101"], os.path.join(self.tmp.name, "reports"))
        self.assertTrue(os.path.basename(p) == "report_101.txt" and os.path.getsize(p) > 0)
        c = storage.export_csv(db, os.path.join(self.tmp.name, "reports", "s.csv"))
        with open(c) as f:
            rows = list(csv.reader(f))
        self.assertEqual(len(rows), 3)
        self.assertEqual(rows[0][:4], ["roll", "name", "department", "semester"])


class TestIntegration(unittest.TestCase):                     # integration test
    def test_menu_flow_persists_and_survives_errors(self):
        import builtins, io, contextlib
        import main as app
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "s.json")
            answers = iter(["x", "1", "201", "Meera Naik", "IT", "2", "80", "abc", "75", "90", "85", "40", "50",
                            "1", "201", "A", "B", "1", "1", "1", "1", "1", "1", "1",
                            "3", "201", "Science", "150", "3", "201", "Science", "85",
                            "4", "999", "9"])
            old = builtins.input
            builtins.input = lambda p="": next(answers)
            try:
                with contextlib.redirect_stdout(io.StringIO()) as out:
                    db = app.main(path)
            finally:
                builtins.input = old
            text = out.getvalue()
            self.assertIn("Invalid choice", text)
            self.assertIn("Marks must be a number", text)
            self.assertIn("already exists", text)
            self.assertIn("between 0 and 100", text)
            self.assertIn("No student with roll number", text)
            self.assertEqual(list(storage.load_data(path)), ["201"])
            self.assertEqual(db["201"]["marks"]["Science"], 85.0)


if __name__ == "__main__":
    unittest.main()
