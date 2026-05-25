class Solution:
    def printVertically(self, s: str) -> List[str]:
        s=s.split(" ")
        m=max(len(i) for i in s)
        ans=[""]*m
        for i in s:
            for j in range(0,m):
                if j<len(i):
                    ans[j]+=i[j]
                else:
                    ans[j]+=" "
        for i in range(len(ans)):
            ans[i]=ans[i].rstrip()
        return ans