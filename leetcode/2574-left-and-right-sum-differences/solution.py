class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
        r=sum(nums)
        l=0
        a=[]
        for i in range(0,len(nums)):
            r-=nums[i]
            a.append(abs(l-r))
            l+=nums[i]
        return a