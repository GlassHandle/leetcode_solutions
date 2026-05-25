class Solution:
    def reverseStr(self, s: str, k: int) -> str:
        l=s[k-1::-1]
        for i in range(0,len(s),2*k):
            l+=s[i+k-1:i-1:-1]+s[i+k:i+2*k]
        return l