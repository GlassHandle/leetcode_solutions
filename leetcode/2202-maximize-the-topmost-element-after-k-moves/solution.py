class Solution:
    def maximumTop(self, nums: List[int], k: int) -> int:
        if k%2==1 and len(nums)==1:
            return -1
        if k>len(nums):
            return max(nums)
        else:
            ans=0
            for i in range(0,k-1):
                ans=max(ans,nums[i])
            return max(ans,nums[k%len(nums)])