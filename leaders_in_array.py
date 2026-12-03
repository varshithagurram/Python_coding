arr=list(map(int,input("Enter the elements of the array:").split()))
for i in range(len(arr)):
    if arr[i]==max(arr[i:]):
     print(arr[i])