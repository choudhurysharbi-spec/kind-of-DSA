number=int(input("number : "))
sum=0
for i in range(1,number):
    if number%i==0:
        sum+=i
if number==sum:
    print("perfect number")
else:
    print("LOL")
    
