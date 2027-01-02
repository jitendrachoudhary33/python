####~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~`

# string = input("Enter numbers : ")
# target = input("Enter target : ")
# for i in range(len(string)):
#     if string[i]==target[0]:
#         if string[i,i+len(target)]==target:
#             print("Caught")
#             break
# else:
#     print("Escaped")

##################################################

### Question = 2 

# s=input("Enter a string : ")
# for i in range(len(s)) :
#     if s[i].isdigit() and (i+1)<len(s) :
#         if s[i-1].isalpha():
#             print(s[i-1]*int(s[i]+s[i+1]),end="")
#     elif (s[i].isdigit()):
#         if s[i-1].isalpha():
#             print(s[i-1]*int(s[i]),end="")



# s=input("Enter a string : ")
# for i in range(len(s)) :
#     if s[i].isdigit() :
#         print(s[i-1]*int(s[i]),end="")

#### Question = 3 

# s=input("Enter a string : ")
# s1=""
# s2=""
# for i in range(0,int(len(s)/2)):
#     s1+=s[i]
# for i in range(int(len(s)/2),len(s)):
#     s2+=s[i]
# def check_palindrome(string):
#     if len(string) <= 1:
#         return True
#     if string[0] != string[-1]:
#         return False
#     return check_palindrome(string[1:-1])
# if check_palindrome(s1) and check_palindrome(s2):
#     print("Yes")
# else:print("No")


# if s1[::-1]==s1 and s2[::-1]==s2:
#     print("yes")
# else:print("No")

# ## Question = 4 

# c=0
# s=input("Enter a string : ")
# sub=''
# for i in range(len(s)) :
#     for j in range(i+1,len(s)+1):
#         sub=s[i:j]
#         if sub == sub[::-1]:
#             if len(sub)>c:
#                 c=len(sub)
# print(c)

            


#### Question = 5  

# s=input("Enter a string : ").split(" ")
# s.reverse()
# print(" ".join(s))

# ############

# a=""
# fn=""
# s=input("Enter a string : ")
# for i in s :
#     if i == " ":
#         fn=a+" "+fn
#         a=''
#     if i != " " :
#         a+=i
# else:
#     fn=a+" "+fn
# print(fn)



