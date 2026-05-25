class Solution:
    def repeatedCharacter(self, s: str) -> str:
        a=set()
        for i in s:
            if i in a:
                return i
            a.add(i)
        