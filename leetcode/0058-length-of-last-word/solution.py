class Solution:
    def lengthOfLastWord(self,s: str) -> int:
        s=s.strip()
        l=0
        for i in range(0,len(s)):
            if s[len(s)-1-i]==" ":
                break
            else:
                l+=1
        return l