# # ##-------------------------------------------------------------------------------------------------------------------------------## #

# # ##~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~#

# # file = open("./other.txt" ,"r", encoding="utf-8")
# # print(file.read())

# file = open("./other.txt", "r", encoding="utf-8")
# # for line in file:
# #     print(line.strip())
# # file.close()
# e=0
# f=0
# for line in file :
#     # if " " in line.strip():
#     if line.strip() == "" :
#     # print(file.readlines())
#         e += 1
#     # elif " " not in line.strip():
#     else:
#     # elif line.strip() != "":
#         f+=1
# file.close()
# print(e,f)

# # ##~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~## #

# file = open("./marks.txt","r",encoding="utf-8")
# c = 0 
# tm = 0
# for marks in file: 
    
#     print(marks,end="")
# # print(file.read())

# ##~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~$## #

# file = open("./marks.txt", "w", encoding="utf-8")
# file.writelines(["Rahul\n", "Priya\n", "Amit\n"])
# file.close()

# ##~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~## #

# with open("./marks.txt","r",encoding="utf-8") as file :
#     t=0
#     for i in file:
#         # print(i)
#         for j in i[1:-2]:
#             if j !=",":
#                 t+=int(j)
#     print(t)

# ##~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~## #

########### ["apple","banana","apple","banana"]

# with open("./marks.txt","r",encoding="utf-8") as file :
#     dic={}
#     c=0
#     for i in file:
#         print(i)
#         for j in i[1:-1]:
#             a=j.strip(",")
#             print(a,end="")
#             if a not in dic:
#                 c=1
#                 dic[a]=c
#             else:
#                 c+=1
#     print(dic)

# ####################################################################


# with open("./other.txt","w+",encoding="utf-8") as file :
#     # print(file.write("javascript"))
#     file.seek(0)
#     print(file.read())


# ##########################################################################

# with open("./practise.txt","w+",encoding="utf-8") as file :
#     # file.write("python")
#     file.writelines(['jainam\n','dada\n','naman\n','daksh'])
#     file.seek(0)
#     print(file.read())

# #################################################################################

# with open("./marks.txt","r",encoding="utf-8") as file :
#     # a=file.read()
#     print(repr(file.readline().strip()))

# #################################################################################
# #########   SUM OF LINES AND AVERAGE ############
# with open("./marks.txt","r",encoding="utf-8")as file:
#     t=0
#     c=0 
#     for line in file:
#         if line.strip()!="":
#             t+=int(line)
#             c+=1
# with open("./result.txt","w",encoding="utf-8")as file: 
#     file.writelines(f"Total : {t}\nAverage : {t/c}\nLines : {c}")

# ####################################################

# with open("./other.txt","r",encoding="utf-8") as file :
#     d = {}
#     hig_c = 0
#     a = file.read().split()
#     for i in a :
#         d[i] = d.get(i,0)+1
# print(d)
# for key,value in d.items():
#     if value>hig_c:
#         hig_c=value
# # print("highest count is :",hig_c)

# ########################################################

# with open("./other.txt","r",encoding="utf-8") as file :
#     a = file.read()
#     lines = (a.splitlines())
#     words = (a.split())
#     print(lines)
#     ch = len(a)
#     s=f'Lines:{lines}\nWords:{words}\nCharacters:{ch}'
# print(s)

# ######################################################

# import csv 
# with open("./student.csv",'r',encoding="utf-8") as file :
#     reader = csv.reader(file)
#     for i in reader :
#         print(i)

###########################################################

# import csv 
# with open("./student.csv",'r',encoding='utf-8') as file :
#     reader = csv.DictReader(file)
#     for i in reader :
#         print(i['name'])

#############################################################

# import csv
# with open("./write.csv",'w',encoding="utf-8") as file :
#     write = csv.writer(file)
#     write.writerow(['name','marks'])

###############################################################

# import csv 
# with open("./write.csv",'w',encoding="utf-8")as file :
#     write = csv.writer(file)
#     write.writerows([['name','marks'],['ravi',90]])

###############################################################

# import json
# with open("./student.json",'r',encoding="utf-8")as file :
#     reader = json.load(file)
#     print(reader)

##################################################################

# import json
# students = {"name":"jitesh","marks":90,"course":"python"} 
# with open("./write.json",'w',encoding='utf-8')as file:
#     json.dump(students,file,indent=4,ensure_ascii=False)
   
    
    




    





