def moving_negative(arr):

    n=len(arr)


    temp=[]

    for num in arr:
        if num>=0:
            temp.append(num)

    for num in arr:
        if num<0:
            temp.append(num)

    for i in range(n):
        arr[i]=temp[i]

    return arr

mm=[1,-4,-9,-8,7,6,-5,]
neg=moving_negative(mm)
print(neg)
    