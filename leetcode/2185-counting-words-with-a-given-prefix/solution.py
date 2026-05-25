class Solution:
    def prefixCount(self, words: List[str], pref: str) -> int:
        l=0
        for i in words:
            if pref==i[0:len(pref)]:
                l+=1
        return l