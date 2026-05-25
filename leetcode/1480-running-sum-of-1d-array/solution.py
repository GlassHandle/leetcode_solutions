class Solution:
    def runningSum(self, nums: List[int]) -> List[int]:
        n=0
        for i in range(len(nums)):
            n+=nums[i]
            nums[i]=n
        return nums
