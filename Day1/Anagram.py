s1='TEA'
s2='EAT'
if len(s1)!=len(s2):
   print("Not an Anagram")
d1={}
for i in s1:
   if(i in d1):
      d1[i]+=1
   else:
      d1[i]=1
d2={}
for i in s2:
    if(i in d2):
       d2[i]+=1
    else:
       d2[i]=1
if d1==d2:
    print("Anagram")
else:
    print("NOT an anagram")