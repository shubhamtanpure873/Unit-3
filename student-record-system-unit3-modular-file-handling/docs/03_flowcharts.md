# 3. Flowcharts

## Student Registration
```mermaid
flowchart TD
    A([Start]) --> B[/Read roll, name, dept, semester, marks, attendance/]
    B --> C{Roll valid?}
    C -- No --> X[/Show error/] --> Z([End])
    C -- Yes --> D{Roll exists?}
    D -- Yes --> X
    D -- No --> E{Name, dept, semester valid?}
    E -- No --> X
    E -- Yes --> F{All marks 0-100?}
    F -- No --> X
    F -- Yes --> G{Attendance valid?}
    G -- No --> X
    G -- Yes --> H[Add record to dictionary]
    H --> I[save_data]
    I --> J[/Registered/] --> Z
```

## Student Search
```mermaid
flowchart TD
    A([Start]) --> B[/Read roll/] --> C{roll in records?}
    C -- No --> D[/RecordNotFound error message/] --> Z([End])
    C -- Yes --> E[/Display details, average, grade, attendance/] --> Z
```

## Update Record
```mermaid
flowchart TD
    A([Start]) --> B[/Read roll, subject, new marks/] --> C{Record exists?}
    C -- No --> X[/Error/] --> Z([End])
    C -- Yes --> D{Subject known?}
    D -- No --> X
    D -- Yes --> E{Marks 0-100?}
    E -- No --> X
    E -- Yes --> F[Replace marks] --> G[save_data] --> H[/Updated/] --> Z
```

## Delete Record
```mermaid
flowchart TD
    A([Start]) --> B[/Read roll/] --> C{Record exists?}
    C -- No --> X[/Error/] --> Z([End])
    C -- Yes --> D[Remove record] --> E[save_data] --> F[/Deleted/] --> Z
```

## Save Data
```mermaid
flowchart TD
    A([Start]) --> B[Create folder if missing]
    B --> C[Write JSON to file.tmp]
    C --> D[Replace file with file.tmp]
    D --> E[Return record count] --> Z([End])
```

## Load Data
```mermaid
flowchart TD
    A([Start]) --> B{File exists?}
    B -- No --> C[Return empty dict] --> Z([End])
    B -- Yes --> D{Valid JSON object?}
    D -- No --> E[Raise ValueError] --> F[main: keep file as .corrupt, start empty] --> Z
    D -- Yes --> G[Return records] --> Z
```

## Generate Report Card
```mermaid
flowchart TD
    A([Start]) --> B[/Read roll/] --> C{Record exists?}
    C -- No --> X[/Error/] --> Z([End])
    C -- Yes --> D[Total, average, grade, attendance %]
    D --> E{min mark >= 35 and avg >= 50?}
    E -- Yes --> F[Result = PASS]
    E -- No --> G[Result = FAIL]
    F --> H[Write reports/report_roll.txt]
    G --> H
    H --> I[/Display report card/] --> Z
```
