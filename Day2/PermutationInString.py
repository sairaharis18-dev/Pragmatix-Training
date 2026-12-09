def PermutationInStrng(s1,s2):
    n2=len(s2)
    n1=len(s1)
    if n1>n2:
        return False
    s1count=[0]*26 # 26 zeroes are stored (26 Alphabets)
    WindowCount=[0]*26

    for i in range(n1):
        s1count[ord(s1[i])-ord(s2['a'])]+=1
        WindowCount[ord(s2[i])-ord('a')]+=1
    if s1count==WindowCount:
        return True
    for right in range(n1,n2):
        WindowCount[ord(s2[right])-ord('a')]+=1
        left=right-n1
        WindowCount[ord(s2[left])-ord('a')]+=1 