class Solution:
    def partitionString(self, s: str) -> List[str]:
        a=[]
        b=set()
        temp=""
        for i in s:
            temp+=i
            if temp in b:
                pass
            else:
                a.append(temp)
                b.add(temp)
                temp=""
        return a