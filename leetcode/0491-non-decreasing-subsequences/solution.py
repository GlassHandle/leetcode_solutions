class Solution:
    def findSubsequences(self, nums: List[int]) -> List[List[int]]:
        def helper(i,curr):
            if i==len(nums):
                if len(curr)>1:
                    ans.add(tuple(curr))
                return
            helper(i+1,curr)
            if not curr:
                helper(i+1,[nums[i]])
            if curr and curr[-1]<=nums[i]:
                helper(i+1,curr+[nums[i]])
        ans=set()
        helper(0,[])
        return list(ans)