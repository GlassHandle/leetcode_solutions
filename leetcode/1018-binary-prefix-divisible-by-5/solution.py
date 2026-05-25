class Solution:
    def prefixesDivBy5(self, nums: List[int]) -> List[bool]:
        num=0
        ans=[]
        for i in range(0,len(nums)):
            num=num*2+nums[i]
            if num%5==0:
                ans.append(True)
            else:
                ans.append(False)
        return ans