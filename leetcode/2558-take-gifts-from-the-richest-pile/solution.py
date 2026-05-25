class Solution:
    def pickGifts(self, gifts: List[int], k: int) -> int:
        a=[]
        heapq.heapify(a)
        for i in gifts:
            heapq.heappush(a,-i)
        for i in range(k):
            b=heapq.heappop(a)
            heapq.heappush(a,-int((-b)**0.5))
        return -int(sum(a))