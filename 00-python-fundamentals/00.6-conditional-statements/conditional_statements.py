number1=int(input("Enter number1: "))
number2=int(input("Enter number2: "))
number3=int(input("Enter number3: "))
if(number1>=number2 and number1>=number3):
    print("Greatest: ",number1)
elif(number2>=number1 and number2>=number3):
    print("Greatest: ",number2)
else:
    print("Greatest: ",number3)
