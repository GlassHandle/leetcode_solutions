from collections import Counter
class Solution:
    def equalFrequency(self, word: str) -> bool:
        for i in range(0,len(word)):
            x=word[0:i]+word[i+1:]
            if len(set(Counter(x).values()))==1:
                return True
        return False