class Solution:
    def findMaxK(self, nums: List[int]) -> int:
        max=-1
        for i in range(0,len(nums)):
            if nums[i]>max :
                if nums.count(-nums[i])>0:
                    max=nums[i]
        return max