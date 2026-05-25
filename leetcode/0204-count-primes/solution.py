class Solution:
    def countPrimes(self, n: int) -> int:
        l=[0,0]+[1]*(n-2)
        ans=0
        for i in range(0,len(l)):
            if l[i]==1:
                ans+=1
                for j in range(i+i,len(l),i):
                    l[j]=0
        return ans