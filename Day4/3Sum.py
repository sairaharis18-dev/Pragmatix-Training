def threesum(nums):
    n=len(nums)
    result=set()
    for i in range(n):
        for j in range(i+1,n):
            for k in range(j+1,n):
                if nums[i]+nums[j]+nums[k]==0:
                     threesumvar=tuple(sorted([nums[i],nums[j],nums[k]]))
                result.add(threesumvar)
    return [list(t)for t in result]

# TIME COMPLEXITY: 0(N^3)
#SPACE COMPLEXITY: 0(K) --> storing unique values

nums=[-1,0,1,2,-1,-4]
print(threesum(nums))