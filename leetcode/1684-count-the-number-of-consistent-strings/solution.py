class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        x=0
        a=set(allowed)
        for i in words:
            if a.union(set(i))==a:
                x+=1
        return x