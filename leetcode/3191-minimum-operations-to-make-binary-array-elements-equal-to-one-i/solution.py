class Solution:
    def minOperations(self, nums: List[int]) -> int:
        ans=0
        n=len(nums)
        for i in range(0,n):
            if nums[i]==0:
                if i+2>=n:
                    return -1
                nums[i]=1
                nums[i+1]^=1
                nums[i+2]^=1
                ans+=1
        if all(x == 1 for x in nums):
                return ans
        return -1