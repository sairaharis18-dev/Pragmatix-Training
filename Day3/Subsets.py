def subsets(nums):
    l=[]
    pass
def ops(self,index,nums,curr,result):
    # Add current set
    result.append(curr.copy())
    for i in range (index,len(nums)):
       #choose
       curr.append(nums[i])
       #Explore
       self.ops(i+1,nums,curr,result)
       #unchoose
       curr.pop()
    


nums=[1,2,3]