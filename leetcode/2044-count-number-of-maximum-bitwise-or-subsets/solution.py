class Solution:
    def countMaxOrSubsets(self, nums: List[int]) -> int:
        def backtrack(i,maxor,curr):
            if i==len(nums):
                if maxor==curr:
                    count[0]+=1
                return
            backtrack(i+1,maxor,curr)
            backtrack(i+1,maxor,curr|nums[i])
        maxor=0
        for i in nums:
            maxor|=i
        count=[0]
        backtrack(0,maxor,0)
        return count[0]