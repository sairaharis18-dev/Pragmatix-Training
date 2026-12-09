def mySqrt(days,k):
    left=0
    maxLength=0
    for right in range(len(days)):
       if days[right]-days[left]>k:
        left+=1
    maxLength=max(maxLength,right-left+1)












