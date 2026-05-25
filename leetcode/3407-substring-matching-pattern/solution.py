class Solution:
    def hasMatch(self, s: str, p: str) -> bool:
        if p=="*":
            return True
        p=p.split("*")
        i=0
        t=False
        for i in range(0,len(s)):
            if s[i:i+len(p[0])]==p[0]:
                t=True
                break
        if p[-1]=='' and t:
            return True
        for i in range(i+len(p[0]),len(s)):
            if s[i:i+len(p[1])]==p[1]:
                return True
        return False