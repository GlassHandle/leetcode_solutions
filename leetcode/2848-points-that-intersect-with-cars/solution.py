class Solution:
    def numberOfPoints(self, nums: List[List[int]]) -> int:
        ans=[0]*102
        for i in range(len(nums)):
            ans[nums[i][0]]+=1
            ans[nums[i][1]+1]-=1
        prefix_sum=0
        num_ans=0
        for i in ans:
            prefix_sum+=i
            if prefix_sum>0:
                num_ans+=1
        return num_ans