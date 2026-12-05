# ## ----------------------------------------------------------------------------------------------------## #

# # Question = 1 

numbers = (2,1,5,3,6)
print(numbers)

# # Question = 2 

student = ("jitesh","rajasthan",20)
print(student)

# # Question = 3 

fruits = ("Apple","Banana","Grapes","Pineapple","Orange")
print(fruits)

# # Question = 4 

numbers = (1,2,3,4,5,6,7,8,9,10)
print(numbers[2])
print(numbers[6])

# # Question = 5 

numbers = (1,2,3,4,5,6,7,8,9,10)
print(numbers[::-1])

# # Question = 6 

nums1 = (1,2,3)
nums2 = (3,5,6)
nums = nums1+nums2
print(nums)

# # Question = 7 

nums = (10,40,60)
print(nums*3)

# # Question = 8 

nums = (10,30,50,30,50,40)
if 50 in nums :
    print(True)

# # Question = 9 

nums = (10,30,50,30,50,10,40)
count = 0 
for i in nums :
    if 10 == i :
        count += 1 
print(count)

# # Question = 10 

nums = (10,30,50,30,50,40)
mini = min(nums)
maxi = max(nums)
print(mini)
print(maxi)
print(len(nums))

# # Question = 11 

nums = (10,30,50,30,50,40)
for i in nums :
    print(i)


# # Question = 12 

nums = ("string")
print(type(nums))

# # Question = 13 

# nums = (10,30,50,30,50,40)
# nums[3] = 40
# print(nums)         ###  bcz tuple is immutable .

# # Question = 14 

student_bio = ("jitesh",20,60)
name , age , marks = student_bio
print(name)
print(age)
print(marks)

# # Question = 15 

nums = (1,2)
a,b = nums
nums = 3,4
print(a)
print(b)


######################################################################################################################