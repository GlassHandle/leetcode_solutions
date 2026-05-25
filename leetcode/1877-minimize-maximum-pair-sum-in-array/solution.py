class Solution:
    def minPairSum(self, nums: List[int]) -> int:
        nums.sort()
        l=len(nums)
        ans=0
        for i in range(0,l//2):
            ans=max(ans,nums[i]+nums[l-1-i])
        return ans