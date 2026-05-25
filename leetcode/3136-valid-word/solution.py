class Solution:
    def isValid(self, word: str) -> bool:
        if len(word)<3:
            return False
        ifvo=False
        ifco=False
        t=set("AEIOUaeiou")
        s=set("1234567890")
        for i in word:
            if i in "@#$":
                return False
            elif i in t:
                ifvo=True
            elif i not in s:
                ifco=True
        if ifvo and ifco:
            return True
        return False