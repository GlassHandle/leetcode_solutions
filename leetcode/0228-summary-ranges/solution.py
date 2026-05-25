class Solution:
    def summaryRanges(self, nums: List[int]) -> List[str]:
        res=[]
        for i in range(0,len(nums)):
            try:
                if nums[i-1]!=nums[i]-1:
                    x=nums[i]
            except:
                x=nums[0]
            try:
                if nums[i]!=nums[i+1]-1 and nums[i]!=nums[i-1]+1:
                    res.append(str(nums[i]))
                elif nums[i]!=nums[i+1]-1:
                    res.append(str(x) + "->" + str(nums[i]))
            except:
                if x!=nums[i]:
                    res.append(str(x) + "->" + str(nums[i]))
                else:
                    res.append(str(nums[i]))
        return res