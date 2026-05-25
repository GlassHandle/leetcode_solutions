class Solution(object):
    def findGCD(self, nums):
        def euclid(num1,num2):
            r=num1%num2
            while r!=0:
                num2,num1=r,num2
                r=num1%num2
            return num2
        return euclid(max(nums),min(nums))