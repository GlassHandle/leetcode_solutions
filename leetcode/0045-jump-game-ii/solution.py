class Solution:
    def jump(self, nums: List[int]) -> int:
        target=len(nums)-1
        @lru_cache(None)
        def helper(i):
            if i>=target:
                return 0
            m=nums[i]
            if m==0:
                return float('inf')
            ans=float('inf')
            for j in range(i+1,min(i+m+1,len(nums))):
                ans=min(ans,1+helper(j))
            return ans
        if len(nums)<=1:
            return 0
        return helper(0)