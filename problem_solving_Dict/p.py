# ###~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

# student = {
#     "name":"jitesh",
#     "roll_no.":112406,
#     "course":"CSE",
#     "city":"kalol"
# }
# # for i in student :
# #     print(i)                ////// for keys 
# # for i in student :
# #     print(student[i])        /// for values

# for i in student.keys() : 
#     print(i)
# for i in student.values() : 
#     print(i)


# ## ##Question = 2 

# countries_name = {
#          "India" :"New Delhi",
#          "Japan" :"Tokyo",
#          "France" : "Paris",
#          "Brazil" : "Brasília",
#          "Kenya" : "Nairobi"
# }
# for key,value in countries_name.items():
#     print(f"The {key} of India is {value}.")

# #### Question = 4 

# book = {"title": "Python Basics", "author": "R. Sharma", "price": 450}
# print(book.get("title","Not Available"))
# print(book.get("author","Not Available"))
# print(book.get("price","Not Available"))
# print(book.get("publisher","Not Available"))

# #### Question = 5 

# mark = {"rahul":50,"rahul2":95,"rahul4":20,"rahul6":90,"rahul5":80}
# l=[]
# for i in mark :
#     t=0
#     t+=mark[i]
#     l.append(mark[i])
#     m=max(l)
#     minn=min(l)
# print(  f"""Total marks : {t},
# MInimum marks : {minn},
# Maximum marks : {m}.""")

# #### Question = 6 

# product = {"pen":30,"notebook":120,"book":500}
# print(product.get("pen","product not found."))
# print(product.get("bas","product not found."))


# ### Question  = 7 

# s=input("Enter a fruit name : ")
# fruits = {"Apple": 120, "Banana": 50, "Mango": 90}
# if s.title() in fruits.keys():
#     print(True)
# else:print(False)
# n=int(input("Enter price : "))
# if n in fruits.values():
#     print(True)
# else:print(False)

# ## # Question = 8 

# employee = {"as":40000,"ad":30000,"af":50000,"ah":80444,"ak":49000}
# c=0
# for i,j in employee.items():
#     if j > 40000:
#         c+=1
#         print(i)
# print(f"Employee more than 40000 : {c}")

# ### Question = 9 

# numbers = {"a": 11, "b": 24, "c": 37, "d": 48, "e": 50}
# s = [i for i, j in numbers.items() if j % 2 ]
# t = [i for i, j in numbers.items() if j % 2==0 ]
# print(f"Odd value keys : {s}")  ##  ODD
# print(f"Odd value keys : {t}")  ## Even

# #### Question = 10 

# price = {"Pen": 10, "Notebook": 50, "Bag": 700, "Bottle": 250}
# quantity_sold = {"Pen": 120, "Notebook": 45, "Bag": 8, "Bottle": 20}
# d={}
# t=0
# for i in price:
#     d[i]=price[i]*quantity_sold[i]
#     t+=price[i]*quantity_sold[i]
# print(d,f"total : {t}")

#### Question = 11 

# students = {
#     "Aisha": {"Maths": 85, "Science": 96, "English": 78},
#     "Rahul": {"Maths": 62, "Science": 58, "English": 70},
#     "Meena": {"Maths": 95, "Science": 92, "English": 98}
# }
# for i,j in students.items():
#     l=[]
#     t=0
#     c=0
#     for k in j.values() :
#         t+=k
#         c+=1
#     l.append(i)
#     l.append(f"Total marks : {t}")
#     l.append(f"Average : {t/c:.2f}")
#     print(" ".join(l))

#### Question = 12 

# students = {
#     "Aisha": {"Maths": 85, "Science": 96, "English": 78},
#     "Rahul": {"Maths": 62, "Science": 58, "English": 70},
#     "Meena": {"Maths": 95, "Science": 92, "English": 98}
# }
# for i,j in students.items():
#     l=[]
#     t=0
#     for k in j.values() :
#         t+=k
#     l.append(t)
# print(max(l))

#### Question = 13 

# Create a dictionary of products and their stock quantities.
#  Use items() to print the products with stock below 10. 
# Then find the total stock using values().

# d={"pen":20,"pencil":25,"keyboard":28,"book":9,"mouse":8}
# t=0
# l=[]
# for i,j in d.items():
#     t+=j
#     if j<10:
#         l.append(i)
# a,b=l
# print(f"Total stock is {t} Items less than 10 are {a} & {b}")


#### Question = 14 

# Write a menu-driven program with these options:
#  search a contact using get(), show all names using keys(), 
# show all contacts using items(), delete all contacts using clear() and exit.

# a=int(input("""Enter choice number :
#                     1 --> pizza
#                     2 --> burger
#                     3 --> juice :: """))
# d={"1":"pizza","2":"burger","3":"juice"}
# print(d.get(f"{str(a)}","Not found ."))
# for i in d.keys():
#     print(i)
# for i,j in d.items():
#     print(i,":",j)
# d.clear()
# print(d)

