class Solution(object):
    def searchInsert(self, nums, target):
        if len(nums)==1:
            if nums[0]>=target:
                return 0
            else:
                return 1
        if target>nums[len(nums)-1]:
            return len(nums)
        if target<nums[0]:
            return 0
        n=nums
        start=0
        end=len(nums)-1
        for i in range(0,len(n)):
            if end-start==1:
                if target==nums[start]:
                    return start
                return end
            mid=start+(end-start)//2
            if n[mid]<target<=n[end]:
                start=mid
            else:
                end=mid
            
            if end-start==1:
                if target==nums[start]:
                    return start
                return end