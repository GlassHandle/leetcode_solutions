class Solution:
    def smallestRange(self, nums: List[List[int]]) -> List[int]:
        heap=[]
        heapq.heapify(heap)
        maxi=-float('inf')
        for i in range(len(nums)):
            heapq.heappush(heap,(nums[i][0],i,0))
            maxi=max(maxi,nums[i][0])
        ans=[0,float('inf')]
        while True:
            mini,idx,idy=heapq.heappop(heap)
            if maxi-mini<ans[1]-ans[0]:
                ans=[mini, maxi]
            if not heap:
                return [mini,maxi]
            if idy+1==len(nums[idx]):
                return ans
            heapq.heappush(heap,(nums[idx][idy+1],idx,idy+1))
            maxi=max(nums[idx][idy+1],maxi)
        return ans