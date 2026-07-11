print("Hello world from python!")
print(2)
print(5+3)
print(True)

#shortcuts
#ctrl + s to save

'''
this is a multi line comment
'''
#varibles and concatenation
name = "leo"
age = 20
job = "developer"
print("My name is " + name + " and I am " + str(age) )

'''
mini challenge 
'''



#F-string 
print(f"My name is {name} and I am {age}")

#multi line f string
print(f"""My name is {name} and my age is {age} and i work as a {job}""")

#type functions
print(type(name))
print(type(age))
print(type(job))

#casting change data types
print( 20 + int("20"))

user_name = input("whats your name?: ")
print(f"hello {user_name} welcome to python")

#converting input to int 
new_age = int(input("whats your age?:"))
print (user_name + new_age)