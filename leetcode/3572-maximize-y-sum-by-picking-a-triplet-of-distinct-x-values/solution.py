class Solution:
    def maxSumDistinctTriplet(self, x: List[int], y: List[int]) -> int:
        a=defaultdict(int)
        for i in range(len(x)):
            if a[x[i]]<y[i]:
                a[x[i]]=y[i]
        a=list(a.values())
        if len(a)<3:
            return -1
        heapq._heapify_max(a)
        ans=0
        for i in range(3):
            ans+=heapq._heappop_max(a)
        return ans