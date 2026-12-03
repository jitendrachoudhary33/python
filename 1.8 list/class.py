# ##__________________________________________________________________________________________________________________________## #

# ## ------------####

# numbers = [10, 20]
# numbers.extend([30, 40])
# print(numbers)
# # [10, 20, 30, 40]


# ###################

# nums = [10,20,30,40,50]
# del nums[0:]
# print(nums)


# ###################

# nums = [10,20,30,40,50]
# nums.append(200)
# nums.extend([1,2])

# print(nums)

# ########################

# nums = [10,20,30,50,20,40,30]

# print(nums.index(30))
# print(nums.count(10))
# nums.sort()
# print(nums)
# nums.reverse()
# print(nums)

###############################################

# matrix = [
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]

# for i in range(len(matrix)):
#     if i%2==1 :
#         for j in range(len(matrix[0])-1,-1,-1):
#             print(matrix[i][j],end=" ")
#     else :
#         for j in range(len(matrix[0])):
#             print(matrix[i][j],end=" ")
        
# #############################################

# matrix = [
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]

# for i in range(len(matrix)):
#         for j in range(len(matrix[0])):
#             print(matrix[j][i],end=" ")
#         print()

##############################################

# numbers = [30, [10, 20], 10]
# new_list = numbers.copy()
# # print(numbers)
# numbers[0] = 20
# # print(numbers)
# new_list[1][0] = 50
# print(new_list)
# print(numbers)

#################################################

# import copy 
# numbers = [30, [10, 20], 10]
# new_list = copy.deepcopy(numbers)
# # print(numbers)
# numbers[0] = 20
# # print(numbers)
# new_list[1][0] = 50
# print(new_list)
# print(numbers)


