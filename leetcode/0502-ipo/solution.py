class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        cp=[]
        for i in range(len(capital)):
            cp.append([capital[i],profits[i]])
        cp.sort()
        x=[]
        heapq.heapify(x)
        j=0
        while k>0:
            while len(cp)>j and cp[j][0]<=w:
                heapq.heappush(x,-cp[j][1])
                j+=1
            if not x:
                return w
            w-=heapq.heappop(x)
            k-=1
        return w