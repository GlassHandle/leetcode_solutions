class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1
        zero_count = 0
        for num in nums:
            if num == 0:
                zero_count += 1
            else:
                product *= num
        if zero_count>1:
            return [0]*len(nums)
        elif zero_count==1:
            ans=[]
            for i in range(0,len(nums)):
                if nums[i]==0:
                    ans.append(product)
                else:
                    ans.append(0)
            return ans
        ans=[]
        for i in range(0,len(nums)):
                ans.append(product//nums[i])
        return ans