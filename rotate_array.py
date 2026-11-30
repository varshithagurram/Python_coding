arr=list(map(int,input("Enter the elements in an array:").split()))
k=int(input("Enter the number of steps to rotate:"))
for i in range(k):
    arr.insert(0,arr.pop())
print("The array after rotating",k,"steps is:",arr)