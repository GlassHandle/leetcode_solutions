class Solution:
    def maxScore(self, nums: List[int]) -> int:
        nums=sorted(nums,reverse=True)
        pre_sum=0
        i=0
        while i<len(nums) and pre_sum+nums[i]>0:
            pre_sum+=nums[i]
            i+=1
        return i