"""
an if-else statement in python is a conditional control
structure that lets you decide which block of code to run depending
on wether a condition is true or false
"""

"""
if condition:
    #code to run if condition is true
else if:
    #code to run if condition is false

    else:
    #code to run if all conditions are false-code block 
    # runs if none of the other conditions are true

    if- checks a condition 
    elif(else if)- checks another condition
    else - runs if all other conditions are false 
"""

x = 10

if x>0:
    print("x is a positive")
elif x == 0:
    print("x is 0")
else:
    print("x is a negative")

#short hand if statements:
#you can write it all in one line 
if x>5 : print("x is greater than five")

#short hand if else statements 
print("Even") if x % 2 == 0 else print("odd")

#nested if statements 

if x>0:
    if x<20:
        print("x is a positive number less than 20")

#combining conditions 

age = 19

if age>=18 and age <= 21:
    print("you are under 21 years old and older than 18")

user_age = input("whats your age?:")
age = int(user_age)
if age <= 0:
    print("invalid age entered")
valid_id = input("do you have a valid id? (yes/no):")
has_id = valid_id.lower() == "yes"
if age >= 21 and has_id:
    print("you are allowed to enter")
elif age >= 21 and not has_id:
    print("you are not allowed to enter without valid ID")
elif age < 21 and age > 18 and has_id:
    print("you have limited access to the club")
else:
    print("access denied")


can_enter = age >= 21 and has_id
if can_enter:
    print("you may enter the club")
else:
    print("see front desk")


