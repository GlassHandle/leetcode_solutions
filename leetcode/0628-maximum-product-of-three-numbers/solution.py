class Solution:
    def maximumProduct(self, nums: List[int]) -> int:
        nums.sort()
        l=nums[-1]*nums[-2]*nums[-3]
        b=nums[0]*nums[1]*nums[-1]
        if l>b:
            return l
        else:
            return b