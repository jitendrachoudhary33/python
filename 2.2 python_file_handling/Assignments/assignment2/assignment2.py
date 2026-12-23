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

# import json 
# with open("./inventory.json",'r',encoding='utf-8')as file :
#         idd=int(input("Enter id no. : "))
#         t=int(input("Enter upadated quantity : "))
#         a=json.load(file)
#         l=[]
#         d={}
#         d2={}
#         for i in a :
#             if int(i['id']) == idd :
#                 d['id']=i['id']
#                 d["name"]=i['name']
#                 d['quantity']=t
#             else:
#                 d2['id']=i['id']
#                 d2["name"]=i['name']
#                 d2['quantity']=i['quantity']
#         l.extend([d,d2])
# print(l)
                
# with open("./inventory.json",'w',encoding='utf-8')as inv_file :
#     json.dump(l,inv_file,indent=4,ensure_ascii=False)
    
# ## Question = 11 ===>  Convert CSV to JSON.

# import csv,json
# with open("./students11.csv",'r',encoding='utf-8',newline='')as file :
#     li=[]
#     reader = csv.DictReader(file)
#     for i in reader: 
#         i['marks'] = int(i['marks'])
#         li.append(i)
#     # print(li)
# with open('./students11.json','w',encoding='utf-8') as stu_file :
#     json.dump(li,stu_file,indent=4,ensure_ascii=False)
    
# ## Question = 12  ===> Convert JSON to CSV.

# import csv,json

# with open('./employees.json','r',encoding='utf-8') as file :
#     with open('./employees11.csv','w',encoding='utf-8',newline='') as emp_file :
#         writer = csv.writer(emp_file)
#         l=[]
#         read = json.load(file)
#         for j,k in read[0].items():
#             l.append(j)
#         writer.writerow(l)
#         for m in range(len(read)):
#             kl=[] 
#             for l in read[m].values():
#                 kl.append(l)
#             writer.writerows([kl])
# print(kl)
    


# ## Question = 13  ===> Generate a Department-wise Salary Summary
    
# import json,csv
# with open("./employee13.csv",'r',encoding="utf-8") as file :
#     ds={}
#     read = csv.DictReader(file)
#     for i in read :
#         t=0
#         if i['department'] in ds :
#             ds[i['department']]['count']+=1
#             ds[i['department']]['total_salary']+=int(i['salary'])
#         else:
#             ds[i['department']]={"count": 1, "total_salary": int(i['salary'])} 
        
# print(ds)





# ## Question = 14 ===> Generate a Student Result Report

# import json,csv
# with open('./result.json','r',encoding='utf-8') as file :
#     l=[['name','total','average','result']]
#     read = json.load(file)
#     for i in read:
#         t=[]
#         total=0
#         c=0
#         a="pass"
#         for b in i['marks'].values():
#             if b < 40:
#                 a="fail"
#             total+=b
#             c+=1
#         avg=total/c
#         t.append(i['name'])
#         t.append(total)
#         t.append(avg)
#         t.append(a)
#         l.append(t)

#         print(t)
            
# with open('./report.csv','w',encoding='utf-8',newline='') as csv_file:
#     writer=csv.writer(csv_file)
#     writer.writerows(l)




# ## Question = 15 

# {
#     "products": {
#         "P101": {"name": "Pen", "quantity_sold": 8, "revenue": 80},
#         "P102": {"name": "Notebook", "quantity_sold": 2, "revenue": 100}
#     },
#     "total_revenue": 180
# }
# import csv,json
# d={}
# file = open('./sales.csv','r',encoding='utf=-8')
# pro_file = open('./product15.json','r',encoding='utf-8')
# readjson = json.load(pro_file)
# print(readjson)
# readcsv = csv.reader(file)
# d['products']=readjson
# # d['products']['']['quantity_sold']=8
# for i in readcsv:
#     # if i not in 
#         # d['products']=i
#     print(i[1])
# print(d)









