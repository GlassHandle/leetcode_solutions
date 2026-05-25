from collections import defaultdict
class Solution:
    def groupThePeople(self, groupSizes: List[int]) -> List[List[int]]:
        a=defaultdict(list)
        for i,j in enumerate(groupSizes):
            a[j].append(i)
        ans=[]
        for i in a.keys():
            for j in range(0,len(a[i]),i):
                ans.append(a[i][j:j+i])
        return ans