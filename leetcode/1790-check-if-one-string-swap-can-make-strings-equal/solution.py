class Solution:
    def areAlmostEqual(self, s1: str, s2: str) -> bool:
        if len(s1)!=len(s2):
            return False
        l=[]
        for i in range(len(s1)):
            if s1[i]!=s2[i]:
                l.append([s1[i],s2[i]])
        if len(l)==0:
            return True
        if len(l)==2:
            if l[0][1]==l[1][0] and l[0][0]==l[1][1]:
                return True
        return False