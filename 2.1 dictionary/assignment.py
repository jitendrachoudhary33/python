# # Question = 1 

dic = {
    "name":"jitesh",
    "age":20
}
print(dic)

a=dict(name="jitesh",age=20)
print(a)

# # Question = 2 

dic = {'name': 'Ravi', 'city': 'Pune'}
print(dic["city"])

# # Question = 3 

dic = {'item': 'pen', 'price': 10}
dic['price']=15
print(dic)

# # Question = 4 

dic={'name': 'Mina'}
dic["course"] = "python"
print(dic)

# # Question = 5 

dic={'red': '#f00', 'green': '#0f0', 'blue': '#00f'}
dic.pop("blue")
print(dic)

# # Question = 6 

dic = {'Math': 90, 'Science': 85, 'English': 88}
for i,j in dic.items() :
    print(i,j)

# # Question = 7 

dic = {'name': 'Arun', 'age': 20}
print(dic.get("city","unknown"))

# # Question = 8 

total = 0 
dic = {'book': 120, 'pen': 15, 'bag': 500}
for i in dic.values():
    total += i
print(total)

# # Question = 9 

a={'a': 1, 'b': 2}
b={'b': 5, 'c': 3}
a.update(b)
print(a)

# # Question = 10 

dic = {}
count = 0 
fruits = "apple pear apple mango pear apple".split()
for i in range(len(fruits)) :
    if dic.values()!=fruits[i]:
        dic[fruits[i]]=count
        # count =0
    count+=1
print(dic)

# # Question = 11 

dic = {'Asha': 82, 'Ravi': 95, 'Mina': 88}
maximum = 0
for i in dic:
    # print(dic[i])
    if dic[i]>maximum:
        maximum=dic[i]
        d=i
print(d,maximum)

# # Question = 12 

dic={'Asha': {'Math': 90, 'Science': 85}, 'Ravi': {'Math': 78, 'Science': 92}}

print(dic["Ravi"]["Science"])

# # Question = 13 

dic = {'Asha': 101, 'Ravi': 102, 'Mina': 103}
dic1={}
for i,j in dic.items():
    dic1[j]=i
print(dic1)

# # Question = 14 

dic={'tea': 40, 'juice': 60, 'coffee': 80, 'water': 20}
for i in sorted(dic.keys()):
    if dic[i]>=60:
        print(i,dic[i])

# # Question = 15 

dic={'Sales': ['Asha', 'Ravi'], 'Tech': ['Mina', 'Ravi']}
dic1={}

# for i in dic:
#     for j in dic[i] :
#         if j not in dic1:
#             dic1[j]=i
#         else:
#             dic1[j]+=", "+i


for key,value in dic.items():
    for name in value :
        if name not in dic1 :
            dic1[name]=key
        else:dic1[name]+=","+key
        #     dic1[name]=[]
        # dic1[name].append(key) 

# print(dic1)
for key,value in sorted(dic1.items()):
    print(f"{key}:{value}")


# ###############################################################################################################

