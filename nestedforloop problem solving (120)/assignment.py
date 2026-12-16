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

# # Question = 21 ===>   Character Repetition

# string = input("Enter a string : ")
# for i in string :
#     for j in string :
#         print(i,end="")
#     print()

# # Question = 22 ===>  Character with Position

# string = input("Enter a string : ")
# for i in string:
#     for j in range (3) :
#         print(i,j)

# # Question = 23 ===>  Compare Every Character
 
# string = input("Enter a string : ")
# for i in string :
#     for j in string :
#         if i==j :
#             print(i,"/",j,"Same")
#         else :
#             print(i,"/",j,"Different")









































# # QUestion = 50  ===>  Factors of Every Number.

# n = int(input("Enter a number : "))
# for i in range (1,n+1):
#     print(i,end=" -> ")
#     for j in range (1,i+1):
#         if i % j == 0:
#             print(j,end=" ")
#     print()


# #################################################

# a = {}
# n = int(input("Enter a number : "))
# for i in range (1,n+1):
#     for j in range (1,i+1):
#         if i % j == 0:
#             if i not in a :
#                 a[i]=[j]
#             else:
#                 a[i].append(j)
# print(a)


# # Question = 51 ===>  Prime Numbers Using Nested Loops.


# n = int(input("Enter a number : "))
# for i in range (2,n+1):
#     c = 0
#     for j in range(1,i+1):
#         if i%j==0:
#             c+=1
#     if c==2 :
#         print(i,end=" ")
            

# # Question = 52 ===>   Prime Factor Display.

# n = int(input("Enter a number : "))
# for i in range (2,n+1):
#     c=0 
#     for j in range (1,i+1):
#         if i%j==0:
#             c+=1
#     if c==2:
#         print(f"{i} -> {1},{j}")


# # Question = 53 ===>   Common Factors .

# n1 = int(input("Enter first number : "))
# n2 = int(input("Enter second number : "))
# for i in range (1,min(n1,n2)+1):
#     if n1%i == 0 and n2%i == 0 :
#         print(i,end=" ")

# # Question = 54 ===> Common Multiples.

# a = int(input("Enter first number : "))
# b = int(input("Enter second number : "))
# l = int(input("Enter limit : "))
# li1=[]
# li2=[]
# i=1
# while min(a*i,b*i) <= l :
#     ma = a*i
#     li1.append(ma)
#     mb = b*i 
#     li2.append(mb)
#     i+=1
# for i in li1 :
#     for j in li2:
#         if i==j :
#             print(i)
        
# # Question = 55  ===>  Pair With Greatest Product.

# n= int(input("Enter  a number : "))
# max = 0
# for i in range (1,n+1):
#     for j in range (1,n+1):
#         if max < i*j:
#             max=i*j
# print((i,j),end=" ")
# print(max)

# # Question = 56  ===>  Pair With Target Sum.

n= int(input("Enter  a number : "))
t=int(input("Enter a number : "))
for i in range (1,n+1):
    for j in range (1,n+1):
        if i+j == t:
            print(i,j)






# # Question = 61  ===>  




