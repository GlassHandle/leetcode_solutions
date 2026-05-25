from collections import Counter
class Solution:
    def duplicateNumbersXOR(self, nums: List[int]) -> int:
        nums=Counter(nums)
        n=0
        for i in nums.keys():
            if nums[i]==2:
                    n^=i
        return n