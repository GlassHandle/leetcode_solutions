class Solution:
    def maximumDifference(self, nums: List[int]) -> int:
        ans=deque()
        curr=-1
        for i in range(len(nums)-1,-1,-1):
            ans.appendleft(curr)
            if nums[i]>curr:
                curr=nums[i]
        curr=0
        for i in range(len(ans)):
            if ans[i]-nums[i]>curr:
                curr=ans[i]-nums[i]
        return curr if curr!=0 else -1