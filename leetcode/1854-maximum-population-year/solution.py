class Solution:
    def maximumPopulation(self, nums: List[List[int]]) -> int:
        ans=[0]*102
        for i in range(len(nums)):
            ans[nums[i][0]-1950]+=1
            ans[nums[i][1]-1950]-=1
        prefix_sum=0
        num_ans=0
        max_till_now=0
        for i,j in enumerate(ans):
            prefix_sum+=j
            if prefix_sum>max_till_now:
                num_ans=i
                max_till_now=prefix_sum
        return num_ans+1950