#Exercise-1-Set-Basics
this_set={10,20,30,40,50}
duplicate_set={10,10,20,20,30,40}
print("Set: ",this_set)
print("Duplicate Set: ",duplicate_set)
print(type(this_set))
set1=set()
print(type(set1))
set1.add(5)
print(set1)
set1.update({10,15,20})
print(set1)
set1.remove(5)
print(set1)
set1.discard(50)
print(len(set1))
print(15 in set1)


#Exercise-2-Set-Operations
A={10,20,30,40,50}
B={30,40,50,60,70}
union=A|B
inter=A&B
diffAB=A-B
diffBA=B-A
symdiff=A^B
print(union)
print(inter)
print(diffAB)
print(diffBA)
print(symdiff)

#Exercise-3-Set-Methods
A={10,20,30,40,50}
B={30,40,50,60,70}
C={10,20}
D={100,200}
union1=A.union(B)
inter1=A.intersection(B)
diff1=A.difference(B)
symdiff1=A.symmetric_difference(B)
print(union1)
print(inter1)
print(diff1)
print(symdiff1)
print(C.issubset(A))
print(A.issuperset(C))
print(A.isdisjoint(D))
print(A.isdisjoint(B))

# Exercise 4: Set-Based Problem Solving
# Employee Attendance Analyzer

all_employees = {"Arun", "Bala", "Charan", "Divya", "Rahul", "Priya"}

day1 = {"Arun", "Bala", "Charan", "Divya"}
day2 = {"Bala", "Charan", "Rahul", "Priya"}

# 1. Employees who attended both days
both_days = day1.intersection(day2)
print("Both days: ", both_days)

# 2. Employees who attended only Day 1
only_day1 = day1.difference(day2)
print("Only Day 1: ", only_day1)

# 3. Employees who attended only Day 2
only_day2 = day2.difference(day1)
print("Only Day 2: ", only_day2)

# 4. Employees who attended at least one day
atleast_one_day = day1.union(day2)
print("At least one day: ", atleast_one_day)

# 5. Employees who were absent on both days
absent_both_days = all_employees.difference(atleast_one_day)
print("Absent both days: ", absent_both_days)

# 6. Count of employees who attended both days
print("Employees attended both days: ", len(both_days))

# 7. Count of employees who attended at least one day
print("Employees attended at least one day: ", len(atleast_one_day))



