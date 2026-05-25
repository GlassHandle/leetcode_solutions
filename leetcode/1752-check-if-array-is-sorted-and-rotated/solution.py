class Solution:
    def check(self, nums: List[int]) -> bool:
        count=0
        for i in range(0,len(nums)-1):
            if nums[i]>nums[i+1]:
                count+=1
                if count==2:
                    return False
        if nums[0]>=nums[len(nums)-1]:
            return True
        elif count==0:
            return True
        else:
            return False