class Solution:
    def isSumEqual(self, firstWord: str, secondWord: str, targetWord: str) -> bool:
        first=0
        second=0
        third=0
        for i in firstWord:
            first=first*10+(ord(i)-97)
        for i in secondWord:
            second=second*10+(ord(i)-97)
        for i in targetWord:
            third=third*10+(ord(i)-97)
        return first+second==third