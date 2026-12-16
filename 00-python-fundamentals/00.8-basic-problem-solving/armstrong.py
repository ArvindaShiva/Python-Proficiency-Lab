number=int(input("Enter a number: "))
temp=number
sum=0
l=[]
while(temp>0):
    l.append(temp%10)
    temp//=10
for num in l:
    sum+=(num**len(l))
if(sum==number):
    print("Armstrong")
else:
    print("Not Armstrong")

