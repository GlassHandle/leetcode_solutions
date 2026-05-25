class Solution:
    def maxSum(self, nums: List[int]) -> int:
        nums=list(set(nums))
        ans=0
        t=False
        for i in nums:
            if i>=0:
                ans+=i
                t=True
        return ans if t else max(nums)