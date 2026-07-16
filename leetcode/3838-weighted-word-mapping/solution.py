class Solution:
    def mapWordWeights(self, words: List[str], weights: List[int]) -> str:
        ans=[]
        for i in words:
            temp=0
            for j in i:
                temp+=weights[ord(j)-97]
            print(i,temp)
            ans.append(chr(97+25-temp%26))
            print(ans)
        return "".join(ans)