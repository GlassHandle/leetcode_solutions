class Solution:
    def getMinDistance(self, nums: List[int], target: int, start: int) -> int:
        l=start
        r=start
        while l>=0 or r<len(nums):
            if l>=0 and nums[l]==target:
                return start-l
            elif r<len(nums) and nums[r]==target:
                return r-start
            l-=1
            r+=1