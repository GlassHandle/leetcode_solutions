class Solution:
    def rec(self,nums,l,i,ans):
        if i==len(nums):
            l.append(ans)
            return 
        self.rec(nums,l,i+1,ans)
        if ans==0:
            ans=nums[i]
            self.rec(nums,l,i+1,ans)
        else:
            ans^=nums[i]
            self.rec(nums,l,i+1,ans)
    def subsetXORSum(self, nums: List[int]) -> int:
        l=[]
        ans=0
        self.rec(nums,l,0,ans)
        ans=0
        for i in l:
            ans+=i
        return ans