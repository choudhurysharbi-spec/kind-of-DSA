n=int(input("bol bhai  : "))
copy=n
org=n
count=0
sum=0
while copy>0:
    x=copy%10
    copy=copy//10
    count+=1
while n>0:
    s=n%10
    
    sum+=pow(s,count)
    n=n//10

   
if sum==org:
    print("armstrong number")
else:
    print("LOL")
   