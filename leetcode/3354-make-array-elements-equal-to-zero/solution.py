class Solution(object):
    def countValidSelections(self, nums):
        prefixSum = sum(nums)
        leftSum = 0 
        rightSum = 0 
        count = 0 
        for i in range(len(nums)):
            leftSum +=nums[i]
            rightSum = prefixSum - leftSum 
            if (nums[i]==0):
                if(leftSum == rightSum ):
                    count +=2
                elif abs(leftSum - rightSum) == 1:
                    count +=1
        return count 