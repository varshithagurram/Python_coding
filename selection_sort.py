arr=list(map(int,input("Enter the elements in an array:").split()))
i=0
while i<len(arr):
    min_index=arr.index(min(arr[i:]))
    temp=arr[i]
    arr[i]=arr[min_index]
    arr[min_index]=temp
    i+=1
print("The sorted array is:",arr)