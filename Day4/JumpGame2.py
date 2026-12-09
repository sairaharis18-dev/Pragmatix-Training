def canJump( nums):
    if len(nums)<0:
        return 0
    maxReach=0
    curr=0
    jumps=0
    for i in range (len(nums)-1):
        if i>maxReach:
            return False
        maxReach=max(maxReach,i+nums[i])
        if i==curr:
            jumps+=1
            curr=maxReach
        return jumps
     
    return True

nums=[2,3,1,1,0,4]
print(canJump(nums))