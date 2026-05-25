class Solution:
    def partitionString(self, s: str) -> int:
        a=set()
        ans=1
        for i in s:
            if i in a:
                ans+=1
                a.clear()
            a.add(i)
        return ans