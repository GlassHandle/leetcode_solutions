class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        if 0 in nums:
            count=[]
            b=1
            ans=0
            for i in range(1,len(nums)):
                if nums[i]==nums[i-1]:
                    b+=1
                else:
                    if nums[i-1]==1:
                        ans=max(ans,b)
                    count.append([nums[i-1],b])
                    b=1
            count.append([nums[-1],b])
            if nums[-1]==1:
                ans=max(ans,b)
            b=False
            for i in range(1,len(count)-1):
                if count[i][0]==0 and count[i][1]==1:
                    b=True
                    ans=max(ans,count[i-1][1]+count[i+1][1])
            return ans
        else:
            return len(nums)-1