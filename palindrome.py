n=int(input("bata de: "))
pd=n
rev=0
sum=0
while n>0:
    rev=(rev*10)+n%10
    sum+=rev
    n=n//10
if rev==pd:
    print("got  ya!")
else:
    print("lol")
