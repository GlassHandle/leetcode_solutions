class Solution:
    def isZeroArray(self, nums: List[int], queries: List[List[int]]) -> bool:
        arr=[0]*(len(nums)+1)
        for i in queries:
            arr[i[0]]+=1
            arr[i[1]+1]-=1
        curr=0
        for i in range(len(nums)):
            curr+=arr[i]
            if nums[i]>curr:
                return False
        return True