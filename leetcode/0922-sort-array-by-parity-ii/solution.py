class Solution:
    def sortArrayByParityII(self, nums: List[int]) -> List[int]:
        for i in range(0,len(nums)):
            if nums[i]%2==0 and i%2==0:
                continue
            elif nums[i]%2==1 and i%2==1:
                continue
            else:
                s=1
                while nums[i+s]%2==nums[i]%2:
                    s+=1
                nums[i+s],nums[i]=nums[i],nums[i+s]
        return nums