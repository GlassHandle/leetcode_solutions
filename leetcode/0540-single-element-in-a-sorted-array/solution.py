class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        if len(nums)==1:
            return nums[0]
        start=0
        end=len(nums)-1
        if nums[end]!=nums[end-1]:
            return nums[end]
        if nums[start]!=nums[start+1]:
            return nums[start]
        while start<end-1:
            mid= start + (end-start)//2
            if nums[mid]==nums[mid+1] and mid%2==1:
                end=mid
            elif nums[mid]==nums[mid-1] and mid%2==0:
                end=mid
            else:
                start=mid
            if nums[mid-1] != nums[mid] and nums[mid] != nums[mid+1]:
                return nums[mid]
        return nums[start]