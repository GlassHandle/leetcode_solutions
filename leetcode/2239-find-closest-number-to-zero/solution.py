class Solution:
    def findClosestNumber(self, nums: List[int]) -> int:
        nums.sort()
        x=0
        y=len(nums)
        if nums[0]>=0:
            return nums[0]
        if nums[-1]<0:
            return nums[-1]
        while x<y:
            mid=(x+y)//2
            if nums[mid-1]<0 and nums[mid]>=0:
                return nums[mid] if nums[mid]<=-nums[mid-1] else nums[mid-1]
            if nums[mid]<0:
                x=mid
            else:
                y=mid
        return nums[mid]