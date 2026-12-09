def decodeWays(str):
    if not str or str=='0':
        return 0
    n=len(str)
    dp=[0]*(n+1) #Calculate for null also so +1
    for i in range(2,n+1):
        #Single Digit
        oneD=int(str[i-1:i])
        if 1<=oneD<=9: #Check whether numbr is Single Digit
            dp[i]=dp[i]+dp[i-1] # i index is 1 as 2-1=1   
    #Two Digits
        twoDigit=int(str[i-2:i])# i-2 means 2-2=0
        if 10<=twoDigit<=26:
            dp[i]=dp[i]+dp[i-2]

    return dp[n]