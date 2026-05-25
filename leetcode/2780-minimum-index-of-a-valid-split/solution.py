
from collections import Counter
class Solution:
    def minimumIndex(self, nums: List[int]) -> int:
        x=Counter(nums)
        l=max(x,key=x.get)
        a=Counter()
        b=0
        for i in nums:
            a[i]+=1
            b+=1
            x[i]-=1
            if a[l]*2>b and x[l]*2>len(nums)-b:
                return b-1
        return -1