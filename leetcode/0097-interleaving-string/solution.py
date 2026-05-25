class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        @lru_cache(None)
        def compare(i,a,b):
            if i==len(s3) and a==len(s1) and b==len(s2):
                return True
            elif i==len(s3):
                return False
            x=False
            y=False
            if a<len(s1) and s1[a]==s3[i]:
                x=compare(i+1,a+1,b)
            if b<len(s2) and s2[b]==s3[i]:
                y=compare(i+1,a,b+1)
            return x or y 
        return compare(0,0,0)