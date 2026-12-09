def minCost(costs):
    n=len(costs)
    dp=[0]*(n+1)
    dp[0]=0
    dp[1]=0
    for i in range(2,n+1):
        one=dp[i-1]+costs[i-1]
        two=dp[i-2]+costs[i-2]
        dp[i]=min(one,two)
    return dp[n]
