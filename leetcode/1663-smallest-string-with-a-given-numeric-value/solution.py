class Solution:
    def getSmallestString(self, n: int, k: int) -> str:
        ans=""
        while n>0 and k>0:
            if k-1<(n-1)*26:
                ans+='a'
                k-=1
            elif k==n*26:
                ans+='z'
                k-=26
            else:
                ans+=chr(k%26+96)
                k-=k%26
            n-=1
        return ans