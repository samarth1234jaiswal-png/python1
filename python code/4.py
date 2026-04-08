list1=[10,20,30,40]

list1.append(50)
list1.extend([60,70])
list1.insert(1,15)

print("List:",list1)

print("Index:",list1.index(30))
print("Count:",list1.count(20))

list1.sort()
print("Sorted:",list1)

list1.reverse()
print("Reverse:",list1)

print("Min:",min(list1))
print("Max:",max(list1))

# indexing
print("Positive:",list1[1])
print("Negative:",list1[-1])

# slicing
print(list1[1:4])

# update
list1[2]=100
print(list1)

# delete
list1.pop()
print(list1)

del list1[1:3]
print(list1)