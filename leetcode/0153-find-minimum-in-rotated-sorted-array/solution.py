class Solution:
    def findMin(self, nums: List[int]) -> int:
        if nums[0]<nums[-1]:
            return nums[0]
        low=0
        high=len(nums)-1
        while low<=high:
            if low==high:
                return nums[high]
            mid=(high+low)//2
            if nums[mid]>=nums[low] and nums[low]>nums[high]:
                low=mid+1
            else:
                high=mid
        return nums[high]