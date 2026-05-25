from collections import Counter
class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        if set(s)!=set(t):
            return "".join(list(set(t)-set(s)))
        s=Counter(s)
        t=Counter(t)
        for i in s.keys():
            if t[i]!=s[i]:
                return i