from collections import Counter
class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        x=Counter(nums)
        l=len(nums)
        b=[]
        y=list(x.values())
        z=list(x.keys())
        for i in range(0,len(y)):
            if y[i]>l//3:
                b.append(z[i])
        return b