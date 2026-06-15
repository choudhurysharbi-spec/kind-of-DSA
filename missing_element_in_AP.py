def missing_in_AP(arr):
    n=len(arr)
    if len(arr)<2:
        return -1
    cd=(arr[n-1]-arr[0])//n  #common difference
    for i in range(n-1):
        if arr[i+1]-arr[i]!=cd:
            return arr[i]+cd
    return arr[n-1]+cd
Ap=[2,5,8,14]
res=missing_in_AP(Ap)
print(res)
