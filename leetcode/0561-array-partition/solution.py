class Solution:
    def arrayPairSum(self, nums: List[int]) -> int:
        nums.sort()
        b=0
        for i in range(0,len(nums),2):
            b+=nums[i]
        return b