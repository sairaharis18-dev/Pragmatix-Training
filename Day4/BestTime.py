def bestTime(prices):
    minprice=prices[0]
    maxprofit=0
    for i in range(1, len(prices)):
        curr=prices[i]
        #SELLING TODAY
        profit=curr-minprice
        #Max Profit
        maxprofit=max(maxprofit,profit)
        #Buying price
        minprice=min(minprice,curr)
    return maxprofit

prices=[7,1,5,3,6,4]
print(bestTime(prices))
