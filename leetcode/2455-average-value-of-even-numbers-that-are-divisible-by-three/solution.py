class Solution:
    def averageValue(self, nums: List[int]) -> int:
        x=[0+i for i in nums if i%6==0]
        try:
            return (sum(x)//len(x))
        except:
            return 0