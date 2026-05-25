class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        nums=set(filter(lambda x:x>0,nums))
        nums=sorted(list(nums))
        for i in range(0,len(nums)):
            if i+1!=nums[i]:
                return i+1
        return len(nums)+1