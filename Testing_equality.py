def check_equality(a,b):
    a.sort()
    b.sort()
    if a==b:
        return True
    else:
        return False
    
x=[1,2,5,8]
y=[5,8,1,2]
result=check_equality(x,y) 
print(result)