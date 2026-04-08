try:
    a=int(input("Enter number: "))
    print(10/a)
except:
    print("Error occurred")

age=int(input("Enter age: "))

if age<18:
    raise Exception("Not eligible")