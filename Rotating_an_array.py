def rotating(arr):
    if len(arr)<2:
        return arr
    
    last=arr[-1]
    for i in range(len(arr)-1,0,-1):
        arr[i]=arr[i-1]
    arr[0]=last
    return arr

array=[1,3,5,9,4,2]
rotate=rotating(array)
print(rotate)