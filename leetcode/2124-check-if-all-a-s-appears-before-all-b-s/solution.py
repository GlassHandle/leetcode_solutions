class Solution:
    def checkString(self, s: str) -> bool:
        a=0
        b=len(s)-1
        if s.count('a')==0 or s.count('b')==0:
            return True
        for i in range(0,len(s)):
            if s[i]=='b':
                a=i
                break
        for i in range(len(s)-1,-1,-1):
            if s[i]=='a':
                b=i
                break
        if b<a:
            return True
        else:
            return False