class Solution:
    def numberOfCuts(self, n: int) -> int:
        if n%2==0:
            return n//2
        else:
            return n if n>1 else 0