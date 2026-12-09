n=int(input("Enter the number:"))
count=0
temp=n
while n>0:
   lastdigit=n%10
   n=n//10
   if temp%lastdigit==0:
      count+=1
print(count)
    