name=input("Enter your name: ")
age=int(input("Enter your age: "))
dept=input("Enter your department: ")
print("-------STUDENT INFORMATION-------")
print("Name: ",name)
print("Age: ",age)
print("Department: ",dept)
if(age>=18):
    print("\nVoting Eligibility Status: Eligible")
else:
    print("\nVoting Eligibility Status: Not Eligible")
