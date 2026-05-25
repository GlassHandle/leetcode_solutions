class Solution:
    def makeFancyString(self, s: str) -> str:
        l=[]
        count=0
        for i in s:
            if l and i==l[-1]:
                count+=1
                if count>=3:
                    continue
                else:
                    l.append(i)
            else:
                l.append(i)
                count=1
        return "".join(l)