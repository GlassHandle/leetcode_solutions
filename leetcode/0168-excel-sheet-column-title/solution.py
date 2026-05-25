class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        ans=""
        while columnNumber>0:
            if columnNumber%26!=0:
                ans+=chr(ord("A")+columnNumber%26-1)
            else:
                ans+="Z"
                columnNumber-=1
            columnNumber//=26
        return ans[::-1]