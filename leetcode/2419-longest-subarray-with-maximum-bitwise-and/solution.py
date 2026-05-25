class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        a=max(nums)
        i=0
        ans=0
        while i<len(nums):
            if nums[i]==a:
                temp=0
                while i<len(nums) and nums[i]==a:
                    temp+=1
                    i+=1
                ans=max(ans,temp)
            else:
                i+=1
        return ans