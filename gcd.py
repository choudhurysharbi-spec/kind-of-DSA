n1=int(input("1st number"))
n2=int(input("2nd number"))
if n1>n2:
    mn=n2
else:
    mn=n1
hcf=1
for i in range(1,mn +1):
    if n1%i==0 and n2%i==0:
        hcf=i
print("hcf is",hcf)