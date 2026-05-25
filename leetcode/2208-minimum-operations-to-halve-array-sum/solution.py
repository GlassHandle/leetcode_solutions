class Solution:
    def halveArray(self, nums: List[int]) -> int:
        target=float(sum(nums))/2
        a=[]
        heapq.heapify(a)
        for i in nums:
            heapq.heappush(a,float(-i))
        ans=0
        while target>0:
            b=heapq.heappop(a)/2
            target+=b
            heapq.heappush(a,b)
            ans+=1
        return ans