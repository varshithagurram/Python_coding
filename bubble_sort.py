def bubble_sort(arr):
    for i in range(len(arr)-1):
        for j in range(i,len(arr)):
         if arr[i]>arr[j]:
            temp=arr[j]
            arr[j]=arr[i]
            arr[i]=temp
    return arr
arr=list(map(int,input("Enter the elements in an array:").split()))
ans=bubble_sort(arr)
print("The sorted array is:",ans)