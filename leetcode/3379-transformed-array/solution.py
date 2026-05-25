class Solution:
    def constructTransformedArray(self, nums: List[int]) -> List[int]:
        result=[]
        l=len(nums)
        for i in range(0,l):
            result.append(nums[(nums[i]+i)%l])
        return result