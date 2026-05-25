class Solution:
    def compressedString(self, word: str) -> str:
        length=1
        ans=''
        for i in range(1,len(word)):
            if word[i]==word[i-1]:
                length+=1
                if length==10:
                    ans+='9'+word[i]
                    length=1
            else:
                ans+=str(length)+word[i-1]
                length=1
        ans+=str(length)+word[-1]
        return ans