def search(arr,x):
    for i in range(len(arr)):
        if arr[i]==x:
            return i
    return -1

result=search(arr=[1,8,9,5,4,3],x=14)
print(result)