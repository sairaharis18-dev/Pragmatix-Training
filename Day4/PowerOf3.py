def Powerof3(n):
    if n==1:
        return True
    if n%3!=0:
        return False
    i=0
    while 3**i<=n:
       if 3**i==n:
         return True
       i+=1
    return True
print(Powerof3(5)) 