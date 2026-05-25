class Solution:
    def findValidPair(self, s: str) -> str:
        m=Counter(s)
        for i in range(len(s)-1):
            if s[i]!=s[i+1] and m[s[i]]==int(s[i]) and m[s[i+1]]==int(s[i+1]):
                return s[i:i+2]
        return ""