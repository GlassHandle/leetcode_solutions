class Solution:
    def countDistinctIntegers(self, nums: List[int]) -> int:
        num=set(nums)
        for i in nums:
            num.add(int(str(i)[::-1]))
        return len(num)