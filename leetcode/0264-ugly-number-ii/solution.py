class Solution:
    def nthUglyNumber(self, n: int) -> int:
        visited=set({1})
        a=[1]
        heapq.heapify(a)
        x=1
        while x<n:
            temp=heapq.heappop(a)
            if temp*2 not in visited:
                heapq.heappush(a,temp*2)
                visited.add(temp*2)
            if temp*3 not in visited:
                heapq.heappush(a,temp*3)
                visited.add(temp*3)
            if temp*5 not in visited:
                heapq.heappush(a,temp*5)
                visited.add(temp*5)
            x+=1
        return heapq.heappop(a)