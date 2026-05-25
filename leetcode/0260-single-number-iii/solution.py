class Solution:
    def singleNumber(self, nums: List[int]) -> List[int]:
        if len(nums)==2:
            return nums
        c=list(set(nums))
        for i in range(0,len(c)):
            nums.remove(c[i])
        for i in range(0,len(nums)):
            c.remove(nums[i])
        return c