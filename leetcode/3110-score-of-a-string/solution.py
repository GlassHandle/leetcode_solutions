class Solution:
    def scoreOfString(self, s: str) -> int:
        l=0
        for i in range(0,len(s)-1):
            l+=abs(ord(s[i+1])-ord(s[i]))
        return l