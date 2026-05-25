class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        ans=max(nums)
        curr=1
        for i in nums:
            curr*=i
            ans=max(curr,ans)
            if i==0:
                curr=1
        curr = 1
        for i in reversed(nums):
            curr*=i
            ans=max(ans, curr)
            if i==0:
                curr=1
        return ans