#brute force
class solution:
    def searchRange(self, nums, target):
        first=-1
        last=-1
       # low=0
       # right=len(nums)
      ##    mid=low+(right-low)//2 
        for i in range(len(nums)):
            if(nums[i]==target):
                if first==-1:
                   first==i
                
                last=i
        return[first,last]
        
            
            