# # ##--------------------------------------------------------------------------------------------------------

# # Question = 1  ==> Sum of Digits at Even Positions

# digit = 0 
# def sum_even_position (n):
#     global digit
#     digit += 1 
#     if n < 10 :
#         if digit % 2 == 0 :
#             return n
#         return 0 
#     # print(digit)
#     if digit % 2 == 0 :
#         # print(digit)
#         return( n%10 + sum_even_position(n//10))
#     return sum_even_position(n//10)
# print(sum_even_position(583246))

# ########################################################

# def sum_even_position(n,position=1):
#     if n == 0 :
#         return 0
#     if position % 2 == 0 :
#         return n%10 + sum_even_position(n//10 , position+1)
#     else :
#         return sum_even_position(n//10,position+1)
# print(sum_even_position(583246))



# # ##--------------------------------------------------------------------------------------------------------

# # Question = 2 ===> Reverse a Number Without Converting It to a String

# def reverse_number(n):
#     store = n%10 
#     left = n//10
    
#     if n < 10  :
#         return n
#     print(store,end="")
#     return reverse_number(left)
# print(reverse_number(4827))

# # ##--------------------------------------------------------------------------------------------------------

# # Question = 3 ===>  Check Whether a String Is a Palindrome

# def check_pallindrome(string,m=0):
#     if m >= len(string)-m-1:
#         return True
#     else: 
#         if string[m] == string[len(string)-m-1] :
#             return check_pallindrome(string , m+1)
#         else :
#             return False
# print(check_pallindrome("naman"))

###################################################################

# def check_palindrome(string):
#     if len(string) <= 1:
#         return True
#     if string[0] != string[-1]:
#         return False
#     return check_palindrome(string[1:-1])
# print(check_palindrome("level"))   
# print(check_palindrome("hello"))   

# #######################################
 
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

# # ##--------------------------------------------------------------------------------------------------------

# Question = 4 ===>  Count a Character in a String

def count_char (string,m) :
    










