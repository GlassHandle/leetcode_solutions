class Solution:
    def findNonMinOrMax(self, nums: List[int]) -> int:
        b=max(nums)
        c=min(nums)
        for i in nums:
            if i!=b and i!=c:
                return i
        return -1