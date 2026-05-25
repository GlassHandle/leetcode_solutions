class Solution:
    def countGoodSubstrings(self, s: str) -> int:
        if len(s)<3:
            return 0
        count=0
        for i in range(0,len(s)-2):
            x=s[i:i+3]
            if len(x)==len(list(set(x))):
                count+=1
        return count