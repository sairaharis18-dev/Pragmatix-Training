freq={}
l1=[1,2,3,1]
for i in range(0,(len(l1))):
   if l1[i] in freq:
      print("Duplicate existense")
   else:
      freq[l1[i]]=1