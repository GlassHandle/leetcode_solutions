class Solution:
    def arrangeCoins(self, n: int) -> int:
        return int((2*n+.5)**(1/2)-0.5)