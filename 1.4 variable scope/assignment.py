###-------------------------------------------------------------------------------------------

# # Question = 1 

def question_first():
    name = "jitesh"
    return name
print(question_first())

###-------------------------------------------------------------------------------------------

# # Question = 2 

student_name = "shashi"
def student_info():
    print(student_name)
student_info()

###-------------------------------------------------------------------------------------------

# # Question = 3 

if True :
    name = "choudhary"
print(name)

###-------------------------------------------------------------------------------------------

# # Question = 4 

for i in range(4):
    count = i 
print(count)

####-------------------------------------------------------------------------------------------

# # Question = 5 
 
# ###  variable scope means the part of programme where a variable can be accessed . 
# ###  Varible lifetime means for when where the varible unbound to its value ( basically lifetime of varible start when function starts and end when function end. )

# # Question = 6 

value = 100
def test():
    value = 200
    print(value)
test()
print(value)

# # OUTPUT  =  200
#              100 

# # Question = 7 

clicks = 0
def click():
    global clicks
    clicks += 1
    print(clicks)
click()
click()

# # Question = 8 

# name = "Ashi"
# def show():
#     print(name)
#     name = "Ravi"
# show()

#  # given code gives an error bcz at the time of function load it decleared a variable name but not its value and we assign the the value after printing the variable we know that python run line by line so in it memory a varible name declear but variable cannot associate(bind) its value so it gives an error. 
#  ERROR NAME ===>  unboundlocalerror 

# # Question = 9 

num = 3 
def my_function1():
    num = 5
    def my_function2():
        # nonlocal num
        print(num)
    return my_function2()
my_function1()

# # Question = 10 

def call_list():
    list = [10,20,30,40,50]
    list.append(50)
    return list
print(call_list())

# # Question = 11 

def counter():
    count = 0
    def local_counter():
        nonlocal count
        count+=1
        return count
    return local_counter
c=counter()
print(c())
print(c())
print(c())

# # Question = 12 

x = 1     
def outer():         
    x = 2         
    def inner():             
        x = 3             
        print(x)         
    inner()         
    print(x)     
outer()     
print(x)

# #########   OUTPUT ===> 3 
#                         2
#                         1

# # Question = 13 
# ######3 ??????????????????????????????????????????


# # Question = 14 

def outer():
    x=5         
    def inner():             
        print(x)         
    inner()         
    print(x)     
outer()     
print(x)

# # Question = 15 

# Variable names like list, string, and sum should usually be avoided because they overwrite built-in functions or data types (a problem known as "shadowing") and make code harder to read.




                                                                