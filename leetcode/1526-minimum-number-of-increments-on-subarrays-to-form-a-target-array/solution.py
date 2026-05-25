class Solution:
    def minNumberOperations(self, arr: List[int]) -> int:
        new=arr[0]
        ans=arr[0]
        for i in range(1,len(arr)):
            if arr[i]>new:
                ans+=arr[i]-new
            new=arr[i]
        return ans