arr=list(map(int,input("Enter elements of an array with space in between:").split()))
sums=[]
for k in range(len(arr)):
  for i in range (k,len(arr)-1):
    sum1=sum(arr[k:i])
    sums.append(sum1)
for k in range (1,len(arr)):
    for i in range (k,len(arr)-1):
        sum2=sum(arr[k:i])
        sums.append(sum2)
print(max(sums))