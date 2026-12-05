prices=list(map(int,input("Enter the prices with spaces:").split()))
profits=[]
for i in range(len(prices)-1):
   diff=max(prices[i+1:])-prices[i]
   profits.append(diff)
print(max(profits))