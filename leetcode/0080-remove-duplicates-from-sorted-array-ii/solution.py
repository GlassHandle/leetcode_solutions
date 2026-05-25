class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        count=1
        ans=1
        for i in range(1,len(nums)):
            if i>=len(nums):
                break
            if nums[i]==nums[i-1]:
                count+=1
                ans+=1
                if count==3:
                    ans-=1
                    while i<len(nums) and nums[i]==nums[i-1]:
                        nums.pop(i)
                    count=1
            else:
                count=1
        return len(nums)