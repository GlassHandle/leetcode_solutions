class Solution:
    def triangularSum(self, nums: List[int]) -> int:
        for _ in range(len(nums)-1):
            for i in range(len(nums) - 1):
                nums[i] = (nums[i] + nums[i + 1]) % 10
            nums.pop()
        return nums[0]