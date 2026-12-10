# Student_management_system
A Student Management System built with Python and SQLite to add, view, search, update and delete student records.

# Student Management System

A command-line application built with Python and SQLite to manage student records.

## Objective

To build an easy-to-use system that stores and manages student information, while practising Python programming and basic database operations (Create, Read, Update, Delete).

## Features

- Add a new student (name, age, course)
- View all students
- Search students by name
- Update a student's age and course
- Delete a student record
- Data stays saved after the program is closed

## Technologies Used

- Python 3
- SQLite (through Python's built-in `sqlite3` module)

## How to Run

1. Install Python 3.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Run:

```bash
python student_management.py
```

No extra libraries or database password are needed. The `students.db` file is created automatically.

## Menu

```
1.Add  2.View  3.Search  4.Update  5.Delete  6.Exit
```

## Future Improvements

- Graphical user interface
- Student marks and attendance
- Export records to CSV
