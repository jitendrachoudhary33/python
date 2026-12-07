# # Q1
# set = {4,2,4,7}
# print(set)

# # Q2
# numbers = {1,3,5,7}
# print(5 in numbers)

# # Q3
# numbers = {2,4,6}
# value = 8
# numbers.add(value)
# print(numbers)

# # Q4
# numbers = {10, 20, 30, 40}
# numbers.remove(20)
# print(numbers)

# # Q5
# s = {"red", "blue", "red", "green", "blue"}
# print(len(s))

# # Q6
# a = {1,2,3}
# b = {3,4,5}
# print(a | b)
# print(a.union(b))

# # Q7
# a = {2,4,6,8}
# b = {1,2,3,4}
# print(a & b)
# print(a.intersection(b))

# # Q8
# a = {1,2,3,4}
# b = {3,4,5}
# print(a-b)

# # Q9
# a = {1,2,3,4}
# b = {3,4,5,6}
# print(a ^ b)
# print(a.symmetric_difference(b))

# # Q10
# a = {5,10,15,20}
# b = [10,25]
# for i in b:
#     a.discard(i)
# print(a)

# # Q11
# s1 = {101,102,103,104,105}
# s2 = {103,104,105,106}
# print(len(s1.intersection(s2)))

# # Q12
# a = {1,2,3,4}
# b = {3,4,5,6}
# print(a-b)
# print(b-a)

# # Q13
# a = {"Asha", "Ben", "Dev"}
# b = {"Ben", "Cara", "Dev", "Eli"}
# print(len(a.union(b)))

# # Q14

# s1 = {"Python", "SQL", "Git"}
# s2 = {"Python", "Git", "HTML"}
# print(s1-s2)

# # Q15
# s1 = {1, 2, 3, 4}
# s2 = {2, 3, 5}
# s3 = {3, 4, 6}
# print((s1.intersection(s2)).union(s1.intersection(s3))-s1.intersection(s2.intersection(s3)))