## #~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

# ## Question = 1  ===>  Create a Student File

file = open("./students1.txt",'w',encoding='utf-8')
file.write("Rahul")
file.close()

# ## Question = 2 ===>  Read an Entire File.

file = open("./message.txt",'r',encoding='utf-8')
print(file.read())
file.close()

# ## Question = 3 ===>  Read the First Two Lines.

with open("./students.txt",'r',encoding='utf-8') as file :
    print(file.readline().strip())
    print(file.readline().strip())

# ## QUestion = 4 ===> Read All Lines as a List.


with open("./students.txt",'r',encoding='utf-8') as file :
    print(file.readlines())

# ## Question = 5 ===> Append a New Student.

with open("./student3.txt","+a",encoding='utf-8') as file :
    file.write("\nAmit")
    file.seek(0)
    print(file.read())
    
# ## Question = 6 ===> Count Lines in a File.

with open("./notes.txt",'r',encoding='utf-8') as file :
    a = (len(file.readlines()))
    print(f"Total lines : {a}")

# ## Question = 7 ===> Count Words in a File.

with open("./story.txt",'r',encoding='utf-8') as file :
    a=file.read().split()
    b=len(a)
    print(f"Total words : {b}")
    
# ## Question = 8 ===> Calculate Total and Average Marks.

with open("./marks.txt",'r',encoding='utf-8') as file :
    t=0
    c=0
    a=(file.readlines())
    for i in a :
        if i.strip() != " ":
            t+=int(i)
            c+=1
print(f"Total Marks : {t}\nAverage Marks : {t/c}")

# ## Question = 9 ===> Copy File Contents.

with open("./source.txt",'r',encoding='utf-8') as file :
    content = file.read()
with open("./destination.txt",'w',encoding='utf-8') as copy_file :
    copy_file.write(content)

# ## Question = 10 ===>  Read a File Outside the Current Directory.

# with open("project/data/marks.txt",'r','utf-8') as file :
#     print(file.read())

# ## Question = 11 ===>  Separate Even and Odd Numbers.

with open("./number.txt",'r',encoding='utf-8')as file:
    with open('./even.txt','w',encoding='utf-8')as even_file:
        with open('./odd.txt','w',encoding='utf-8')as odd_file:
            a=file.read().split()
            for i in a :
                if i.strip() != "":
                    if int(i)%2==0:
                        even_file.writelines(f"{i}\n")
                    else:odd_file.writelines(f"{i}\n")

# ## Question = 12 ===> Remove Blank Lines.


with open("./raw.txt", "r",encoding='utf-8') as file:
    with open("./clean.txt", "w",encoding='utf-8') as clean_file:
        for line in file:
            if line.strip() != "":
                clean_file.write(line)

# ## Question = 13 ===> Search for a Word.

# with open("./message.txt",'r',encoding='utf-8') as file :
#     c=0
#     a = input("Enter a word : ").lower()
#     b=file.read().split()
#     for i in b :
#         if i.lower() == a.strip() :
#             c+=1
# print(a,c)

# ## Question = 14 ===> Generate a Student Result Report.

with open('./marks1.txt','r',encoding='utf-8') as file :
    with open('./result.txt','w',encoding='utf-8') as result_file:
        for i in file :
            if i != "":
                n,m=i.split(" ")
                if int(m)>=40:
                        result_file.write(f'{n}:Pass\n')
                else:
                        result_file.write(f'{n}:Fail\n')

# ## Question = 15  ===>   Append Without Joining Lines.

with open('./dairy.txt','a',encoding='utf-8') as file :
        string = input("Enter a string : ")
        file.write(f"\n{string}")

    

