class Solution:
    def checkAlmostEquivalent(self, word1: str, word2: str) -> bool:
        ans=[0]*26
        for i in word1:
            ans[ord(i)-97]+=1
        for i in word2:
            ans[ord(i)-97]-=1
        if any(x > 3 or x < -3 for x in ans):
            return False
        return True