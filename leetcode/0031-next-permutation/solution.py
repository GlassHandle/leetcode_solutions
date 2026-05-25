class Solution:
    def nextPermutation(self, nums:List[int])->None:
        a=len(nums)-2
        while a>-1:
            if nums[a]<nums[a+1]:
                break
            a-=1
        if a==-1:
            nums.reverse()
        else:
            i=len(nums)-1
            while nums[i]<=nums[a]:
                i-=1
            nums[a],nums[i]=nums[i],nums[a]
            left,right=a+1,len(nums)-1
            while left<right:
                nums[left],nums[right]=nums[right],nums[left]
                left+=1
                right-=1
