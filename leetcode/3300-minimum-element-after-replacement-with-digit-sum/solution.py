class Solution:
    def minElement(self, nums: List[int]) -> int:
        for j,i in enumerate(nums):
            s=0
            while i>0:
                s+=i%10
                i//=10
            nums[j]=s
            j+=1
        return min(nums)