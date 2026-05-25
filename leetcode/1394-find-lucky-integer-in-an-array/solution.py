class Solution:
    def findLucky(self, arr: List[int]) -> int:
        x=Counter(arr)
        ans=-1
        for i in x.keys():
            if x[i]==i and i>ans:
                ans=i
        return ans