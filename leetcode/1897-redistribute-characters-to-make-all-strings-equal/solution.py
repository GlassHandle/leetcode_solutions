class Solution:
    def makeEqual(self, words: List[str]) -> bool:
        b=len(words)
        a=list(set(Counter(list("".join(words))).values()))
        for i in a:
            if i%b!=0:
                return False
        return True