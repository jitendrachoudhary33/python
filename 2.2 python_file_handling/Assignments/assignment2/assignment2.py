# ### ##~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

# # ## Question = 1 ===> Read Student Records from CSV

# import csv
# with open("./student.csv",'r',encoding='utf-8',newline='') as file :
#     reader=csv.reader(file)
#     next(reader)
#     for i in reader :
#         print(i[0]+":"+i[1])


# # ## Question = 2 ===>  Create a CSV File

# import csv 
# with open("./products.csv",'w',encoding='utf-8',newline='')as file :
#     write=csv.writer(file)
#     write.writerow(['name','price'])
#     write.writerows([["Pen", 10], ["Notebook", 50], ["Pencil", 5]])

# # ## Question = 3 ===> Append an Employee to CSV file 

# import csv 
# with open("./employees.csv",'a+',encoding='utf-8',newline='')as file :
#     write = csv.writer(file)
#     write.writerow([103,"Amit"])

# # ## Question = 4 ===>  Read a JSON Dictionary

# import json
# with open('./student.json','r',encoding='utf-8')as file :
#     read = json.load(file)
#     for key ,value in read.items() :
#         print(key,":",value)

# # ## Question = 5 ===>  Create a JSON File

# import json 
# profile = {"name": "Ravi", "skills": ["Python", "Git"], "active": True}
# with open("./profile.json",'w',encoding='utf-8')as file :
#     json.dump(profile, file, indent=4, ensure_ascii=False)


# # ## Question = 6 ===>  Calculate Total and Average Marks from CSV

# import csv 
# with open("./marks.csv",'r',encoding='utf-8',newline='') as file :
#     t=0
#     c=0
#     read_file=csv.reader(file)
#     next(read_file)
#     for i in read_file :
#         t+=int(i[1])
#         c+=1
# print(f"Total : {t}")
# print(f"Averange : {t/c}")

# # ## Question = 7  ===>  Filter Passed Students into a New CSV File

# import csv 
# with open("./student.csv",'r',encoding='utf-8',newline='') as file :
#     with open("./passed.csv",'w',encoding='utf-8',newline='') as passed_file :
#         read = csv.reader(file)
#         next(read)
#         write = csv.writer(passed_file)
#         write.writerow(['name','marks'])
#         for i in read :
#             n,m = i
#             print(n,m)
#             if int(m)>=40:
#                 write.writerow([n,m])

# ## QUestion = 8 ===>  Search for a Product in a CSV File

# data = {}
# t=input("Enter a product : ")
# with open("./products.csv",'r',encoding='utf-8',newline='') as file :
#     reader=csv.reader(file)
#     for i in reader:
#         data[i[0]]=i[1]
# print(data.get(t,"Product not found"))

# ## Question = 9  ===> Find the Highest Scoring Student from JSON.

# import json
# with open('./students1.json','r',encoding='utf-8') as file:
#     n=json.load(file)
#     d={}
#     m=0
#     for i in n :
#         if int(i['marks']>m):
#             m = int(i['marks'])
#     for j in n :
#         if int(j['marks']) == m :
#             d[j['name']]=m
# for key,value in d.items():
#     print(key,":",value)

# ## Question = 10  ===> Update a JSON Record.

import json 
with open("./inventory.json",'r',encoding='utf-8')as file :
        idd=int(input("Enter id no. : "))
        t=int(input("Enter upadated quantity : "))
        a=json.load(file)
        l=[]
        d={}
        d2={}
        for i in a :
            if int(i['id']) == idd :
                d['id']=i['id']
                d["name"]=i['name']
                d['quantity']=t
            else:
                d2['id']=i['id']
                d2["name"]=i['name']
                d2['quantity']=i['quantity']
        l.extend([d,d2])
print(l)
                
with open("./inventory.json",'w',encoding='utf-8')as inv_file :
    json.dump(l,inv_file,indent=4,ensure_ascii=False)
    
