from collections import defaultdict
class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        x=defaultdict()
        for i,j in enumerate(order):
            x[j]=i
        for i in range(1,len(words)):
            j=0
            while j<len(words[i]) and j<len(words[i-1]) and words[i-1][j]==words[i][j]:
                j+=1
            if j < len(words[i-1]) and (j == len(words[i]) or x[words[i - 1][j]] > x[words[i][j]]):
                return False
        return True