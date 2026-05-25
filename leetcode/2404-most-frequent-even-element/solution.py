from collections import Counter
class Solution:
    def mostFrequentEven(self, nums: List[int]) -> int:
        nums=Counter(nums)
        m=0
        ans=-1
        for i in nums.keys():
            if not i%2:
                if nums[i]>m or (nums[i] == m and i < ans):
                    m=nums[i]
                    ans=i
        return ans