class Solution:
    def arithmeticTriplets(self, nums: List[int], diff: int) -> int:
        ans=0
        for i in range(0,len(nums)):
            if nums[i]+diff in nums and nums[i]+2*diff in nums:
                ans+=1
            if nums[i]+2*diff>nums[-1]:
                break
        return ans