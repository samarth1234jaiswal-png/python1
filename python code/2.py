a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Arithmetic:")
print("Addition:", a+b)
print("Subtraction:", a-b)
print("Multiplication:", a*b)
print("Division:", a/b)

print("Relational:")
print(a > b)
print(a < b)
print(a == b)

print("Logical:")
print((a>0) and (b>0))

print("Bitwise:")
print("AND:", a & b)
print("OR:", a | b)

print("Identity:")
print(a is b)

print("Membership:")
list1=[1,2,3,4]
print(a in list1)