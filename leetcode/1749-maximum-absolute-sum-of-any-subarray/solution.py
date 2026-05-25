class Solution:
    def maxAbsoluteSum(self, nums: List[int]) -> int:
        ans=0
        s=0
        for i in nums:
            s+=i
            if s<0:
                s=0
            ans=max(s,ans)
        ans2=0
        s=0
        for i in nums:
            s+=i
            if s>0:
                s=0
            ans2=min(s,ans2)
        return max(ans,-ans2)