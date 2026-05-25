class Solution:
    def applyOperations(self, nums: List[int]) -> List[int]:
        for i in range(0,len(nums)-1):
            if nums[i]==nums[i+1]:
                nums[i]*=2
                nums[i+1]=0
        a=nums.count(0)
        ans=[]
        for i in range(0,len(nums)):
            if nums[i]!=0:
                ans.append(nums[i])
        for i in range(a):
            ans.append(0)
        return ans