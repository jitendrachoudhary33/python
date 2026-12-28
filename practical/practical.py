
# ### Question = 1 

# line = input("Enter a line : ")
# u=0
# l=0
# for i in line :
#     if "A" <= i <= "Z" :
#         u+=1
#     if "a" <= i <= "z" :
#         l+=1
# print(f"Uppercase = {u}")
# print(f"Lowercase = {l}")

### Question  = 2 

lst = input("Enter a string of number seprated by " " : ").split()
lowest_score = min(lst)
c=0
for i in lst :
    if i==lowest_score:
        c+=1
print(f"Lowest Score = {lowest_score}")
print(f"Count = {c}")

### Question = 3 

student = {201,202,204,205}
t=int(input("Enter a target : " ))
c=0
if t in student :
    print("Submitted")
if t not in student:
    print("Not submitted")









