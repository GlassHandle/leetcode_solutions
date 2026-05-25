from collections import Counter
class Solution:
    def sumOfUnique(self, nums: List[int]) -> int:
        x=Counter(nums)
        ans=0
        for i in x.keys():
            if x[i]==1:
                ans+=i
        return ans