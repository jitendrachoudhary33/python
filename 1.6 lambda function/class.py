# ###--------------------------------------------------------------------------------------------------

# square = lambda number : number*number 
# number = 3
# print(square(5))
# print(square(number))

# ###--------------------------------------------------------------------------------------------------

greater = lambda a,b : a if a>b else b 
print(greater(20,30))

# ###--------------------------------------------------------------------------------------------------

check = lambda a : "Positive" if a > 0 else "Zero" if a == 0 else "Negative"
print(check(10))

# ###--------------------------------------------------------------------------------------------------

marks = lambda m : "A" if m>=90 else "B" if m>=75 else "Pass" if m>=35 else "Fail"
print(marks(80))

# ###--------------------------------------------------------------------------------------------------

#####################             

words = ["cat","dog","dinosaur","horse","ant"]
result = sorted(words,key=lambda word : ascii(word))
print(result)

numbers = [10,20,50,40,60,30]
ans  = sorted(numbers,key= lambda number : number//10)
print(ans)


