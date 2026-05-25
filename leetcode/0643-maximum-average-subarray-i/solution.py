class Solution(object):
    def findMaxAverage(self, nums, k):
        a=sum(nums[:k])
        ans=a
        for i in range(k,len(nums)):
            a=a-nums[i-k]+nums[i]
            if a>ans:
                ans=a
        return float(ans)/k