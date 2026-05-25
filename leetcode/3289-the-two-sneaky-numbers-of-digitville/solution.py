import collections 
class Solution:
    def getSneakyNumbers(self, nums: List[int]) -> List[int]:
        x=collections.Counter(nums)
        l=[]
        for i in x.keys():
            if x[i]==2:
                l.append(i)
                if len(l)==2:
                    return l
        return l