class Solution:
    def thirdMax(self, nums: List[int]) -> int:
        try:
            return sorted(set(nums))[-3]
        except:
            return sorted(set(nums))[-1]