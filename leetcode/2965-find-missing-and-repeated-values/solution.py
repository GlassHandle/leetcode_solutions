from collections import Counter
class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        l= [j for i in grid for j in i]
        x=Counter(l)
        ans=[]
        for i in x.keys():
            if x[i]==2:
                ans.append(i)
                break
        x=sorted(x.keys())
        print(x)
        for i in range(1,len(x)+1):
            if x[i-1]!=i:
                ans.append(i)
                break
        if len(ans)==1:
            ans.append(len(x)+1)
        return ans