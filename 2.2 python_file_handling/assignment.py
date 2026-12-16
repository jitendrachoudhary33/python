# ##~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~## #

# Question 1 - Create a Student File

with open("students.txt", "w") as file:
    file.write("Rahul")


# Question 2 - Read an Entire File

with open("message.txt", "r") as file:
    print(file.read())


# Question 3 - Read the First Two Lines

with open("subjects.txt", "r") as file:
    print(file.readline(), end="")
    print(file.readline(), end="")


# Question 4 - Read All Lines as a List

with open("colors.txt", "r") as file:
    lines = file.readlines()
    print(lines)


# Question 5 - Append a New Student

with open("students.txt", "a") as file:
    file.write("Amit\n")


# INTERMEDIATE


# Question 6 - Count Lines in a File

count = 0
with open("notes.txt", "r") as file:
    for line in file:
        count += 1
print("Total lines:", count)


# Question 7 - Count Words in a File

with open("story.txt", "r") as file:
    words = file.read().split()
print("Total words:", len(words))


# Question 8 - Calculate Total and Average Marks

total = 0
count = 0
with open("marks.txt", "r") as file:
    for line in file:
        if line.strip() != "":
            total += int(line)
            count += 1
if count > 0:
    print("Total:", total)
    print("Average:", total / count)
else:
    print("No marks available")


# Question 9 - Copy File Contents

with open("source.txt", "r") as file:
    data = file.read()

with open("destination.txt", "w") as file:
    file.write(data)


# Question 10 - Read a File Outside the Current Directory

with open("../data/marks.txt", "r") as file:
    print(file.read())
