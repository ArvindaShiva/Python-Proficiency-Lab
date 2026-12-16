#Initialisation
mark1=input("Enter mark1: ")
mark2=input("Enter mark2: ")
mark3=input("Enter mark3: ")
#Type Conversion
m1=int(mark1)
m2=int(mark2)
m3=int(mark3)
#Calculation
total=m1+m2+m3
average=total/3
#Type Conversion after Calculation
total=str(total)
#Output
print("Total Marks: ",str(total))
print(type(total))
print("Average Marks: ",average)
print(type(average))