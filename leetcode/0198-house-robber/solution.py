class Solution:
    def rob(self, nums: List[int]) -> int:
        @lru_cache
        def help(i):
            if i<0:
                return 0
            elif i<len(nums):
                return nums[i]+max(help(i-2),help(i-3))
            else:
                return max(help(i-1),help(i-2))
        return help(len(nums))