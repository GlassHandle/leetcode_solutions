class Solution:
    def minimumOperations(self, nums: List[int]) -> int:
        l=0
        for i in range(0,len(nums),3):
            if len(nums[i:])==len(set(nums[i:])):
                return l
            else:
                l+=1
        return l