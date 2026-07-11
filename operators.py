#  ARITHMETIC OPERATIONS - used with numeric values 


x = 1
y = 2
res = x + y
print(res)

res = x - y
print(res)

res = x * y
print(res)

res = x ** y
print(res)

res = x / y
print(res)

res = x // y
print(res)


#assignment operators - used to assign values to variables
#= means put this value into this variable
#+= *= /=

x = 5
x+=5
x -= 5
x *= 5
x /= 5
print(x)

#comparison operators used to compare values 
#== equal to  != not equal to <= less than 


x = 3

y = 10

z = 10

print(x == y and y==z)

print(x==y or y==z)

print(not(x==y and y==z))

#membership operator 

x = [1,2,3,4,5]
print (4 in x)
