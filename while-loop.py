"""
a while loop repeats a block of code as long as the a condition is true 
be careful if you get false you will be in an endless loop 

while condition:
#code block runs as long as condition is true
"""

count = 1

while count <= 5:
    print("count is:", count)
    count += 1

print("------------------------")


number = 0

while True:
    print(number)
    number += 1
    if number == 3:
        break 

    #using continoue to skip ii

    count = 0 
    while count <5:
        count += 1
        if count == 3:
            continue 
        print(count)

    count = 1
    while count < 3:
        print(count)
        count += 1
    else:
        print("loop finished")

    password = ""

    while password != "secret123":
        password = input("enter password:")
        if password != "secret123":
            print("wrong password")

        print("access gvranted")