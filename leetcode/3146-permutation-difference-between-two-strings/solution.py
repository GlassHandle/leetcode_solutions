from collections import Counter
class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        s=Counter(s)
        for i in range(len(t)):
            s[t[i]]=i
        s=list(s.values())
        ans=0
        for i in range(len(s)):
            ans+=abs(i-s[i])
        return ans