# 4. Pseudocode

```
FUNCTION add_student(records, roll, name, dept, sem, marks, attended, total)
    roll <- validate_roll(roll)
    IF roll IN records THEN RAISE DuplicateRecordError
    IF name or dept empty OR sem NOT IN 1..8 THEN RAISE ValueError
    IF LENGTH(marks) != LENGTH(SUBJECTS) THEN RAISE ValueError
    checked <- [validate_marks(m) FOR m IN marks]
    (attended, total) <- validate_attendance(attended, total)
    records[roll] <- {profile built with ZIP(SUBJECTS, checked)}

FUNCTION validate_marks(v)
    TRY convert v to number  CATCH -> RAISE ValueError
    IF v < 0 OR v > 100 THEN RAISE ValueError
    RETURN v

FUNCTION calculate_average(marks): IF empty RETURN 0 ELSE RETURN SUM(marks)/LENGTH(marks)
FUNCTION calculate_grade(avg): check 90,80,70,60,50 in order, else "F"
FUNCTION calculate_attendance(a, t): validate; RETURN ROUND(a*100/t, 2)

FUNCTION save_data(records, path)
    make folder; WRITE JSON to path+".tmp"; RENAME path+".tmp" TO path

FUNCTION load_data(path)
    TRY open and parse JSON
    CATCH FileNotFound  -> RETURN {}
    CATCH JSONError     -> RAISE ValueError("corrupted")
    IF result is not a dict THEN RAISE ValueError
    RETURN result

FUNCTION generate_report(rec, folder)
    (avg, grade, att) <- student_summary(rec)
    result <- "PASS" IF MIN(marks) >= 35 AND avg >= 50 ELSE "FAIL"
    FOR i, (subject, mark) IN ENUMERATE(marks, start=1): add line
    WRITE text to folder/report_<roll>.txt

PROCEDURE main
    TRY records <- load_data()  CATCH ValueError -> keep damaged file; records <- {}
    LOOP
        READ choice
        TRY run the chosen operation, saving after every change
        CATCH ValueError, DuplicateRecordError, RecordNotFoundError -> PRINT message
        CATCH OSError -> PRINT file error
    UNTIL choice = 9
```
