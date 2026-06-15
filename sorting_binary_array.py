def sort_binary(arr):

    count_0=0

    for num in arr:
        if num==0:
            count_0+=1
    
    for i in range(count_0):
        arr[i]=0

    for i in range(count_0,len(arr)):
        arr[i]=1
    
    return arr


sample=[0,1,1,0,0,0,0,1,0,1,1]

sam=sort_binary(sample)
print(sam)