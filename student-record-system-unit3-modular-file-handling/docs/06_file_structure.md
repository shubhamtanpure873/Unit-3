# 6. File Structure and Formats

```
data/students.json     JSON object: roll -> student record (pretty printed, indent 2)
data/activity.log       one line per change:  ADD 101 / UPDATE 102 Science / DELETE 103
reports/report_<roll>.txt   text report card
reports/students.csv    roll,name,department,semester,<4 subjects>,average,grade,attendance_%
data/students.json.corrupt  only created if the database file was damaged
```
Operations: **create** (`save_data` makes folders/files), **read** (`load_data`), **append** (`append_log`), **update** (modify record, then rewrite JSON atomically).
