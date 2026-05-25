class Solution:
    def clearDigits(self, s: str) -> str:
        ans=[]
        for i in s:
            if ans and i in "1234567890":
                ans.pop()
            else:
                ans.append(i)
        return "".join(ans)