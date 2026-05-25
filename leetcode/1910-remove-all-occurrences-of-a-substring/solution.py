class Solution:
    def removeOccurrences(self, s: str, part: str) -> str:
        x=[]
        for i in s:
            x.append(i)
            if len(x) >= len(part) and "".join(x[-len(part):]) == part:
                del x[-len(part):]
        return "".join(x)