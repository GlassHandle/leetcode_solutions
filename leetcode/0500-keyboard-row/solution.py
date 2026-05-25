class Solution:
    def findWords(self, words: List[str]) -> List[str]:
        row1=set("qwertyuiop")
        row2=set("asdfghjkl")
        row3=set("zxcvbnm")
        res=[]
        for i in words:
            ans=set(i.lower())
            if ans&row1==ans or ans&row3==ans or ans&row2==ans:
                res.append(i)
        return res