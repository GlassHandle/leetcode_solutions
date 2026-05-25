class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        @lru_cache(None)
        def find(number, i):
            if i==len(nums):
                return 0
            ans=0
            for k in range(i+1,len(nums)):
                if nums[k]>number:
                    temp=find(nums[k],k)+1
                    ans=max(ans,temp)
            return ans
        return find(float('-inf'), -1)