class Solution:
    def maxProductDifference(self, nums: List[int]) -> int:
        n1=0
        n2=0
        n3=10000
        n4=10000
        for i in nums:
            if i>n1:
                n2=n1
                n1=i
            elif i>n2:
                n2=i
            if i<n3:
                n4=n3
                n3=i
            elif i<n4:
                n4=i
        return n1*n2-n3*n4