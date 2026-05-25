class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        l=""
        a=0
        b=0
        c=0
        while a<len(word1) and b<len(word2):
            if c%2==0:
                l=l+word1[a]
                a+=1
            else:
                l=l+word2[b]
                b+=1
            c+=1
        while a<len(word1):
            l=l+word1[a]
            a+=1
        while b<len(word2):
            l=l+word2[b]
            b+=1
        return l