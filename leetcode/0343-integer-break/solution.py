class Solution:
    def integerBreak(self, n: int) -> int:
        if n==2:
            return 1
        elif n==3:
            return 2
        ans=1
        while n>4:
            n-=3
            ans*=3
        return ans*n