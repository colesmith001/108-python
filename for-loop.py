"""
a for loop in python is a control structure that lets you repeat a block of code in a sequence

it is used when you know how many times you want to repeat an action or request each element in a collection

for variable in sequence :
    #code block runs for each item in sequence 
"""

#looping through a list 

list = [1,2,3,4,5]
for item in list:
    print(item)

print("---------------------")

#loop through string
for letter in "Hello":
    print(letter)

print("---------------------")

#range( generates sequence of numbers)

for x in range(5):
    print(x)

print("---------------------")

#start and stop range()
for x in range(2,8):
    print(x)

print("---------------------")

#start stop and step
for number in range(0,20,2):
    print(number)

    print("---------------------")


#else in loop
for x in range(3):
    print(x)
else: #run when loop is done
    print("loop has finished")

    print("---------------------")
#break and continue
for x in range(10):
    if x ==5:
        continue #skip 5 to continoue
    if x == 8:
        break
    print(x)

    #enumerate() get the index and the value


fruits = ["apple","cherry","bannana"]
for index, fruit in enumerate(fruits):
    print(index, fruit)

print("---------------------")
#you can choose where counting starts
for index, fruit in enumerate(fruits, start=4):
    print(index, fruit)

#zip( loop through two lists together 
print("---------------------")
names = ["cole","john","courtney"]
scores = [99,97,87]

for name, score in zip(names,scores):
    print(f"{name} scored {score}")

#nested for loops 
print("---------------------")
for row in range(1,4):
    for col in range(1, 4):
        print(f"({row},{col})", end=" ")
    print()#move to a new line after each row finishes


user_number = input("enter your favorite number:")
num = int(user_number)

for row1 in range(1,11):

        print(f"{num} x {row1} = {num*row1}")

print()