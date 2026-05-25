import itertools
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        b=[]
        for i in range(0,len(nums)+1):
            b.append(list(itertools.combinations(nums,i)))
        print(b)
        c=[]
        for i in range(0,len(b)):
            for j in range(0,len(b[i])):
                c.append(list(b[i][j]))
        return sorted(c)