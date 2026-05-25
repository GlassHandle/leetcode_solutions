class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        a = {}
        b = {}
        for i in range(len(s)):
            if s[i] in a:
                if a[s[i]] != t[i]:
                    return False
            else:
                a[s[i]] = t[i]
            if t[i] in b:
                if b[t[i]] != s[i]:
                    return False
            else:
                b[t[i]] = s[i]
        return True