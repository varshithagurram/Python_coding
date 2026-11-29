arr=list(map(int,input("Enter the values in an array with spaces:").split()))
n=len(arr)
for i in range(n):
    if arr[i]==0:
        arr.append(arr.pop(i))
print(arr)