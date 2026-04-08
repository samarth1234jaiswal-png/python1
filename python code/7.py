student={
"name":"Rahul",
"age":20,
"branch":"CE"
}

# update
student["age"]=21

# remove
student.pop("branch")

print(student)

print(student.keys())
print(student.values())
print(student.items())

print("Length:",len(student))

print("Sorted:",sorted(student))

student.clear()