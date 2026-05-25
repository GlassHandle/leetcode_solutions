class Solution:
    def reverseDegree(self, s: str) -> int:
        d = 0
        for i, ch in enumerate(s):
            r = 26 - (ord(ch) - ord('a'))
            d += r * (i + 1)
        return d