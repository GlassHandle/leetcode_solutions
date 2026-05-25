from collections import Counter
class Solution:
    def rearrangeCharacters(self, s: str, target: str) -> int:
        s=Counter(s)
        t=Counter(target)
        ans=s[target[0]]
        for i in target:
            ans=min(s[i]//t[i],ans)
        return ans