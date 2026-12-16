#Details
name=input("Enter student name: ")
regnum=input("Enter student registration number: ")
dept=input("Enter department: ")
semester=input("Enter semester: ")
#Marks
mark1=input("Enter mark1: ")
mark2=input("Enter mark2: ")
mark3=input("Enter mark3: ")
#Calculation
total=int(mark1)+int(mark2)+int(mark3)
average=total/3
#Student Informations
print("===========STUDENT INFORMATION=======")
print("Student Name: ",name)
print("Registration Number: ",regnum)   
print("Department: ",dept)
print("Semester: ",semester)
print("\nSubject 1 Marks: ",mark1)
print("Subject 2 Marks: ",mark2)
print("Subject 3 Marks: ",mark3)
print("\nTotal Marks: ",total)
print("Average Marks: ",average)
print("=====================================")

