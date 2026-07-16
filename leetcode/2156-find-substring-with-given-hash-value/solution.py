class Solution:
    def subStrHash(self, s: str, power: int, modulo: int, k: int, hashValue: int) -> str:
        def calc(curr):
            temp=0
            l=power
            for i in range(0,curr):
                j=ord(nums[i])-96
                temp=(j+temp*l)%mod
            p=pow(l,curr-1,mod)
            ans=""
            for i in range(curr,len(nums)):
                if temp==hashValue:
                    ans=nums[i-curr:i]
                temp=temp-(ord(nums[i-curr])-96)*(p)
                temp*=l
                temp=(temp+(ord(nums[i])-96))%mod
            if temp==hashValue:
                return nums[-curr:]
            return ans
        mod=modulo
        nums=s[::-1]
        return calc(k)[::-1]