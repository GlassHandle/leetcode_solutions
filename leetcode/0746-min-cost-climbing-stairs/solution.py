from functools import cache
class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        @cache
        def dp(i):
            if i < 0:
                return 0
            if i == 0 or i == 1:
                return cost[i]
            return cost[i] + min(dp(i-1), dp(i-2))
        return min(dp(len(cost)-1), dp(len(cost)-2))