from collections import Counter
class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        x=Counter(nums)
        l=0
        for i in x.values():
            l+=i*(i-1)//2
        return l