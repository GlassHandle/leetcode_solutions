class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        l=[]
        m=[]
        for i in s:
            if i!="#":
                l.append(i)
            elif l and i=="#":
                l.pop()
        for i in t:
            if i!="#":
                m.append(i)
            elif m and i=="#":
                m.pop()
        if l==m:
            return True
        return False