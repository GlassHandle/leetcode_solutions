class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        i=0
        n=len(nums)
        while i<n and nums[i]<0:
            i+=1
        left=i-1
        right=i
        ans=[]
        while left>=0 and right<len(nums):
            if nums[right]**2>nums[left]**2:
                ans.append(nums[left]**2)
                left-=1
            else:
                ans.append(nums[right]**2)
                right+=1
        while left>=0:
            ans.append(nums[left]**2)
            left-=1
        while right<len(nums):
            ans.append(nums[right]**2)
            right+=1
        return ans