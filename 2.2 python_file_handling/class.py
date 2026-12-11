# ##-------------------------------------------------------------------------------------------------------------------------------## #

# ##~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~#

# file = open("./other.txt" ,"r", encoding="utf-8")
# print(file.read())

file = open("./other.txt", "r", encoding="utf-8")
# for line in file:
#     print(line.strip())
# file.close()
e=0
f=0
for line in file :
    # if " " in line.strip():
    if line.strip() == "" :
    # print(file.readlines())
        e += 1
    # elif " " not in line.strip():
    else:
    # elif line.strip() != "":
        f+=1
file.close()
print(e,f)

# ##~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~## #

file = open("./marks.txt","r",encoding="utf-8")
c = 0 
tm = 0
for marks in file: 
    
    print(marks,end="")
# print(file.read())












