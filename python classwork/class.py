# a="python"
# b=a[0:2]+"h"+a[3:]
# print(a[0:2]+"h"+a[3:])
# p="python programming"
# print(p.upper())
# q="JITESH choudhary "
# print(q.lower())
# print(q.capitalize())
# print(q.title())
# print(q.swapcase())
# print(q.casefold())
# a="hello world"
# print(a.find("flow"))
# print(a.find("hello"))
# #print(a.index("flow"))
# print(a.index("world"))
# print(a.count("l"))
# a="python programmming"
# b="python" in (a)
# c="java" not in (a)
# d=a.count(p)
# e=a.find("on")
# f=a.index("ro")
# g=a.startswith("p")
# h=a.endswith("ing")
# print(b,"\n",c,"\n",d,"\n",e,"\n",f,"\n",g,"\n",h)
# a=" python "
# b="python" 
# print(a.strip()==b)
# print(a.rstrip())
# print(a.lstrip())
# text='"saurabh" "sir"'
# print(text)
# text="\"saurabh\" \"sir\""
# print(text)
# print(1==1)
# print(2!=2)
# print(3!=9)
# print(8>3)
# print(1<4)
# print(2>=1)
# print("aa">"abc")
# date=input("todays date :")
# month = ("09")
# year = 2026
# print(date,month,year,sep="_" )
# Number = int(input("Enter any Number :"))
# if Number%2==0  :
#     print("Even Number")
# if Number%2!=0  :
#     print("Odd Number")
# name = input("Name:")
# lab = input("lab:")
# model = input("model:")
# quantity = int(input("Quantity:"))
# price = int(input("Price:"))
# total_price = (quantity * price)
# print(total_price)

# First_name,Last_name = input("Enter your first and last name :").split()
# print(First_name)
# print(Last_name)

# name = input("enter your name :")
# age = input("enter your age :")
# city = input("enter your city :")
# print(name, end=" ")
# print(age, end=" ")
# print(city )
# name = "rahul"
# a = (f"hello {name}")
# print(a)

# percentage = int(input("Enter your percentage:"))





# is_indian = input("Are you INDIAN? YES or NO:")

# if is_indian == "YES":
#    print("Welcome to our team!!")
# else :
#    print("TATA !!")
# product = input("Enter product name :")
# price = float(input("Enter price:"))
# quantity = int(input("Enter quantity:"))

# print(f"Product: {product}")
# print(f"Price {price}")
# print(f"Quantity {quantity}")
# print(f"Total 😎 {price*quantity}")
# a,b = int,input("Enter two numbers:").split()
# print(a+b)


# operation = int(input(
# "choices:,"
# "1.addition"
# "2.substraction"
# "3.multiplication"
# "4.division""\n"
# "Enter opration number:"))

# a,b = map(int,input("Enter two numbers:").split())
# if operation ==1 :
#     print(f"addition is = {a+b}")
# elif 2:
#     print(f"substraction is = {a-b}")
# elif 3:
#     print(f"multiplication is = {a*b}")
# elif 4:
#     print(f"division is = {a/b}")
# else:
#     print("ENTER VALID OPRATION!!")


# #############################################
# name = input("Enter a string :").strip().upper()
# length=len(name)-1
# sum = ""
# for number in range(length,-1,-1):
#     sum = sum + name[number]
# if name == sum :
#     print(f"{name} is pallindrome")
# else :
#     print(f"{name} is not pallindrome")s


# for i in range(4): 
#     for j in range(4):
#         print("*",end="")
#     print()

# for i in range (4):
#     print("*"*4)


# for i in range (5):
#     for j in range(1,i+1):
#         print("*", end="")
#     print()


# for i in range (5,0,-1):
#     for j in range(i+1,1,-1):
#         print("*", end="")
#     print()


# for i in range (5):
#     for j in range(5,i,-1):
#         print("*", end="")
#     print()


# for i in range (1,6):
#     for j in range (1,6-i):
#           print(" ",end=" ")
#     for k in range (1,i+1):
#             print("*", end=" ")
#     print()


# for i in range(5):
#       for j in range(i):
#             print(" ",end="")
#       for k in range(5-i):
#             print("*",end="")
#       print()
      

# for i in range(1,6):
#     for j in range(6-i):
#         print(" ",end=" ")
#     for k in range(2*i-1):
#         print("*",end=" ")
#     print()


# for i in range(5):
#     for j in range(6-i):
#         print(" ",end=" ")
#     for k in range(i+1):
#         print("*",end=" ")
#     for l in range(i):
#         print("*",end=" ")
#     print()

# for i in range (1,6):
#     for j in range (1,6-i):
#         print(" " , end="")
#     for k in range (0,2*i-1,):
#         print("*",end="  ")
#     print()


# total = 0
# for i in range (1,6):
#     marks = int(input("Enter marks :"))
#     if marks < 35 :
#         print("Fail!!")
#         passed = False
#     if marks >= 35 :
#         passed = True
#         total += marks
#     percentage = total / 5 
# if percentage >=100 and percentage <= 90 :
#         grade = "A+"
#     elif percentage >=80 and percentage < 90 :
#         grade = "A"
#     elif percentage >= 70 and percentage < 80 :
#         grade = "B"
#     elif percentage >= 50 and percentage < 70 :
#         grade = "C"
#     else :
#         grade = "D"

# if passed == True :
#     print(f"Total :{total}")
#     print(f"Grade :{grade}")
#     print(f"Percentage : {percentage}")
    

