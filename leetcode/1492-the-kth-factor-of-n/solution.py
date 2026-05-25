class Solution:
    def kthFactor(self, n: int, k: int) -> int:
        ans=[]
        for i in range(1,int(n**0.5)+1):
            if n%i==0:
                ans.append(i)
        for i in range(int(n**0.5),0,-1):
            if int(n**0.5)**2==n and i==int(n**0.5):
                continue
            if n%i==0:
                ans.append(n//i)
        return ans[k-1] if k<=len(ans) else -1