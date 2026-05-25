class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        find=word.find(ch)
        if find==-1:
            return word
        return word[find::-1]+word[find+1:]