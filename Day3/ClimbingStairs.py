def climbStairs(n):
    if n==1 or n==0:
        return 1
    
    else:
        return climbStairs(n-1)+climbStairs(n-2)
print(climbStairs(4))

