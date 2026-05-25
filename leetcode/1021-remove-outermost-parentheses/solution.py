class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        count=0
        ans=""
        for i in s:
            if count==1 and i==")":
                count-=1
            elif count==0 and i=="(":
                count+=1
            else:
                ans+=i
                if i=="(":
                    count+=1
                else:
                    count-=1
        return ans