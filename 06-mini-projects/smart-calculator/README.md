# Smart Calculator 🧮

A menu-driven command-line calculator built using Python. This is my first independent Python mini-project, developed as part of my **Python Proficiency Lab**.

## 🎯 Project Objective

Build a simple calculator that performs fundamental arithmetic operations while practising Python programming fundamentals and function-based programming.

## ✨ Features

The calculator supports six arithmetic operations:

1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Floor Division
6. Modulus

Additional functionality:
- Accepts decimal and integer inputs.
- Uses a menu-driven interface.
- Allows repeated calculations.
- Handles division by zero.
- Validates invalid menu selections.
- Allows users to exit the application.

## 🧠 Python Concepts Practised

| Concept | Application |
|---|---|
| Variables | Store user inputs and choices |
| Data types | Float and string conversion |
| Input/Output | `input()` and `print()` |
| Conditional statements | `if`, `elif`, `else` |
| Loops | `while` |
| Functions | Independent arithmetic operations |
| Parameters and arguments | Passing numbers to functions |
| Return values | Returning calculated results |
| String methods | `strip()` and `upper()` |

## 📂 Project Structure

```text
smart-calculator/
│
├── calculator.py
└── README.md
```

## ⚙️ Requirements

- Python 3.x
- Any Python-compatible code editor or terminal

No external Python packages are required.

## 🚀 How to Run

1. Clone the repository:

```bash
git clone <repository-url>
```

2. Navigate to the project directory:

```bash
cd python-proficiency-lab
```

3. Run the calculator:

```bash
python 06-mini-projects/smart_calculator/calculator.py
```

Adjust the path if your local folder structure differs.

## 🧪 Testing

The following operations and scenarios should be tested manually.

| Test | Input | Expected result |
|---|---|---|
| Addition | 10, 20 | 30 |
| Subtraction | 20, 10 | 10 |
| Multiplication | 5, 4 | 20 |
| Division | 20, 4 | 5 |
| Floor Division | 17, 3 | 5 |
| Modulus | 17, 3 | 2 |
| Division by zero | 10, 0 | Error message |
| Invalid menu choice | 9 | Invalid choice message |
| Continue calculation | Y | Menu repeats |
| Exit | N | Program terminates |

## 🔮 Future Improvements

- Add exception handling for invalid numerical inputs.
- Improve input validation.
- Separate menu handling from the main execution flow.
- Introduce automated unit testing.

## 📚 Learning Takeaway

This project helped me practise Python fundamentals and understand how functions improve code organization, reusability and readability.

**Development approach:** Learn → Implement → Test → Document → Refactor.

Part of my ongoing journey through Python Proficiency Lab.