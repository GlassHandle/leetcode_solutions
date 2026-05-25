class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        if max(nums)<0:
            return max(nums)
        ans=0
        s=0
        for i in nums:
            s+=i
            if s<0:
                s=0
            ans=max(s,ans)
        return ans