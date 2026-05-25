class Solution:
    def minimumChairs(self, s: str) -> int:
        l=0
        max=0
        for i in s:
            if i=='E':
                l+=1
            else:
                if l>max:
                    max=l
                l-=1
        if l>max:
            return l
        return max