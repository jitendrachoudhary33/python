###############################################################

row = int(input("Enter the no. of rows : "))
col = int(input("Enter the no. of columns : "))
matrix = []
for i in range (row):
    lst = []
    for j in range (col):
        ele = int(input(f"Enter the element at {i,j} : "))
        lst.append(ele)
    matrix.append(lst)
for i in range(row):
    for j in range (col):
        print(matrix[i][j],end=" ")
    print()
        

