class Solution:
    def countPrefixes(self, words: List[str], s: str) -> int:
        l=0
        for i in words:
            if s[0:len(i)]==i:
                l+=1
        return l