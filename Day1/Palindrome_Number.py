"""n=int(input("enter the number"))
n1=str(n)
rev=n1[::-1]
if(rev==n1):
    print("Palindrome")
else:
    print("Not palindrome")

"""
x=int(input("Enter a number:"))
if x<0:
    print("False")
temp=x
reverse=0
while x>0:
    lastdigit=x%10
    reverse=reverse*10+lastdigit
    x=x//10

if(temp==reverse):
            print("True")
