class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        @lru_cache(None)
        def helper(amount):
            if amount==0:
                return 0
            elif amount<0:
                return float('inf')
            min_step=float('inf')
            for i in coins:
                a=helper(amount-i)
                min_step=min(min_step,a+1)
            return min_step
        ans=helper(amount)
        return -1 if ans==float('inf') else ans