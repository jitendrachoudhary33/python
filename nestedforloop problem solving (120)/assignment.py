# ###-------------------------------------------------------------------------------------------

# # # question = 1 

# for i in range(1,4) :
#     for j in range(1,4) :
#         print(i,j)

# # # question = 2 

# num = int(input("Enter a number : "))
# for i in range(1,4):
#     for j in range(1,4):
#         print(f"{i}*{j}={i*j}")

# # # question = 3 

# a = input("Enter what you have to print : ")
# r = int(input("Enter rows : "))
# c = int(input("Enter columns : "))

# for i in range(r) :
#     for j in range(c) :
#         print(a,end=" ")
#     print()

# # # question = 4 

# r = int(input("Enter rows : "))
# c = int(input("Enter columns : "))

# for i in range(r):
#     for j in range(c):
#         print(f"{i,j}",end="")
#     print()

# # # question = 5 

# n = int(input("Enter a number : "))

# for i in range(1,n+1):
#     for j in range(1,n+1):
#         print(i,end="")
#     print()

# # # question = 6 

# n = int(input("Enter a number : "))

# for i in range(1,n+1):
#     for j in range(1,n+1):
#         print(j,end="")
#     print()

# # # question = 7 

# n = int(input("Enter a number : "))

# for i in range(1,n+1):
#     for j in range(1,i+1) :
#         print(j,end="")
#     print()

# # # question = 8 

# n = int(input("Enter a number : "))

# for i in range(0,n) :
#     for j in range(1,n-i+1) :
#         print(j,end="")
#     print()


# # # question = 9 

# r = int(input("Enter rows : "))
# c = int(input("Enter columns : "))

# for i in range(r):
#     for j in range(c):
#         print("*",end="")
#     print()

# # # question = 10 

# n = int(input("Enter a number : "))

# for i in range(n):
#     for j in range(n):
#         if j%2==0 :
#             print("0",end="")
#         else:
#             print("1",end="")
#     print()

# # # question = 11 

# r = int(input("Enter rows : "))
# c = int(input("Enter columns : "))

# for i in range(r):
#     for j in range(1,c+1):
#         if j%2==0 :
#             print(j,end=" ")
#     print()

# # # question = 12 

# n = int(input("Enter a number : "))

# for i in range(1,n+1) :
#     for j in range(1,n+1):
#         if j%2==1:
#             print(j,end=" ")
#     print()

# # # question = 13 

# n = int(input("Enter a number : "))

# for i in range(n):
#     for j in range(n):
#         if ( i+j )%2==0 :
#             print("E",end="")
#         else :
#             print("O",end="")
#     print()

# # # question = 14 

# n = int(input("Enter a number : "))

# for i in range(n):
#     for j in range(n):
#         if i == j :
#             print("Same",end=" ")
#         else :
#             print("Different",end=" ")
#     print()

# # # question = 15 

# n = int(input("Enter a number : "))
 
# for i in range(n):
#     for j in range(n):
#         if i == j :
#             print(1,end=" ")
#         else :
#             print(0,end=" ")
#     print()

# # # question = 16 

# n = int(input("Enter a number : "))
 
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if i%j==0 :
#             print("X",end=" ")
#         else :
#             print("-",end=" ")
#     print()

# # question = 17 

# n = int(input("Enter a number : "))
# for i in range (1,n+1):
#     for j in range (1,n+1):
#         if j % i == 0 :
#             print(j,end=" ")
#     print()

# # Question = 18 

# n = int(input("Enter a  number : "))
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if i+j > n :
#             print(i,j)

# # Question = 19 

# n = int(input("Enter a number : "))
# for i in range(1,n+1):
#     for j in range (1,n+1):
#         if i*j % 2 == 0 :
#             print(i,j,i*j)

# # Question = 20 

# n = int(input("Enter a number : "))
# for i in range (1,n+1):
#     for j in range (1,n+1):
#         if i == j :
#             print("SPECIAL",end=" ")
#         elif i+j == n :
#             print("PAIR",end=" ")
#         else :
#             print("NORMAL",end=" ")
#     print()

# # Question = 21 

# string = input("Enter a string : ")
# for i in string :
#     for j in string :
#         print(i,end="")
#     print()

# # Question = 22 

# string = input("Enter a string : ")
# for i in string:
#     for j in range (3) :
#         print(i,j)

# # Question = 23 

string = input("Enter a string : ")
for i in string :
    for j in range(len(string)):
        if i==j :
            print("Same")
        else :
            print("Different")