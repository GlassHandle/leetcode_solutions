class Solution:
    def distributeCandies(self, n: int, limit: int) -> int:
        def s(x, y):
            return comb(x, y) if x >= y and y >= 0 else 0
        if 3*limit<n:
            return 0
        a=s(n+2,2)
        b=3*s(n-limit+1,2)  
        c=3*s(n-2*(limit+1)+2,2)
        d=s(n-3*(limit+1)+3,2)
        return a-b+c-d