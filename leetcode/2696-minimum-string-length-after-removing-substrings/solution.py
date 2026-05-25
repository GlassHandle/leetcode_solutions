class Solution:
    def minLength(self, s: str) -> int:
        x=s.replace("AB","")
        x=x.replace("CD","")
        a=len(x)
        b=len(s)
        while a!=b:
            s=x
            x=s.replace("AB","")
            x=x.replace("CD","")
            a=len(x)
            b=len(s)
        return a