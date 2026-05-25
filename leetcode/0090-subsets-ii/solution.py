class Solution(object):
    def subsetsWithDup(self, nums):
        def backtrack(nums,ans,l,i):
            if i==len(nums):
                ans.append(l)
                return
            backtrack(nums,ans,l+[nums[i]],i+1)
            idx=i+1
            while idx<len(nums) and nums[i]==nums[idx]:
                idx+=1
            backtrack(nums,ans,l,idx)
        nums.sort()
        ans=[]
        backtrack(nums,ans,[],0)
        return ans