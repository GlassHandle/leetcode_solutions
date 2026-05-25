class Solution:
    def differenceOfSums(self, n: int, m: int) -> int:
        return (n*(1+n)//2)-(n//m*(n//m+1)*m)