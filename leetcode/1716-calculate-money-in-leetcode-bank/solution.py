class Solution:
    def totalMoney(self, n: int) -> int:
         return (n*(n+1)//2 if n < 7 else 28*(n//7) + 7*((n//7)*(n//7 - 1))//2 + sum((n//7)+1+i for i in range(n%7)))