class Solution:
    def getLucky(self, s: str, k: int) -> int:
        l=""
        for i in s:
            l+=str(ord(i)-96)
        l=list(l)
        while k>0:
            s=sum(map(int,l))
            l=list(str(s))
            k-=1
        return s