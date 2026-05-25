from collections import Counter
class Solution:
    def findMatrix(self, nums: List[int]) -> List[List[int]]:
        x=Counter(nums)
        l=[]
        while set(x.values())!={0}:
            k=[]
            for i in x.keys():
                if x[i]>0:
                    k.append(i)
                    x[i]-=1
            l.append(k)
        return l