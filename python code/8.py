string=input("Enter string: ")

mid=len(string)//2

if string[:mid]==string[mid:]:
    print("Symmetrical")
else:
    print("Not symmetrical")

if string==string[::-1]:
    print("Palindrome")
else:
    print("Not palindrome")

A=[[1,2],[3,4]]
B=[[5,6],[7,8]]

result=[[0,0],[0,0]]

for i in range(len(A)):
    for j in range(len(B[0])):
        for k in range(len(B)):
            result[i][j]+=A[i][k]*B[k][j]

for r in result:
    print(r)
A=[[1,2],[3,4]]
B=[[5,6],[7,8]]

result=[[0,0],[0,0]]

i=0
while i<2:
    j=0
    while j<2:
        k=0
        while k<2:
            result[i][j]+=A[i][k]*B[k][j]
            k+=1
        j+=1
    i+=1

print(result)