def min_max(arr):
    minimum=arr[0]
    maximum=arr[0]
    for num in arr:
        if num>maximum:
            maximum=num
        if num<minimum:
            minimum=num
    return [minimum,maximum]

array=[5,4,8,2,9,7]
mm=min_max(array)
print(mm)