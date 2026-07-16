class Solution:
    def longestDupSubstring(self, nums: str) -> str:
        def calc(curr):
            temp=0
            l=26
            for i in range(0,curr):
                j=ord(nums[i])-97
                temp=(j+temp*l)%mod
            hashes=set()
            hashes.add(temp)
            p=pow(l,curr-1,mod)
            for i in range(curr,len(nums)):
                temp=temp-(ord(nums[i-curr])-97)*(p)
                temp*=l
                temp=(temp+(ord(nums[i])-97))%mod
                if temp in hashes:
                    return nums[i-curr+1:i+1]
                hashes.add(temp)
            return ""
        mod=pow(2,45)-1
        a=1
        b=len(nums)
        ans=""
        while a<=b:
            x=""
            mid=a+(b-a)//2
            x=calc(mid)
            if (x):
                ans=x
                a=mid+1
            else:
                b=mid-1
        return ans