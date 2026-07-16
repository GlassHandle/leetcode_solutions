class Solution:
    def minInsertions(self, s: str) -> int:
        @lru_cache(None)
        def helper(i,j):
            if i==j or i>j:
                return 0
            if s[i]==s[j]:
                return helper(i+1,j-1)
            return min(helper(i+1,j),helper(i,j-1))+1
        return helper(0,len(s)-1)