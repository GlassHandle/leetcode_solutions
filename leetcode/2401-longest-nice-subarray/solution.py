class Solution:
    def longestNiceSubarray(self, nums: List[int]) -> int:
        ans=1
        i=0
        while i<len(nums):
            l=1
            while (i+l)<len(nums) and nums[i] & nums[i+l]==0:
                nums[i]+=nums[i+l]
                l+=1
            i+=1
            ans=max(ans,l)
        return ans