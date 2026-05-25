class Solution:
    def detectCapitalUse(self, word: str) -> bool:
        a=word[0]+word[1:].lower()
        b=word.upper()
        if word==b:
            return True
        elif word==a:
            return True
        else:
            return False