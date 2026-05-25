class Solution:
    def maxPower(self, s: str) -> int:
        ans=0
        m=0
        for i in range(0,len(s)-1):
            if s[i]==s[i+1]:
                m+=1
                ans=max(ans,m)
            else:
                m=0
        return ans+1