
# ==========================================
# MODULE 01.1 - LISTS
# ==========================================


# Exercise 1 - Student Marks List
# Demonstrates list creation, indexing, modification and length.

marks = []

for i in range(5):
    mark = int(input("Enter mark: "))
    marks.append(mark)                 # Add mark to the list

print("All Marks:", marks)
print("First Mark:", marks[0])         # Access first element
print("Last Mark:", marks[-1])        # Access last element

marks[1] = 76                         # Modify second element
print("Updated Marks:", marks)
print("Number of Marks:", len(marks))


# Exercise 2 - List Operations
# Demonstrates commonly used built-in list methods.

marks = [85, 90, 76, 95, 88]          # Fresh list for this exercise

marks.append(92)                      # Add element at the end
print("After append:", marks)

marks.insert(2, 80)                   # Insert element at index 2
print("After insert:", marks)

marks.remove(76)                      # Remove first occurrence of 76
print("After remove:", marks)

marks.pop()                           # Remove last element
print("After pop:", marks)

marks.sort()                          # Sort in ascending order
print("After sort:", marks)

marks.reverse()                       # Reverse the list
print("After reverse:", marks)

freq = marks.count(90)                # Count occurrences of 90
print("Frequency of 90:", freq)

print("Index of 95:", marks.index(95)) # Find index of 95


# Exercise 3 - List Slicing
# Demonstrates accessing portions of a list using slicing.

numbers = [10, 20, 30, 40, 50, 60, 70]

print("Elements from index 1 to 3:", numbers[1:4])
print("Last three elements:", numbers[-3:])
print("Alternate elements:", numbers[0::2])
print("Reversed list:", numbers[::-1])
print("Elements from index 2 to 5:", numbers[2:6])


# Exercise 4 - Student Marks Analyzer
# Demonstrates aggregation, counting and manual maximum/minimum.

marks = []

for i in range(5):
    mark = int(input("Enter mark of student " + str(i + 1) + ": "))
    marks.append(mark)

total = 0
count_passed = 0

for mark in marks:
    total += mark                    # Calculate total

    if mark >= 50:
        count_passed += 1             # Count marks greater than or equal to 50

avg = total / len(marks)              # Calculate average

maxi = marks[0]                       # Initialize maximum
mini = marks[0]                       # Initialize minimum

for i in range(1, len(marks)):
    if marks[i] > maxi:
        maxi = marks[i]               # Update maximum

    if marks[i] < mini:
        mini = marks[i]               # Update minimum

print("Total Marks:", total)
print("Average Marks:", avg)
print("Passed:", count_passed)
print("Failed:", len(marks) - count_passed)
print("Highest Mark:", maxi)
print("Lowest Mark:", mini)

marks.sort()                          # Sort marks in ascending order
print("Sorted Marks:", marks)


# Exercise 5 - List Comprehension
# Demonstrates creating new lists using expressions and conditions.

numbers = [10, 15, 20, 25, 30, 35, 40]

squares = [num ** 2 for num in numbers]               # Squares
even = [num for num in numbers if num % 2 == 0]       # Even numbers
great = [num for num in numbers if num > 25]          # Numbers above 25
cube = [num ** 3 for num in numbers if num % 2 != 0]  # Cubes of odd numbers

print("Squares:", squares)
print("Even Numbers:", even)
print("Numbers Greater Than 25:", great)
print("Cubes of Odd Numbers:", cube)


# Exercise 6 - Nested Lists
# Demonstrates accessing and modifying elements in nested lists.

students = [
    ["Arun", 85, 90],
    ["Bala", 78, 88],
    ["Charan", 92, 95]
]

print("Student Records:", students)
print("Second Student:", students[1][0])
print("Third Student's Second Mark:", students[2][2])

students[0][1] = 95                   # Update Arun's first mark

for student in students:
    total = student[1] + student[2]   # Calculate each student's total
    print(student[0], "Total:", total)


# Exercise 7 - Basic List Problem Solving
# Demonstrates list analysis using loops, conditions and comprehension.

marks = [85, 42, 76, 91, 35, 68, 95, 50]

total = 0

for mark in marks:
    total += mark                     # Calculate total

avg = total / len(marks)              # Calculate average

high = marks[0]                       # Initialize highest mark
low = marks[0]                        # Initialize lowest mark
count = 0

for mark in marks:
    if mark > high:
        high = mark                   # Find highest mark

    if mark < low:
        low = mark                    # Find lowest mark

    if mark >= 50:
        count += 1                    # Count passed marks

passed = [mark for mark in marks if mark >= 50]  # Passed marks
failed = [mark for mark in marks if mark < 50]   # Failed marks

passed.sort()                         # Sort passed marks
failed.sort()                         # Sort failed marks

print("Total:", total)
print("Average:", avg)
print("Highest Mark:", high)
print("Lowest Mark:", low)
print("Passed Count:", count)
print("Failed Count:", len(marks) - count)
print("Passed Marks:", passed)
print("Failed Marks:", failed)
