# Student Management System

## Overview
A menu-driven Python CLI application to manage student records using basic CRUD operations (Create, Read, Update, Delete).

## Features
- Insert new student records.
- Display all registered students.
- Update student details using Student ID.
- Delete student records using Student ID.
- Search for students through ID-based update and delete operations.
- Handle empty student lists.
- Interactive menu-driven interface.

## Technologies Used
- Python 3
- No external libraries required.

## Concepts Practiced
- Variables and data types
- Lists and dictionaries
- Nested data structures
- Loops (`for`, `while`)
- Conditional statements (`if`, `elif`, `else`)
- Functions and parameters
- Return statements
- Boolean variables
- List methods (`append()`, `remove()`)
- CRUD operations
- Menu-driven programming

## Project Structure
```text
student_management_system/
├── student_manager.py
└── README.md
```

## How to Run

Navigate to the repository root and execute:

```bash
python 06-mini-projects/student_management_system/student_manager.py
```

## Application Menu

```text
================================
     STUDENT MANAGEMENT SYSTEM
================================
1. Insert Student
2. Display Students
3. Update Student
4. Delete Student
0. Exit
================================
```

## Current Limitations
- Student records are stored in memory and are lost when the application exits.
- Input validation is not implemented.
- Duplicate student IDs are not prevented.
- No database integration.

## Future Improvements
- Implement JSON-based file storage.
- Load existing student records when the application starts.
- Add input validation and exception handling.
- Prevent duplicate student IDs.
- Introduce automated testing.

## Learning Outcome
Built a menu-driven application using Python functions, lists and dictionaries. Practiced CRUD operations, Boolean-based search logic, and organizing code into reusable functions.