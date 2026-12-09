
class solution:
     def minEatingSpeed(self,banana,h):
          low=1
          high=max(banana)
          while(low<high):
               mid=low+(high-low)//2 

               hours=0
               for bunch in banana:
                   hours+=(bunch+mid-1)//mid

                   if hours<=h:
                        high=mid
                   else:
                        low=mid+1
          return low

                   