###################################
# number = int(input("Enter a number :"))
# for i in range (1,number+1):
#     for j in range (1,number+1):
#         if j == 1 or j == number or i == number :
#             print("*",end=" ") 
#         elif i == (number//2 +1) and j == (number//2+1):
#             print("*",end=" ")
#         else :
#             print(" ",end=" ")
#     print()


# number = int(input("Enter a number :"))
# for i in range (1,number+1):
#     for j in range (1,number+1):
#         if j == 1 or j == number or i == number :
#             print("*",end=" ") 
#         elif i == (number//2 +1) and j == (number//2+1):
#             print("*",end=" ")
#         else :
#             print(" ",end=" ")
#     print()
    

# for i in range (1, 6) :
#     for j in range(1,6-i):
#         print("1",end=" ")
#     for k in range (1) :
#         print("*",end=" ")
#     for l in range (1,4):
#         # for m in range (1,):
#         print("2",end=" ")

#     print()

# for i in range (1,6):
#     for j in range (5,i-1,-1):
#         print(j,end=" ")
#     print()
            
# i = 1
# while i <= 20 :
#     print(i*2)
#    i += 1

# string = input("Enter a string : ")
# rstring = ""
# i = len(string) - 1
# while i >= 0 :
#     rstring = rstring + string[i]
#     i -= 1
# if  string == rstring :
#     print("pallindrome")
# else :
#     print("not pallindrome") 



# string = input("Enter a string :")
# i = 0
# j = len(string) - 1
# flag = True 
# while i < j :
#     if string[i] == string[j] :
#         i += 1
#         j -= 1
#     else:
#         flag = False 
#         i = j
# if flag == True :
#     print("pallindrme")
# else :
#     print("not pallindrome")


# string = input("Enter a string :")
# i = 0
# j = len(string) - 1
# flag = True 
# while i < j and flag:
#     if string[i] == string[j] :
#         i += 1
#         j -= 1
#     else:
#         flag = False 
# if flag == True :
#     print("pallindrme")
# else :
#     print("not pallindrome")





# string = input("Enter a string :")
# i = 0
# j = len(string) - 1
# flag = True 
# while i < j :
#     if string[i] == string[j] :
#         i += 1
#         j -= 1
#     else:
#         flag = False 
#         i = j
# if flag == True :
#     print("pallindrme")
# else :
#     print("not pallindrome")

# num = 478
# while num > 0 :
#     digit = num % 10 
#     print(digit , end="")
#     num = num // 10

# string = input("Enter a string :")
# a = ""
# for i in range(0, len(string)-1):
#     if not string[i].isdigit():
#         a += string[i]
# print(a)


# string = input("Enter a string :")
# count = 0 
# for i in string :
#     if string[i].islower() :
#         count += 1
# print(count , "lowercase letter")




# operation = int(input("Enter operation :: \n 1) for addition : \n 2) for substraction : \n 3) for multiplication : \n 4) for division : \n Enter your choice:: "))
# while operation != 0 :
#     num1 = int(input("Enter first number :"))
#     num2 = int(input("Enter second number :"))

#     match operation :
#         case 1 :
#             print("Addition is :", num1 + num2 )
#         case 2 :
#             print("Substraction is :" , num1 - num2 )
#         case 3 :
#                 print("Multiplication is :" , num1 * num2 )
#         case 4 :
#             print("Division is : " , num1 / num2 )
#         case _ :
#             print("Invalid oprator !!")
    
#     break


# str = input("Enter a string : ").strip().lower()
# c = 0 
# flag = True 
# for i in range (len(str)-1) :
#     c += 1
#     if str[i] == "o" :
#         flag = False
#         print("Found")
#         print(c)    
# if flag :
#     print("Not found.")
    


# str = input("Enter a string : ").strip().lower()
# i = 0 
# flag = True
# while i < len(str) :
#     if str[i] == "o":
#         flag = False
#         print("Found")
#         break
#     i += 1
# if flag :
#     print("Not found") 


# for i in range (1,6) :
#     if i == 4 :
#         break
#     print(i)

# #########################################################

# str = input("Enter a srtring : ")
# name = ""
# count = 0 
# for i in str :
#     for j in i :
#         if i == j :
#             name += i
#             count += 1 
# print(f"{count}")


# i = 0 
# while i > -11 :
#     # name = "jitesh"
#     print(i)
#     i-=1
#     name = "jitesh"
# print(i)
# print(name)


# for i in range (1,4):
#     # print(i)
#     pass
#     print(i)
# print(i)

# def add(a,b):
#     a=3
#     b=5
#     # return a+b 
#     print(a+b)
# # print(add())
# add()



# x = -123 
# x0 = abs(x)

# rev = 0
# while x0>0:
#     rev = rev*10 + x0%10
#     x0 = x0//10
# print(rev if x>=0 else -rev)


# ##########################################################################

# dic = {}
# for i in range(97,123):
#     dic[chr(i)] = i-96
# print(dic)

####################33

# dic = {}
# for i in range(1,27):
#     dic[chr(i+96)] = i
# print(dic)

###############################################################################

# def prime_number(start , end):


# print(prime_number(1,100))



##############################################################################

# string = input("Enter a string : ")
# dic = {}
# st = string[0]
# count = 0 
# for i in range (len(string)):
#     if st != string[i]:
#         dic[st]=count
#         st = string[i]
#         count = 0
#     count +=1 
# else : dic[st]=count
# print(dic)
# 
# ##########################################################################
# 








