number=int(input("Enter a number: "))
temp=number
reverse=0
while(temp>0):
    reverse=reverse*10+(temp%10)
    temp//=10
if(number==reverse):
    print("Palindrome")
else:
    print("Not Palindrome")
