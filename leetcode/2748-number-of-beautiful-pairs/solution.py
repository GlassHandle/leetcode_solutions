class Solution:
    def countBeautifulPairs(self, nums: List[int]) -> int:
        def a(x):
            while x>=10:
                x//=10
            return x
        b=[0]*10
        c=0
        for x in nums:
            f=a(x)
            l =x%10
            for d in range(10):
                if b[d]>0 and gcd(d,l)==1:
                    c+=b[d]
            b[f]+=1
        return c