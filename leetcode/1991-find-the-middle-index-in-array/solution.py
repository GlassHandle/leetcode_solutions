class Solution:
    def findMiddleIndex(self, nums: List[int]) -> int:
        ans=0
        l=sum(nums)
        for i in range(0,len(nums)):
            if 2*ans==l-nums[i]:
                return i
            ans+=nums[i]
        return -1