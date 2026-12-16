# 00.1 — Python Syntax and Indentation

## Objective
Understand Python's basic syntax, program structure, indentation rules, and conditional execution through a practical student information program.

## Concepts Covered

### 1. Python Syntax
- Writing basic Python statements.
- Understanding program execution.
- Using comments to organize code.

### 2. Indentation
- Indentation defines code blocks in Python.
- Python conventionally uses four spaces for each indentation level.
- Correct indentation is essential when writing conditional statements.

### 3. Input and Output
- `input()` for accepting user information.
- `print()` for displaying information.
- Using newline characters (`\n`) for formatted output.

### 4. Type Conversion
- Converting age input from string to integer using `int()`.

### 5. Conditional Statements
- Using `if-else` for decision-making.
- Applying comparison operators (`>=`).
- Executing different code blocks based on conditions.

## Practical Exercise

**Student Information and Voting Eligibility Checker**

Developed a Python program that:
- Accepts the student's name, age, and department.
- Displays the collected student information.
- Checks voting eligibility based on age.
- Displays the appropriate eligibility status.

### Sample Output

```text
Enter your name: Arvind
Enter your age: 19
Enter your department: CSE

-------STUDENT INFORMATION-------
Name: Arvind
Age: 19
Department: CSE

Voting Eligibility Status: Eligible
```

## File Structure

```text
00.1-syntax-and-indentation/
├── basics.py
└── README.md
```

## How to Run

```bash
python basics.py
```

## Learning Outcomes
- Understood Python's basic syntax and indentation.
- Practised accepting and displaying user input.
- Applied type conversion to numerical input.
- Implemented conditional logic using `if-else`.
- Developed a basic interactive Python program.

## Current Limitations
- The program expects valid numerical input for age.
- Input validation and exception handling are not implemented.

## Status
Completed

**Next Topic:** 00.2 — Variables and Data Types
