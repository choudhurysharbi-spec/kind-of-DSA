def search_matrix(matrix,target):
    n=len(matrix)
    m=len(matrix[0])

    for row in matrix:
        for element in row:
            if element==target:
                return True
    return False


mat=[[2,4,9,8],[3,7,6,12],[74,12,18,26]]
tax=74

call=search_matrix(mat,tax)
print(call)