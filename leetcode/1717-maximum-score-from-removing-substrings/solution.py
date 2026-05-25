class Solution:
    def maximumGain(self, s: str, x: int, y: int) -> int:
        def remover(first,second,value):
            stack=[]
            ans=0
            for i in s:
                if stack and i==second and stack[-1]==first:
                    stack.pop()
                    ans+=value
                else:
                    stack.append(i)
            return "".join(stack),ans
        if y>x:
            s,temp1=remover("b","a",y)
            s,temp2=remover("a","b",x)
        else:
            s,temp1=remover("a","b",x)
            s,temp2=remover("b","a",y)
        return temp1+temp2