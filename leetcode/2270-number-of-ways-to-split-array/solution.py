class Solution:
    def waysToSplitArray(self, nums: List[int]) -> int:
        l=0
        x=sum(nums)
        y=0
        for i in range(0,len(nums)-1):
            y+=nums[i]
            x-=nums[i]
            if y>=x:
                l+=1
        return l