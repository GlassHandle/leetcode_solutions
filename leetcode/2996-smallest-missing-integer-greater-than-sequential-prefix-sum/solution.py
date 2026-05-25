class Solution:
    def missingInteger(self, nums: List[int]) -> int:
        p=nums[0]
        i=1
        for i in range(1,len(nums)):
            if nums[i]!=nums[i-1]+1:
                break
            p+=nums[i]
        nums=set(nums)
        while 1:
            if p not in nums:
                return p
            p+=1
        return p