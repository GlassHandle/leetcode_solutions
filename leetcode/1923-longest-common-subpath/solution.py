class Solution:
    def longestCommonSubpath(self, n: int, paths: List[List[int]]) -> int:
        def calc(curr,nums):
            temp=0
            l=(n+1)
            for i in range(0,curr):
                temp=(nums[i]+temp*l)%mod
            hashes=set()
            hashes.add(temp)
            p=pow(l,curr-1,mod)
            for i in range(curr,len(nums)):
                temp=temp-nums[i-curr]*(p)
                temp*=l
                temp=(temp+nums[i])%mod
                hashes.add(temp)
            return hashes
        def verify(curr):
            prev=set()
            currn=set()
            for i in paths:
                currn=calc(curr,i)
                if not prev:
                    prev=currn
                else:
                    prev=prev&currn
                if not prev:
                    return False
            return True
        a=1
        b=min(len(i) for i in paths)
        mod=pow(2,47)-1
        ans=0
        while a<=b:
            mid=a+(b-a)//2
            if (verify(mid)):
                ans=mid
                a=mid+1
            else:
                b=mid-1
        return ans