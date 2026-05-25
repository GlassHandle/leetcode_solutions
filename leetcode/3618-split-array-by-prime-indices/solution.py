class Solution:
    def splitArray(self, nums: List[int]) -> int:
        a=[True,True]
        for i in range(len(nums)-2):
            a.append(False)
        sum1=0
        sum2=0
        for i in range(len(nums)):
            if a[i]==True:
                sum2+=nums[i]
            else:
                sum1+=nums[i]
                temp=i
                while temp<len(a):
                    a[temp]=True
                    temp+=i
        return abs(sum1-sum2)