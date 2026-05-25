class Solution:
    def differenceOfSum(self, nums: List[int]) -> int:
        x=0
        y=0
        for i in nums:
            x+=i
            j=i
            while j>0:
                y+=j%10
                j//=10
        return x-y