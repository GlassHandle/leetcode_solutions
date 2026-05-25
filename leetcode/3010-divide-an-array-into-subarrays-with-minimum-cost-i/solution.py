class Solution:
    def minimumCost(self, nums: List[int]) -> int:
        return sum(sorted(nums[1:])[0:2])+nums[0]