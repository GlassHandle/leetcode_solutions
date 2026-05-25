class Solution:
    def minimumAverage(self, nums: List[int]) -> float:
        l=[]
        nums.sort()
        for i in range(0,len(nums)//2):
            l.append((nums[i]+nums[len(nums)-i-1])/2)
        return min(l)