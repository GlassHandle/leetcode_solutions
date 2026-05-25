class Solution:
    def maximumCount(self, nums: List[int]) -> int:
        i=0 
        l=len(nums)#binary search but its tedious to implement when you can just do this
        while i<l and nums[i]<0:
            i+=1
        j=i
        while j<l and nums[j]==0 :
            j+=1
        return max(i,len(nums)-j)