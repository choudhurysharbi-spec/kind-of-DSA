n=int(input("bol de bhai : "))
a=0
b=1
series=[a,b]
for i in range(n):
    sum=0
    sum=a+b
    series.append(sum)
    a=b
    b=sum
print(series)