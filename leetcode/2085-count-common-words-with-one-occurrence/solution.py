from collections import Counter
class Solution:
    def countWords(self, words1: List[str], words2: List[str]) -> int:
        x=Counter(words1)
        y=Counter(words2)
        ans=0
        for i in x.keys():
            if x[i]==1 and y[i]==1:
                ans+=1
        return ans