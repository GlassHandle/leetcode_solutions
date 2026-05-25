class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l=[]
        for i in range(0,len(s2)-len(s1)+1):
            l.append(s2[i:i+len(s1)])
        for i in l:
            if sorted(s1)==sorted(i):
                return True
        return False