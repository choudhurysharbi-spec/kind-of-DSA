a=[1,2,8,5,3]
# a.sort()
# print(a)
# print("largest element is:", a[-1])

a=[1,2,8,5,3]
largest=a[0]
for i in range(len(a)):
    if a[i]>largest:
        largest=a[i]
print(largest)
