class Solution:
    def tribonacci(self, n: int) -> int:
        s=[0,1,1,]
        for i in range(3,n+1):
            b=s[i-1]+s[i-2]+s[i-3]
            s.append(b)
        return s[n]