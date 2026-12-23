#Exercise-1-Basic-Function-Implementation
def greet():
    print("Welcpme to Python Functions!")
def display_name():
    print("Arvinda Shiva")
def display_college():
    print("SJCE")
def display_goal():
    print("I want to become a skilled Python developer.")
greet()
display_name()
display_college()
display_goal()

#Exercise-2-Student-Information-Function
def student_details(sname,regno,dept,semester,cg):
    print(sname)
    print(regno)
    print(dept)
    print(semester)
    print(cg)
student_details("Arvind",32,"CSE",4,9.09)
student_details("Rahul",23,"EEE",6,9.06)
student_details("Priya",34,"ECE",7,9.05)

#Exercise-3-Calculator using functions
def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    if(b==0):
        return
    else:
        return a/b
res1=add(10,3)
res2=sub(5,3)
res3=multiply(4,4)
res4=divide(10,5)
print(res1)
print(res2)
print(res3)
print(res4)

#Exercise-4-Employee-Details-Function
def employee_details(name,dept,salary,experience=1):
    print("Employee details: ")
    print(name)
    print(dept)
    print(salary)
    print(experience)
employee_details("Nehal","CIO",100000,2)
employee_details("Arvind","CSE",1000)
employee_details(name="Amal",salary="100000",dept="LAW")

#Exercise-5-Employee-Salary-Calculator
def calculate_salary(empname,basicsal,bonus=5000):
    return  empname,basicsal+bonus


prinname,sal=calculate_salary("Arun",10000,5600)
print("Name: ",prinname,"Salary: ",sal)
nameprin,empsal=calculate_salary(basicsal=1000000,empname="Amal",bonus=50000)
print("Name: ",nameprin,"Salary: ",empsal)
printname,printsal=calculate_salary("Arul",150000)
print("Name: ",printname,"Salary: ",printsal)






