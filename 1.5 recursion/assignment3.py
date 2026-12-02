# # ##--------------------------------------------------------------------------------------------------------

# # Question = 1 ===> Print a Message N Times

# def three_times(message,n):
#     if n <= 1 :
#         return message 
#     print(message) 
#     return three_times(message,n-1)
# print(three_times("Hello",n=3))

# # ##--------------------------------------------------------------------------------------------------------

# # Question = 2 ===>  Print Even Numbers from 2 to N

# def even_numbers(n):
#     if n == 0 :
#         return  
    
#     if n % 2 == 0 :
#         print(n)
#         # return (even_numbers(n-1)) 
#     (even_numbers(n-1)) 
# (even_numbers(10))

# # ##--------------------------------------------------------------------------------------------------------

# # Question = 3 ===>   Find the Sum of Odd Numbers from 1 to N

# def add_odd(n):
#     # sum = 0 
#     if n == 0 :
#         return 0
#     if n%2 == 1 :
#         # sum+=n
#         return n + add_odd(n-1)
#     return add_odd(n-1)
#     # print(sum)
# print(add_odd(7))

# # ##--------------------------------------------------------------------------------------------------------

# # Question = 4 ===> Count How Many Times a Digit Appears

# def count_digit(number, target):
#     if number == 0:
#         return 0
#     last_digit = number % 10
#     if last_digit == target:
#         return 1 + count_digit(number // 10, target)
#     else:
#         return count_digit(number // 10, target)
# print(count_digit(52525, 5))  

# # ##--------------------------------------------------------------------------------------------------------

# # Question = 5 ===> Find the Product of Digits

# def product(n):
#     digit=n%10
#     left=n//10
#     if left < 10 :
#         return left * digit
#     return digit * product(left)
# print(product(234))

# # ##--------------------------------------------------------------------------------------------------------

# # Question = 6 ===> Find the First Digit of a Number

# def product(n):
#     digit=n%10
#     left=n//10
#     if left < 10 :
#         return left
#     return product(left)
# print(product(5689))

# # ##--------------------------------------------------------------------------------------------------------

# # Question = 7 ===> Check Whether a Number Contains a Digit

# def count_digit(number, target):
#     if number < 10:
#         return False
#     last_digit = number % 10
#     if last_digit == target:
#         return True
#     else:
#         return False
# print(count_digit(52525, 0))  

# # ##--------------------------------------------------------------------------------------------------------

# # Question = 8 ===> Find the Length of a String  

# count = 0
# def count_vowel (string,n):
#     global count
#     if n > len(string)-1:
#         return count
#     if string[n] in "acdefghijklmnopqrstuvwxyz":
#         count+=1
#         return count_vowel(string , n+1)
# string = "education"
# print(count_vowel(string,0))

# # ##--------------------------------------------------------------------------------------------------------

# ## Question = 9  ===>  Count Vowels in a String

# count = 0
# def count_vowel (string,n):
#     global count
#     if n >= len(string):
#         return count
#     if string[n] in "aeiou":
#         count+=1  
#     return count_vowel(string , n+1)
# string = "education"
# print(count_vowel(string,0))

# # ##--------------------------------------------------------------------------------------------------------

# ## Question = 10 ===> Check Whether a String Is a Palindrome

# def pallindrome(string,i,j):
#     if i < j :
#         if string[i] != string[j] :
#             return False
#     else :
#         return True
#     i+=1
#     j-=1
#     return pallindrome(string,i,j)
# string = "faai"
# print(pallindrome(string,0,len(string)-1))



