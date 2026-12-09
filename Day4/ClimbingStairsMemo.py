def climb(n):
    dp=[-1]*(n+1)

    def memo(i):
        if i==0 or i==1:
            return 1
        
        if dp[i]!=-1:
            return dp[i]

#def climb(n,dp):
#   if n==1 or n==0:
#       return 1
#   if dp[n]!=-1:
#       return dp[n]
#   dp[n]=climb(n-1,dp)+climb(n-2,dp)

