class Solution:
    def calculate(self, s: str) -> int:
        def evaluating(st,i):
            stack=[]
            while i<len(st):
                if st[i]=="(":
                    x,i=evaluating(st,i+1)
                    stack.append(x)
                elif st[i]==")":
                    while len(stack)>1:
                        a=stack.pop()
                        b=stack.pop()
                        c=stack.pop()
                        if b=="+":
                            stack.append(a+c)
                        else:
                            stack.append(c-a) 
                    return stack[-1],i
                elif st[i]==" ":
                    i+=1
                    continue
                elif st[i] in '1234567890':
                    print(stack)
                    if stack and stack[-1] not in ['+','-']:
                        stack[-1]=stack[-1]*10+int(st[i])
                    else:
                        stack.append(int(st[i]))
                else:
                    if len(stack)>=3:
                        a=stack.pop()
                        b=stack.pop()
                        c=stack.pop()
                        if b=="+":
                            stack.append(a+c)
                        else:
                            stack.append(c-a)    
                    if st[i] == '-':
                        if not stack:
                            stack.append(0)
                        stack.append('-')
                    else:
                        stack.append("+")
                i+=1
            while len(stack)>1:
                a=stack.pop()
                b=stack.pop()
                c=stack.pop()
                if b=="+":
                    stack.append(a+c)
                else:
                    stack.append(c-a)  
            return stack[-1]
        return evaluating(s,0)