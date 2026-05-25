class Solution:
    def nextGreaterElement(self, n: int) -> int:
        nums=list(map(int,str(n)))
        a=len(nums)-2
        while a>-1:
            if nums[a]<nums[a+1]:
                break
            a-=1
        if a==-1:
            return -1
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
        a=int("".join(map(str,nums))) 
        if a>2**31-1:
            return -1
        return a