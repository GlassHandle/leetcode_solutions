class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        @lru_cache(None)
        def helper(i,j):
            if i>j:
                return 0
            amx=0
            for k in range(i,j+1):
                amx=max(nums[i-1]*nums[k]*nums[j+1]+helper(i,k-1)+helper(k+1,j),amx)
            return amx
        nums=[1]+nums+[1]
        return helper(1,len(nums)-2)