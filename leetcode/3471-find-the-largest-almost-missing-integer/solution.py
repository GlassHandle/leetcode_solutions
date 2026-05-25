from collections import defaultdict
class Solution:
    def largestInteger(self, nums: List[int], k: int) -> int:
        a=defaultdict(int)
        for i in range(len(nums)-k+1):
            for j in set(nums[i:i+k]):
                a[j]+=1
        ans=-1
        for i in a.keys():
            if a[i]==1 and i>ans:
                ans=i
        return ans