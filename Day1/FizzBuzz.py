x=int(input("Enter a number"))
l1=[]
for i in range (1,x+1):
    if  i%3==0 and i%5==0:
        l1.append("FizzBuzz")
    elif i%5==0:
        l1.append("Buzz")
    elif i%3==0:
        l1.append("Fizz")
    else:
        l1.append(str(i))
print(l1)

