"""
lists are used to store multiple items in a single variable
think of them like "box that can hold multiple items
lists are created with squared [] brackets
"""

my_list = [10, 20, 30, 40, 50]
print(my_list)


#mixed list 
mixed_list = [1, "apple", 3.5, True]
print(mixed_list)

# accesing list items
fruits =["apple","bannana","cherry"]
print(fruits[1])

#you can also use a negative index to count in reverse

print(fruits[-1])

#slicing in a list 
# slicing lets you grab a range of items using [start:stop]
#it includes the start but stops before stop

number = [0,1,2,3,4,5,6,7,8,9]
print(number[2:5])

#modifying list items 
fruits[1] = "orange"
print(fruits)

#adding items
fruits.append("mango")
print(fruits)

fruits.insert(1,"kiwi")
print(fruits)

fruits.extend(["grapes","watermelon"])
print(fruits)

fruits.remove("apple")
print(fruits)

fruits.pop()
print(fruits)

#fruits.clear()
print(fruits)

#looping through a list
for fruit in fruits:
    print(fruit)

#check if item exists
if "mango" in fruits:
    print("mango is on the list")

#list length
print(len(fruits))

list1 = ["water","choclate","chicken","beef","bread"]

print(list1[0])
print(list1[4])

print(list1[0:3])

list1.append("eggs")
print(list1)

list1.insert(0, "milk")
print(list1)

list1.remove("chicken")
print(list1)

if "bread" in list1:
    print("bread is in the list")

for items in list1:
    print(items)

print(len(items))