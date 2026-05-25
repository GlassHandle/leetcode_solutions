from collections import Counter
class Solution:
    def numberOfSpecialChars(self, word: str) -> int:
        ans=0
        word=Counter(word)
        for i in word.keys():
            if word[i]>0 and word[chr(ord(i)-32)]>0 or word[chr(ord(i)+32)]>0:
                ans+=1
        return ans//2