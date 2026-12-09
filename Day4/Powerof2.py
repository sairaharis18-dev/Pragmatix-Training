def isPowerOfTwo( n):
    if n==0:
        return False
    elif n==1:
        return True
    if n%2!=0:
        return False
    i=0
    while 2**i<=n:
       if 2**i==n:
         return True
       i+=1
    return True
print(isPowerOfTwo(5))    
    
        