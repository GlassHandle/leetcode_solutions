class Solution:
    def diagonalPrime(self, nums: List[List[int]]) -> int:
        ans=0
        for i in range(0,len(nums)):
            a=nums[i][i]
            b=nums[i][len(nums)-1-i]
            prime=True
            j=2
            while j*j<=a:
                if a%j==0:
                    prime=False
                j+=1
            if prime:
                ans=max(a,ans)
            j=2
            prime=True
            while j*j<=b:
                if b%j==0:
                    prime=False
                j+=1
            if prime:
                ans=max(b,ans)
        return ans if ans!=1 else 0