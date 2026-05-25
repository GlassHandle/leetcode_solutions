class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        ans=set()
        for i in emails:
            a,b=i.split("@")
            temp=""
            for j in a:
                if j==".":
                    pass
                elif j=="+":
                    break
                else:
                    temp+=j
            ans.add((temp,b))
        return len(ans)