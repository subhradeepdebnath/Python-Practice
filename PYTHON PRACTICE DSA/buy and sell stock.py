# buy and sell stock see, the profit, find the maximum profit.

prices=[7,2,1,5,6,4,8]
n=len(prices)
max_total=0
for i in range(0,n):
    for j in range(i+1,n):
        if prices[j]>prices[i]:
            total=prices[j]-prices[i]
            max_total=max(max_total,total)
print(max_total)