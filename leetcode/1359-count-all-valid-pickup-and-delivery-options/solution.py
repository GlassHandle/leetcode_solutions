class Solution:
    def countOrders(self, n: int) -> int:
        def helper(n):
            if n==1:
                return 1
            else:
                return helper(n-1)*(n)*(2*n-1)
        return helper(n)%(10**9+7)