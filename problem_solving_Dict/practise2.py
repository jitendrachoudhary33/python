#####~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~`

# ### Question = 1 
##### Read a line of text. Count only the letters. Ignore spaces, digits and punctuation.

# a=input("Enter string : ").lower()
# c=0
# for i in a :
#     if i.isalpha() :
#         c+=1
# print("Letters",c)

# #### Question = 2 
##### Read a line of text. Count digits and spaces separately. Count each digit of a number.

# a=input("Enter string : ")
# c=0 
# d=0
# for i in a :
#     if i.isspace():
#         c+=1
#     if i.isdigit():
#         d+=1
# print("Digit",d)
# print("space",c)
    
# ### Question = 3 
# #### Read a line of text and then a single letter. Count how many times the letter appears, ignoring case.

# a=input("Enter string : ").lower()
# t=input("Enter target : ").lower()
# c=0
# for i in range(len(a)) :
#     if a[i] == t:
#         c+=1
# print(t,":",c)

# ### Question = 4 
# ### Read a line of text. Count all vowels, including repeated vowels. Ignore non-letter characters.

# a=input("Enter string : ").lower()
# c=0
# for i in range(len(a)) :
#     if a[i] in "aeiou":
#         c+=1
# print("Vowels : ",c)

# #### Question = 5 
#### Read a line of text. Count only letters that are not vowels. Ignore digits, punctuation and spaces.

# c=0
# n=input("Enter a string : ")
# for i in n :
#     if i.isalpha() and i not in "aeiou":
#         c+=1
# print(f"consonants : {c}")

# #### Question = 6 
#### Read a product code. Count uppercase and lowercase letters separately. Ignore all other characters.

# n=input("Enter a string : ")
# c=0
# cu=0
# for i in n :
#     if "A"<=i<="Z":
#         c+=1
#     if "a"<=i<="z":
#         cu+=1
# print(f"UpperCase : {c}")
# print(f"LowerCase : {cu}")

# #### Question = 7 

# n=input("Enter a string : ").strip().lower()
# c=0
# cu=0
# for i in n :
#     if i.isalpha() and i in "aeiou":
#         c+=1
#     if i.isalpha() and i not in "aeiou":
#         cu+=1
# print(f"vowels : {c}")
# print(f"consonants : {cu}")

# ### Question = 8 

# n=input("Enter a string : ")
# c=0
# cu=0
# for i in n :
#     if "A"<=i<="Z":
#         c+=1
#     if "a"<=i<="z":
#         cu+=1
# print(f"UpperCase : {c}")
# print(f"LowerCase : {cu}")

# #### Question = 9 

# n=input("Enter a string : ").strip().split(" ")
# t=0
# for i in n :
#     t+=int(i)
# print(f"TOtal : {t}")

# #### Question = 10 

# n=input("Enter a string of numbers : ").strip().split(" ")
# e=0
# o=0
# for i in n :
#     if int(i)%2==0:
#         e+=1
#     if int(i)%2==1:
#         o+=1
# print(f"Even count : {e}")
# print(f"Odd count : {o}")

# ### Question = 11 

# n=list(map(int,input("Enter a string of numbers : ").strip().split(" ")))
# t=int(input("Enter a target : "))
# print(n.count(t))

# #### Question = 12 

# n=list(map(int,input("Enter a string of tempratures : ").strip().split()))
# e=max(n)
# o=min(n)
# print(f"Highest temp : {e}")
# print(f"Lowest temp : {o}")

# ### Question = 13 

# n=list(map(int,input("Enter a string of visitors count : ").strip().split()))
# e=max(n)
# c=n.count(e)
# print(f"Most visitors : {e}")
# print(f"Days : {c}")

# ### Question = 14 

# n=list(map(int,input("Enter a string of visitors count : ").strip().split()))
# e=min(n)
# c=n.count(e)
# print(f"Lowest price : {e}")
# print(f"Tickets : {c}")

# ### Question = 15 

# n=list(map(int,input("Enter a string of visitors count : ").strip().split()))
# e=max(n)
# c=n.count(e)
# print(f"Longest jump : {e}")
# print(f"count : {c}")

# ### Question = 16 

# n=list(map(int,input("Enter a string of visitors count : ").strip().split()))
# e=min(n)
# c=n.count(e)
# print(f"Fastest time : {e}")
# print(f"count : {c}")

# ### Question = 17 

# a=set()
# n=input("Enter a string of numbers : ").strip().split(" ")
# for i in n :
#     a.add(int(i))
# print(sorted(a))

# ### Question = 18 

# a=set()
# n=input("Enter a string of numbers : ").strip().split(" ")
# for i in n :
#     a.add(i)
# print(f"Cities : {len(a)}")

## ## Question = 19 

# a={5 ,9 ,12 ,15}
# t=int(input("Enter a target : "))
# if t in a:
#     print("Booked")
# else:
#     print("Not found")

# ## Question = 20 

# a=set()
# n=input("Enter a string of numbers : ").strip().split(" ")
# l=len(n)
# for i in n :
#     a.add(int(i))
# print(f"Repeat scans : {l-len(a)}")

# ## Question = 21 

# a={"chess", "music" ,"cricket"}
# b={"music", "dance", "chess", "chess"}
# print(f"Shared hobbies : {len(a&b)}")

# ### Question = 22 


