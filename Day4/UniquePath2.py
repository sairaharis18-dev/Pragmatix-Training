def uniquePathsWithWall(grid):
    n=len(grid[0])
    m=len(grid)
    if grid[0][0]==1:  #Begining itself obstacle thus 0 ways
        return 0
    dp=[[0 for _ in range(n)]for _ in range(m)]
    dp[0][0]=1

    for i in range(n):
        for j in range(m):
            if grid[i][j]==1:
                dp[i][j]=0
            else:
                if i>0:
                    dp[i][j]=dp[i][j]+dp[i-1][j]
                if j>0:
                    dp[i][j]=dp[i][j]+dp[i][j-1]
    return dp[m-1][n-1]
grid=[[0,0,0],
      [0,1,0],
      [0,0,0]]
print(uniquePathsWithWall(grid))

          
