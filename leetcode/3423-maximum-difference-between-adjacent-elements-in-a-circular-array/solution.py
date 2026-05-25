class Solution:
    def maxAdjacentDistance(self, nums: List[int]) -> int:
        ax=abs(nums[0]-nums[-1])
        for i in range(0,len(nums)-1):
            x=abs(nums[i]-nums[i+1])
            if x>ax:
                ax=x
        return ax