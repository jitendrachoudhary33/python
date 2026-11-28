# # ##--------------------------------------------------------------------------------------------------------

# # # Question = 1 

# def show(n):
#     if n == 0:
#         print("Stop")
#         return
#     print(n)
#     show(n - 1)
#     print(n)
# show(2)

# # #######  OUTPUT  ===> 2 1 stop 1 2       #########################

# # ##--------------------------------------------------------------------------------------------------------

# # Question = 2 

# def total(n):
#     # if n == 0:      the commented part is base case.
#     #     return 0  
#     return n + total(n - 1)

# # ##--------------------------------------------------------------------------------------------------------

# # Question = 3 

# def count(n):
#     if n == 0:
#         return
#     count(n + 1)

# ### first we dont't return the function calling here the is update but the function is not run again and the updation is wrong it and in inner function and print at last 

# # ##--------------------------------------------------------------------------------------------------------

# # Question = 4  

# # def answer(n):
# #     if n == 0:
# #         return 0
# #     n + answer(n - 1)
# # print(answer(3))

# # #######   OUTPUT ===> type  Error  bcz we return do not return the fuction calling then we add by number add a int and none type give an error 

# # ##--------------------------------------------------------------------------------------------------------

# # Question = 5 Count down 

# def countdown(n):
#     print(n)
#     if n == 1 :
#         print("Done!")
#         return countdown
#     return countdown(n-1)
# countdown(10)

# # ##--------------------------------------------------------------------------------------------------------

# # Question = 6 Count up

# def count_up(n):
#     if n == 1 :
#         print(n)
#         return count_up
#     count_up(n-1)
#     print(n)
# count_up(4)

# # ##--------------------------------------------------------------------------------------------------------

# # Question = 7  Sum from 1 to n 

# sum = 0 
# def count_up(n):
#     global sum
#     sum+=n
#     if n == 1 :
#         # print(n)
#         return count_up
#     count_up(n-1)
#     # print(n)
# count_up(5)
# print(sum)

##############################################

# def addition(n):
#     if n == 0 :
#         return 0
#     return n + addition(n-1)
# print(addition(4))

# # ##--------------------------------------------------------------------------------------------------------

# # Question = 8 Factorial 

# pdt = 1 
# def factorial(n):
#     global pdt
#     pdt*=n
#     if n==1 :
#         # print(n)
#         return factorial 
#     factorial(n-1)
#     # print(n)
# factorial(4)
# print(pdt)

# ##################################################

# def factorial(n):
#     if n == 0 :
#         return 1 
#     return n * factorial(n-1)
# print(factorial(4))

# # ##--------------------------------------------------------------------------------------------------------

# Question = 9 Sum of digits 

# def digit_sum(n):
#     if n==0 :
#         return 0 
#     return n%10 + digit_sum(n//10)
# print(digit_sum(123))

# # ##--------------------------------------------------------------------------------------------------------

# # Question = 10 Power

num = 1 
def power(base, exponent):
    global num
    if exponent == 0 :
        return 1 
    num*=base 
    return power(base,exponent-1)
power(2,5)
print(num)

# # ##--------------------------------------------------------------------------------------------------------

# # # Question = 11 Count digits 

# digit = 0 
# def count_digits(n):
#     global digit 
#     if n == 0 :
#         return 0 
#     digit += 1 
#     return count_digits(n//10)
# (count_digits(22232))
# print(digit)

# # ##--------------------------------------------------------------------------------------------------------

# # Question = 12 Reverse a number as a string 

# reverse = ""
# def reverse_text(text):
#     global reverse
#     if len(text) <= 0 :
#         return  
#     reverse = reverse + text[-1]
    
#     return reverse_text(text[:-1])
# (reverse_text("cat"))
# print(reverse)

# # ##--------------------------------------------------------------------------------------------------------

# # Question = 13  Fibonacci number 

# def fibonacci(n):
#     if n == 0 :
#         return 0 
#     elif n == 1 :
#         return 1 
#     return fibonacci(n - 1) + fibonacci(n - 2)
# print(fibonacci(0))  # 0
# print(fibonacci(1))  # 1
# print(fibonacci(6))  # 8

# # ##--------------------------------------------------------------------------------------------------------

# # Question = 14 Find the maximum digit

# def max_digit(n):
#     if n<10:
#         return n
#     return max(n%10, max_digit(n//10))
# print(max_digit(4729))
# print(max_digit(0))
# print(max_digit(555))

# Question = 15

# def mystery(n):
#     if n<=1:
#         return n
#     return mystery(n-1)+mystery(n-2)
# print(mystery(4))
# print(mystery(0))
# print(mystery(1))
# print(mystery(2))
 #sol: mystery(4)
#  mystery(3)+mystery(2)
# [mystery(2)+mystery(1)]+1
# [1+1]+1
# 2+1=3 
# final output:4

# Question = 16

# def factorial(n):
#     if n==0:
#         return 1
#     return n*factorial(n-1)
# print(factorial(5))

# Question = 17

# def stop_at_zero(n):
#     if n==0:
#         return
#     print(n)
#     stop_at_zero(n-1)
# stop_at_zero(5)

# Q-18
# Agar recursion ka base case fullfill na ho to recursive error aayega recursice case ka matlb base case ki taraf.





