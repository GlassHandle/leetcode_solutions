class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        l=0
        max=0
        for i in nums:
            if i==0:
                if l>max:
                    max=l
                l=0
            else:
                l+=1
        if l>max:
            return l
        return max 