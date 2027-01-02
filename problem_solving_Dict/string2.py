####~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

#### Question = 1 

# d={}
# s=input("Enter a string : ")
# t=input("Enter a word : ")
# for i in t:
#     c=0
#     for j in s :
#         if i == j :
#             c+=1
#     d[i]=c
# a=[]
# for i in d.values():
#     a.append(i)
# c=a[0]
# for k in a :
#     if c<k:
#         c=k
# print(c)  

#### Question = 2 

# t=0
# s=input("Enter a string : ")
# for i in s :
#     t+=ord(i)-96
# print(t)

#### Question = 3 

# c=0
# sub=''
# s=input("Enter a string : ")
# for i in range (len(s)):
#     for j in range (i+1,len(s)+1):
#         sub=s[i:j]
#         if sub[0] == sub[-1] :
#             c+=1
# print(c)

#### Question = 4 

# def is_prime(n):
#     t=0
#     for i in range (2,n+1):
#         if n%i==0:
#             t+=1
#     if t==1 :
#         return True
#     else:return False

# c=0
# sub=''
# s=input("Enter a string : ")
# for i in range (len(s)):
#     for j in range (i+1,len(s)+1):
#         sub=s[i:j]
#         if is_prime(len(sub)) :
#             c+=1
# print(c)


#### Question = 5 


# n=int(input("Enter number of countries you want to written : "))
# for i in range(n):
#     country=input(f"Enter {i+1} country name : ").lower().strip()
#     if country == "india" :
#         c=i+1
# print(c)










