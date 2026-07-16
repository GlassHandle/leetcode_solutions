class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        @lru_cache(None)
        def helper(i,curr):
            if i==len(nums):
                if curr==tobedone:
                    return True
                return False
            elif curr==tobedone:
                return True
            else:
                return helper(i+1,curr) or helper(i+1,curr+nums[i])
        tobedone=sum(nums)
        if tobedone%2==1:
            return False
        else:
            tobedone=tobedone//2
            return helper(0,0)
