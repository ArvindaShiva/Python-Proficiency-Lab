name=input("Enter student name: ")
mark1=int(input("Enter mark in Subject 1: "))
mark2=int(input("Enter mark in Subject 2: "))
mark3=int(input("Enter mark in Subject 3: "))
l=[mark1,mark2,mark3]
passmark=int(input("Enter passing mark: "))

passed=True
if(mark1<40 or mark2<40 or mark3<40):
    passed=False
avg=(mark1+mark2+mark3)/3.0
l.sort()
low=l[0]
high=l[2]
total=0
for marks in l:
    total+=marks
print("Total Marks: ",total)
print("Average Marks: ",f"{avg:.2f}")
print("Highest Mark: ",high)
print("Lowest Mark: ",low)
print("\n")
print("All Subjects Passed: ",passed)
print("Any Subject Failed: ",not passed)
print("Eligible for Distinction: ",passed)
print("============================")
