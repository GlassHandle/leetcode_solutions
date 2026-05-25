class Solution:
    def maximumUniqueSubarray(self, nums: List[int]) -> int:
        a=deque()
        b=defaultdict(int)
        curr=0
        ans=0
        for i in nums:
            if b[i]==1:
                t=0
                while t!=i:
                    t=a.popleft()
                    curr-=t
                    b[t]=0
                curr+=i
                b[i]=1
                a.append(i)
            else:
                b[i]=1
                curr+=i
                a.append(i)
            ans=max(curr,ans)
        return ans