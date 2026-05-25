class Solution:
    def minOperations(self, nums: List[int], numsDivide: List[int]) -> int:
        a=math.gcd(*(numsDivide))
        nums.sort()
        ans=0
        while ans<len(nums):
            if a%nums[ans]==0:
                return ans
            if a<nums[ans]:
                return -1
            ans+=1
        return -1