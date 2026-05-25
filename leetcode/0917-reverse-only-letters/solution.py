class Solution:
    def reverseOnlyLetters(self, s: str) -> str:
        s = list(s)
        a, b = 0, len(s) - 1
        while a < b:
            if not s[a].isalpha():
                a += 1
            elif not s[b].isalpha():
                b -= 1
            else:
                s[a], s[b] = s[b], s[a]
                a += 1
                b -= 1
        return "".join(s)