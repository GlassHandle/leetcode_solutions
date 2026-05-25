class Solution:
    def kthCharacter(self, k: int) -> str:
        word="a"
        l=1
        while l<k:
            temp=""
            for i in word:
                if i=='z':
                    temp+='a'
                else:
                    temp+=chr(ord(i)+1)
            l*=2
            word+=temp
        return word[k-1]