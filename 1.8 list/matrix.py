# ###############################################################

# row = int(input("Enter the no. of rows : "))
# col = int(input("Enter the no. of columns : "))
# matrix = []
# for i in range (row):
#     lst = []
#     for j in range (col):
#         ele = int(input(f"Enter the element at {i,j} : "))
#         lst.append(ele)
#     matrix.append(lst)
# for i in range(row):
#     for j in range (col):
#         print(matrix[i][j],end=" ")
#     print()

# #################################################################################################

matrix = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
l=0
r=len(matrix)-1
t=0
b=len(matrix)
while r < len(matrix):
    while t<len(matrix):
        print(matrix[t][r])
        t+=1
    r-=1

