class Solution:
    def deleteGreatestValue(self, nums: List[List[int]]) -> int:
        for i in range(len(nums)):
            nums[i].sort()
        ans=0
        for i in range(len(nums[0])):
            m=0
            for j in range(len(nums)):
                m=max(m,nums[j][i])
            ans+=m
        return ans