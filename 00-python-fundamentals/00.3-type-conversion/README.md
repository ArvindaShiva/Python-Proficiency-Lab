# 00.3 — Type Conversion

## Objective
Understand how to convert values between Python data types using built-in conversion functions and apply these conversions in practical calculations.

## Concepts Covered

### 1. Type Conversion
- Converting values from one data type to another.
- Understanding why type conversion is required.

### 2. Built-in Conversion Functions

| Function | Purpose | Example |
|---|---|---|
| `int()` | Converts to integer | `int("25")` |
| `float()` | Converts to float | `float("9.5")` |
| `str()` | Converts to string | `str(100)` |
| `bool()` | Converts to Boolean | `bool(1)` |

### 3. Input Type Conversion
- Understanding that `input()` returns a string.
- Converting user-provided numerical input into integers before performing arithmetic.

### 4. Conversion After Calculation
- Converting calculated numerical results into strings.
- Assigning converted values back to variables.

## Practical Exercise

**Student Marks Calculator**

Developed a Python program that:
- Accepts three subject marks from the user.
- Converts the input strings into integers.
- Calculates total marks and average marks.
- Converts the calculated total into a string.
- Displays the results and their data types using `type()`.

## File Structure

```text
00.3-type-conversion/
├── type_conversion.py
└── README.md
```

## How to Run

```bash
python type_conversion.py
```

## Learning Outcomes
- Understood Python's built-in type conversion functions.
- Practised converting strings into integers.
- Performed arithmetic operations using converted values.
- Converted calculated results into strings.
- Used `type()` to verify data types.

## Current Limitations
- Input validation and exception handling are not implemented.
- The program expects valid numerical input.

## Status
Completed

**Next Topic:** 00.4 — Input and Output