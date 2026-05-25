class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        @lru_cache(None)
        def count(i,j):
            ans=0
            if j==len(t):
                return 1
            elif i==len(s):
                return 0
            ans+=count(i+1,j)
            if s[i]==t[j]:
                ans+=count(i+1,j+1)
            return ans
        return count(0,0)