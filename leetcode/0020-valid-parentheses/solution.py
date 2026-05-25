class Solution:
    def isValid(self, s: str) -> bool:
        l=[]
        if len(s) % 2 == 1:
            return False
        for i in s:
            if i in "{[(":
                l.append(i)
            elif not l or (i == "}" and l[-1] != "{") or (i == ")" and l[-1] != "(") or (i == "]" and l[-1] != "["):
                return False
            else:
                l.pop()
        return True if not l else False