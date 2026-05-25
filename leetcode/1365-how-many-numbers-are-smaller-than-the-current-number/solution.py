from collections import Counter
import copy
class Solution:
    def smallerNumbersThanCurrent(self, nums: List[int]) -> List[int]:
        x=sorted(nums)
        x=Counter(x)
        l=copy.copy(x)
        b=0
        for i in x.keys():
            l[i]=b
            b+=x[i]
        x=[]
        for i in nums:
            x.append(l[i])
        return x