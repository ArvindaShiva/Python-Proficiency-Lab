#Exercise-1-Dictionary-Basics
dict={"Name":"Arvind","Age":19,"Department":"CSE","Semester":3,"CGPA":9.1}
print(dict)
print(type(dict))
print(len(dict))

#Exercise-2-Student-Information-Retrieval
print(dict["Name"])
print(dict["Age"])
print(dict["Department"])
print(dict["Semester"])
print(dict["CGPA"])
#print(dict["Gender"]) #KeyError

#Exercise-3-Student-Profile-Updater
dict["Gender"]="Male"
dict["City"]="Chennai"
dict["CGPA"]=9.3
dict["Semester"]=4
del dict["Age"]
dict.pop("City")
print(dict)
print(len(dict))

#4-Important-Dictionary-Methods
dict1={"ID":101,"Name":"Arun","Department":"Sales","Salary":25000,"Experience":2}
print(dict1.keys())
print(dict1.values())
print(dict1.items())
print(dict1.get("Name"))
print(dict1.get("Bonus"))
print(dict1.get("Bonus","Not Assigned"))

#5-Iterating-Through-Dictionary
employee = {
    "ID": 102,
    "Name": "Priya",
    "Department": "HR",
    "Salary": 30000,
    "Experience": 3
}
for key in employee.keys():
    print(key)
for value in employee.values():
    print(value)
for key,value in employee.items():
    print(key,value)
print(len(employee))

#Exercise-6-Nested-Dictionaries
employees = {
    101: {
        "Name": "Arun",
        "Department": "Sales",
        "Salary": 25000
    },
    102: {
        "Name": "Priya",
        "Department": "HR",
        "Salary": 30000
    },
    103:{
        "Name":"Karthik",
        "Department":"IT",
        "Salary":35000
    }
}

print(employees)
print(employees[101]["Name"])
print(employees[102]["Department"])
print(employees[103]["Salary"])
employees[101]["Salary"]=27000
employees[104] = {
    "Name": "Divya",
    "Department": "Finance",
    "Salary": 32000
}
print(employees)
print(len(employees))

#Exercise-7-Dictionary-Problem-Solving

employees = {
    101: {"Name": "Arun", "Department": "Sales", "Salary": 25000},
    102: {"Name": "Priya", "Department": "HR", "Salary": 30000},
    103: {"Name": "Karthik", "Department": "IT", "Salary": 35000},
    104: {"Name": "Divya", "Department": "Finance", "Salary": 28000},
    105: {"Name": "Rahul", "Department": "IT", "Salary": 40000}
}

print("Employee Names:")
for employee in employees.values():
    print(employee["Name"])

total_salary = 0

for employee in employees.values():
    total_salary += employee["Salary"]

print("Total Salary Expenditure:", total_salary)

average_salary = total_salary / len(employees)
print("Average Salary:", average_salary)

highest_salary = 0
highest_paid_employee = ""

for employee in employees.values():
    if employee["Salary"] > highest_salary:
        highest_salary = employee["Salary"]
        highest_paid_employee = employee["Name"]

print("Highest Paid Employee:", highest_paid_employee)
print("Highest Salary:", highest_salary)

it_count = 0

for employee in employees.values():
    if employee["Department"] == "IT":
        it_count += 1

print("Employees in IT Department:", it_count)
print("Employees earning more than 30000:")

for employee in employees.values():
    if employee["Salary"] > 30000:
        print(employee["Name"], "-", employee["Salary"])
