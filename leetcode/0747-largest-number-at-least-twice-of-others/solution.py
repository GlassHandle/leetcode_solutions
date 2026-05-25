class Solution:
    def dominantIndex(self, nums: List[int]) -> int:
        n1=0
        n2=0
        index=0
        for j,i in enumerate(nums):
            if i>n1:
                index=j
                n2=n1
                n1=i
            elif i>n2:
                n2=i
        return index if n1>=n2*2 else -1