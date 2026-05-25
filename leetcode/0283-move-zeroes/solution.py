class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        b=nums.count(0)
        for i in range(0,b):
            nums.remove(0)
            nums.append(0)