class Solution:
    def largestSumAfterKNegations(self, nums: List[int], k: int) -> int:
        nums.sort()
        i=0
        while k>0 and i<len(nums) and nums[i]<0:
            nums[i]=0-nums[i]
            i+=1
            k-=1
        nums.sort()
        if k==0:
            return sum(nums)
        while k>0:
            nums[0]=0-nums[0]
            k-=1
        return sum(nums)