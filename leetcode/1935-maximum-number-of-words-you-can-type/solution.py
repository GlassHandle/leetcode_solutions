class Solution:
    def canBeTypedWords(self, text: str, brokenLetters: str) -> int:
        ans=0
        brokenLetters=set(brokenLetters)
        text=text.split(" ")
        for i in text:
            if all(x not in brokenLetters for x in i):
                ans+=1
        return ans