def binary_search(arr,target):
    low=0
    high=len(arr)-1
    while low<=high:
      mid=(low+high)//2
      if arr[mid]==target:
        return mid
      elif arr[mid]<target:
            low=mid+1
      elif arr[mid]>target:
           high=mid-1
    else:
          return -1
arr=list(map(int,input("Enter the sorted elements in an array:").split()))
target=int(input("Enter the target element:"))
result=binary_search(arr,target)
if result==-1:
    print("Element not found")
else:
    print("Element found at index:",result)