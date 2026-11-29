arr1=list(map(int,input("Enter the values in the first sorted array with spaces:").split()))
arr2=list(map(int,input("Enter the values in the second sorted array with spaces:").split()))
arr1.extend(arr2)
print(sorted(arr1))