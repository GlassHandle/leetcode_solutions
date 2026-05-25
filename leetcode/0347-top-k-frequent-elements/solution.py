class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        a=Counter(nums)
        ans=[]
        for i in a.keys():
            ans.append([a[i],i])
        ans.sort(reverse=True)
        res=[]
        for i in range(k):
            res.append(ans[i][1])
        return res