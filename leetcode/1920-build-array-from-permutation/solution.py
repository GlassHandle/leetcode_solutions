class Solution:
    def buildArray(self, nums: List[int]) -> List[int]:
        l=len(nums)
        g=[0]*l
        for i in range(0,l):
            g[i]=nums[nums[i]]
        return g