class Solution:
    def timeRequiredToBuy(self, x: List[int], y: int) -> int:
        ans = 0
        target = x[y]
        for i, val in enumerate(x):
            if i <= y:
                ans += min(val, target)
            else:
                ans += min(val, target - 1)
        return ans