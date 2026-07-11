#dictionary store data in key: value pairs 
#written using curly brackets {}

student = {
    "name": "cole",
    "age" : 23,
    "major": "coding"
}
print(student)

print(student["name"])
print(student.get("age"))

#adding new items 

student["graduation_year"] = 2026
print(student)

#changing values 
student["age"] = 22
print(student)

#removing items 
student.pop("major")
print(student)

#checking if a key exists 

if"name" in student:
    print("name is there")

#nested dictionaries
students = {
    "student1": {"name": "leo", "age":24},
    "student2": {"name": "Alex", "age":21}
}

print(students["student2"]["name"])

#looping through dictionary 
#.key()
#.value()
#.items()

for key in student.keys():
    print(key)