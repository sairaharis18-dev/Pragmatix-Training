def paranthesis(strs):
    stack=[]
    for i in strs:
      if i=='('or i=='{' or i=='[' in strs:
        stack.append(i)
      elif i==')'or i=='}' or i==']':
         elem=stack.pop()
         if i==')' and elem!= '(':
            return False
         elif i=='}' and elem!= '{':
            return False
         elif i==']' and elem!= '[':
            return False 
         
    if len(stack)==0:
        return True

s1="{[]}"
print(paranthesis(s1))