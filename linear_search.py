arr=list(map(int,input("Enter the elements in an array:").split()))
target=int(input("Enter the target element:"))
for i in range(len(arr)):
    if arr[i]==target:
        print(i)