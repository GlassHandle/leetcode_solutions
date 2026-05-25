class Solution:
    def sortColors(self, nums: List[int]) -> list[int]:
        a=0
        b=0
        c=0
        for i in nums:
            if i==0:
                a+=1
            elif i==1:
                b+=1
            else:
                c+=1
        for i in range(0,a+b+c):
            if i<a:
                nums[i]=0
            elif i<a+b:
                nums[i]=1
            else:
                nums[i]=2