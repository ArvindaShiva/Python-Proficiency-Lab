#Exercise 1 — Student Profile
name=input("Enter name: ")
age=int(input("Enter age: "))
dept=input("Enter department: ")
semester=int(input("Enter semester: "))
cgpa=float(input("Enter cgpa: "))
student=(name,age,dept,semester,cgpa)
print(student)
print(type(student))
print("Name: ",student[0])
print("CGPA: ",student[-1])
print("Number of elements: ",len(student))
print(student[2:4])
tup=(10,)
print(type(tup))

#Exercise 2: Tuple Operations
numbers1=(10,20,30,20,40,20,50)
numbers2=(60,70)
numbers3=numbers1+numbers2
repeated=numbers1*2
if 30 in numbers3:
    print("30 found")

if 100 in numbers3:
    print("100 found")

for number in numbers3:
    print(number,end=" ")
print("\n")
count=numbers1.count(20)
print(count)
print(numbers3.index(40))

#Exercise-3: Tuple Packing and Tuple Unpacking

#packing
name1=input("Enter name: ")
age1=int(input("Enter age: "))
dept1=input("Enter department: ")
semester1=int(input("Enter semester: "))
cgpa1=float(input("Enter cgpa: "))
student=(name1,age1,dept1,semester1,cgpa1)
#unpacking
name2,age2,dept2,semester2,cgpa2=student
print(name2)
print(age2)
print(dept2)
print(semester2)
print(cgpa2)
#swapping two variables
a,b=100,200
a,b=b,a
print("a: ",a)
print("b: ",b)

#Exercise-4-Nested Tuples and Immutability
thistuple=(("Arun", 19, 9.1),
    ("Bala", 20, 8.8),
    ("Charan", 19, 9.5))
print(thistuple[0])
print(thistuple[1][0])
print(thistuple[2][2])
print(len(thistuple))
thattuple=("Arvind",[100,90,65])
thattuple[1][0]=95
print(thattuple)

#Exercise-5-Tuple Based Problem Solving

# Tuple containing 5 student records: (Name, Age, CGPA)
students = (
    ("Arun", 19, 8.75),
    ("Priya", 20, 9.40),
    ("Karthik", 19, 9.10),
    ("Divya", 20, 8.50),
    ("Rahul", 19, 9.00)
)

# 1. Print all student records using a loop and tuple indexing
print("All Student Records:")
for record in students:
    print("Name:", record[0], "| Age:", record[1], "| CGPA:", record[2])

# Initialize using the first tuple element (students[0])
highest_cgpa = students[0][2]
top_student = students[0][0]
total_cgpa = 0.0
count_above_9 = 0

for record in students:
    # 2. Check for highest CGPA using index [2] for CGPA and [0] for Name
    if record[2] > highest_cgpa:
        highest_cgpa = record[2]
        top_student = record[0]
    
    # Add CGPA using index [2]
    total_cgpa = total_cgpa + record[2]
    
    # 4. Count students with CGPA >= 9.0
    if record[2] >= 9.0:
        count_above_9 = count_above_9 + 1

# 2. Print the name of the student with the highest CGPA
print("\nStudent with Highest CGPA:", top_student)

# 3. Calculate and print the average CGPA using len() on the tuple
average_cgpa = total_cgpa / len(students)
print("Average CGPA:", round(average_cgpa, 2))

# 4. Print the count
print("Students with CGPA >= 9.0:", count_above_9)



