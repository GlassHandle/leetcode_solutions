class Solution:
    def resultingString(self, s: str) -> str:
        stack=[]
        for i in s:
            if i!='z' and i!='a':
                if len(stack)>0 and (stack[-1]==chr(ord(i)+1) or stack[-1]==chr(ord(i)-1)):
                        stack.pop()
                else:
                    stack.append(i)
            else:
                if i=='z':
                    if len(stack)>0 and (stack[-1]=='a' or stack[-1]=='y'):
                        stack.pop()
                    else:
                        stack.append(i)
                if i=='a':
                    if len(stack)>0 and (stack[-1]=='z' or stack[-1]=='b'):
                        stack.pop()
                    else:
                        stack.append(i)
        return "".join(stack)