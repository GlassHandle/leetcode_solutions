class Solution:
    def nthSuperUglyNumber(self, n: int, primes: List[int]) -> int:
        visited=set({1})
        a=[1]
        heapq.heapify(a)
        x=1
        while x<n:
            temp=heapq.heappop(a)
            for i in primes:
                if temp*i not in visited:
                    heapq.heappush(a,temp*i)
                    visited.add(temp*i)
            x+=1
        return heapq.heappop(a)