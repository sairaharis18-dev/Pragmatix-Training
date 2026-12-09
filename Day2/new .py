class solution:
    def searchRange(self, nums, target):
        first=-1
        last=-1
        def findFirstIndex():
            low=0
            right=len(nums)-1
            ans=-1
            while low<right:
                mid=low+(right-low)//2
                if nums[mid]==target:
                    ans=mid
        def findLastIndex():
            ans=-1

