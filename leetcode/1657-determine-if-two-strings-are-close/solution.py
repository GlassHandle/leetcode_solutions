from collections import Counter
class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        x=Counter(word1)
        y=Counter(word2)
        return sorted(list(x.values()))==sorted(list(y.values())) and set(word2)==set(word1)