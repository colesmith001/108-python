#create first variable
dog_age = input("whats your dogs age:")
#make it an integer
age = int(dog_age)
print(age)
#converting age to new age with math 
new_age = age * 7
print(new_age)
#making the f string for the last message 
print(f"your dog is {age} in human years so that makes him {new_age} in dog years")