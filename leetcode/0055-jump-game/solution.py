class Solution:
    def canJump(self, nums: List[int]) -> bool:
        max_jump=nums[0]
        i=0
        while i<=len(nums)-1 and i<=max_jump:
            max_jump=max(max_jump,nums[i]+i)
            i+=1
        return i==len(nums)