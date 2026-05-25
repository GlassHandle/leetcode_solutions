class Solution:
    def removeDuplicates(self, s: str) -> str:
        l=[]
        for i in range(0,len(s)):
            if l and l[-1]==s[i]:
                l.pop()
            else:
                l.append(s[i])
        return "".join(l)