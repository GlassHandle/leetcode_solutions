class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        
        l=sorted(nums)
        if len(nums)==1:
            return nums[0]
        if l[len(l)-1]!=l[len(l)-2]:
            return l[len(l)-1]
        for i in range(0,len(nums)-2,2):
            if l[i]==l[i+1]:
                pass
            else:
                return l[i]
            