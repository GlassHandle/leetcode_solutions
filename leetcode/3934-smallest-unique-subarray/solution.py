class Solution:
    def smallestUniqueSubarray(self, nums: List[int]) -> int:
        def calc(curr):
            temp=0
            l=(max(nums)+1)
            for i in range(0,curr):
                temp=(nums[i]+temp*l)%mod
            hashes=defaultdict(int)
            hashes[temp]+=1
            p=pow(l,curr-1,mod)
            for i in range(curr,len(nums)):
                temp=temp-nums[i-curr]*(p)
                temp*=l
                temp=(temp+nums[i])%mod
                hashes[temp]+=1
            if 1 in hashes.values():
                return True
            return False
        mod=(1<<31)-1
        a=1
        b=len(nums)
        ans=0
        while a<=b:
            mid=a+(b-a)//2
            if (calc(mid)):
                ans=mid
                b=mid-1
            else:
                a=mid+1
        return ans