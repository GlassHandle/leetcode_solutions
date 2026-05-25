class Solution:
    def minimumPairRemoval(self, nums: List[int]) -> int:
        def iss(arr):
            for i in range(1,len(arr)):
                if arr[i]<arr[i-1]:
                    return False
            return True
        ans=0
        while True:
            if iss(nums):
                return ans
            m=nums[0]+nums[1]
            coord=0
            for i in range(0,len(nums)-1):
                if m>nums[i]+nums[i+1]:
                    m=nums[i]+nums[i+1]
                    coord=i
            nums=nums[:coord]+[m]+nums[coord+2:]
            ans+=1