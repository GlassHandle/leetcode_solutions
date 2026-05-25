class Solution:
    def checkOnesSegment(self, s: str) -> bool:
        i=0
        while i<len(s) and s[i]=="1":
            i+=1
        return not "1" in s[i:]