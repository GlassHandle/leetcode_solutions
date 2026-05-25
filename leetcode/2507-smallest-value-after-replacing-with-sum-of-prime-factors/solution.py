class Solution:
    def smallestValue(self, n: int) -> int:
        def factor(n):
            ans=0
            i=2
            while n>1:
                if n%i==0:
                    ans+=i
                    n//=i
                else:
                    i+=1
            return ans
        while 1:
            f=factor(n)
            if f==n:
                return f
            else:
                n=f
        