class Solution:
    def percentageLetter(self, s: str, letter: str) -> int:
        l=len(s)
        b=s.count(letter)
        return (b*100)//l