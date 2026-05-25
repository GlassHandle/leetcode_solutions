class Solution:
    def orderlyQueue(self, s: str, k: int) -> str:
        if k>1:
            return "".join(sorted(s))
        ans=s
        for i in range(0,len(s)):
            ans=min(ans,s[i:]+s[0:i])
        return ans