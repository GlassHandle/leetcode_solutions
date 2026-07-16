class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        @lru_cache(None)
        def helper(i,curr):
            if curr<0:
                return 0
            if curr==0:
                return 1
            if i==len(coins):
                return 0
            return helper(i+1,curr)+helper(i,curr-coins[i])
        return helper(0,amount)