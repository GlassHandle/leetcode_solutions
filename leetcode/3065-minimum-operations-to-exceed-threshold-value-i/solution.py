class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        l=0
        for i in nums:
            if i<k:
                l+=1
        return l