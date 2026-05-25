class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if s=="":
            return True
        b=0
        for i in range(0,len(t)):
            if s[b]==t[i]:
                b+=1
            if b==len(s):
                return True
        return False