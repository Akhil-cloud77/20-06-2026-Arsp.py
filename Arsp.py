#Arithmetic 
length = 10
width = 5

area = length * width
perimeter = 2 * (length + width)

print("Area =", area)
print("Perimeter =", perimeter)

#Comparisom
a = 10
b = 20

if a > b:
    print("a is larger")
elif a < b:
    print("b is larger")
else:
    print("Both are equal")

#Logical
num = 15

if num > 10 and num < 20:
    print("Number is between 10 and 20")

name = "Akhil"

if name == "Akhil" or name == "Rahul":
    print("Name matched")

if not num == 0:
    print("Number is not zero")

#Assignment 
x = 10
print(x)

x += 5
print(x)

x -= 2
print(x)

x *= 2
print(x)

x /= 2
print(x)

x %= 3
print(x)

x **= 2
print(x)

#Identity And Membership
a = [1, 2, 3]
b = a

print(a is b)
print(a is not b)

print(2 in a)
print(5 not in a)

name = "Akhil"

print("A" in name)
print("z" not in name)
