class Solution:
    def shortestPalindrome(self, s: str) -> str:
        if s[::]==s[::-1]:
            return s
        b=s[::-1]
        g=b[:len(b)-1]
        for i in range(1,len(b)+1//2):
            if b[i::]==b[:i-1:-1]:
                g=b[:i:]
                break
        return g+s