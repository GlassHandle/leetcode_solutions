class Solution:
    def countPalindromicSubsequence(self, s: str) -> int:
       g=0
       print(set(s))
       for i in list(set(s)):
        r,l=s.rfind(i),s.find(i)
        print(r,l)
        if r-l>1:
            g+=len(set(s[l+1:r]))
       return g