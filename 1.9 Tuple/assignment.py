##----------------------------------------------------------------------------------------------## # 

# # Question = 1 

nums =(2,4,5)
print(nums)

# # Question = 2 

# nums = tuple(input("Enter colors: ").split())
# print(nums)
colors = ("red","black","blue")
print(colors[0])
print(colors[1])

# # Question = 3  

nums =  (12, 5, 8, 20, 3)
print(len(nums))

# # Question = 4 

fruits = ("apple", "mango", "pear")
if "mango" in fruits :
    print(True)
# print("mango" in fruits)
print("banana" in fruits)

# # Question = 5 

nums = (2, 4, 6, 8, 10, 12)
print(nums[1:4])

# # Question = 6 

a = (1, 3, 5)
b = (2, 4)
c = a+b
print(c)

# # Question = 7 

a = ("ha", "ho")
print(a*3)

# # Question = 8 

count = 0
tuples = (5, 2, 5, 7, 5, 8)
target = int(input("Enter target : "))
for i in tuples :
    if i == target :
        count += 1 
print(count)

# # Question = 9 

nums = (14, 3, 9, 6)
print(f"""maximum is : {max(nums)}""")
print(f"""manimum is : {min(nums)}""")
sum = 0 
for i in nums :
    sum += i 
print(sum)

# # Question = 10 

t = ("Mina", 21, "Pune")
a,b,c = ("Mina", 21, "Pune")
print(a)
print(b)
print(c)

# # Question = 11 

nums = (3, 6, 9, 12, 15)
print(nums[::-1])

# # Question = 12 

nums = (10, 20, 30, 40, 50)
a,*b,c = (10, 20, 30, 40, 50) 
print(a)
print(b)
print(c)

# # Question = 13 

nums = (8, 4, 6, 4, 2)
print(nums.index(4))

# # Question = 14 

nums = (5, 10, 15, 20)
nums = nums + (25,)
print(nums)

# # Question = 15 

nums = (7,12)
a,b = (7,12)
a,b = b,a 
print(a)
print(b)

# ##--------------------------------------------------------------------------------------------------------## 