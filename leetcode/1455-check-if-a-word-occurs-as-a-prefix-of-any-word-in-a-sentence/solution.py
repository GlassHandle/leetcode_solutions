class Solution:
    def isPrefixOfWord(self, sentence: str, searchWord: str) -> int:
        l=sentence.split(" ")
        for i in range(0,len(l)):
            if searchWord==l[i][0:len(searchWord)]:
                return i+1
        return -1